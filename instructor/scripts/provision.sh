#!/usr/bin/env bash
# Provision one participant VPS for the MLOps workshop. Run as root on the VPS:
#
#   bash provision.sh /path/to/deploy_key            # first run, and every update after it
#   bash provision.sh /path/to/deploy_key --bench    # also run instructor/scripts/vps-check.sh --bench (~10 min)
#
# The key is the repo's read-only deploy key. It is used for the clone/fetch and then DELETED
# from the VPS when the script exits, and `origin` points at the HTTPS URL, so participants never
# hold a credential. The script is idempotent: re-running it is the update (pull the newest
# materials, sync the environment, rebuild what changed). It refuses to update a checkout that has
# local changes or is not on main, so it never overwrites participant work.
#
# Run it as a file (not piped into `bash -s`): it copies itself for the student part.
# Everything installed or staged here is listed in instructor/scripts/README.md.
set -euo pipefail

STUDENT="${STUDENT:-student}"
REPO_SSH="${REPO_SSH:-git@github.com:SkafteNicki/mlops-workshop.git}"   # override only for testing
REPO_HTTPS="https://github.com/SkafteNicki/mlops-workshop.git"
BRANCH="main"
# The project folders, one per starting point. Each has its own .venv.
PROJECTS=(2-reproducibility/1-ladder 2-reproducibility/2-lineage 2-reproducibility/solution
          3-monitoring/start 3-monitoring/solution-part1 3-monitoring/solution
          4-scalability/start 4-scalability/solution-part1 4-scalability/solution)
UV_VERSION="0.12.0"
EUROSAT_URL="https://zenodo.org/records/7711810/files/EuroSAT_RGB.zip"
EUROSAT_MD5="f46e308c4d50d4bf32fedad2d3d62f3b"
BATCH5_MD5="e43524d89cf9f80d012b8e6613a81112"   # the haze batch built with HAZE_ALPHA = 0.1
IMAGES=(python:3.12-slim ghcr.io/astral-sh/uv:0.12 prom/prometheus:v3.16.0 grafana/grafana:13.3.1)
# GitHub's published SSH host key (docs.github.com, "GitHub's SSH key fingerprints").
GITHUB_HOSTKEY="github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl"

say() { printf '\n==> %s\n' "$*"; }
die() { printf '\nFAILED: %s\n' "$*" >&2; exit 1; }

# ------------------------------------------------------------------------------------------------
# The student part: everything that lives in the participant's home. Run by the root part below
# as `sudo -iu student bash provision.sh --student <workdir>`.
# ------------------------------------------------------------------------------------------------
student_part() {
  local work="$1" repo="$HOME/mlops-workshop" data="$HOME/mlops-data"
  printf '%s\n' "$GITHUB_HOSTKEY" > "$work/known_hosts"
  export GIT_SSH_COMMAND="ssh -i $work/deploy_key -o IdentitiesOnly=yes -o UserKnownHostsFile=$work/known_hosts -o StrictHostKeyChecking=yes"
  export PATH="$HOME/.local/bin:$PATH"

  say "Repo: $repo"
  if [ ! -d "$repo/.git" ]; then
    git clone -q --branch "$BRANCH" "$REPO_SSH" "$repo"
    git -C "$repo" remote set-url origin "$REPO_HTTPS"
  fi
  cd "$repo"
  [ -z "$(git status --porcelain)" ] || die "$repo has local changes; not updating it (look with: git -C $repo status)"
  [ "$(git branch --show-current)" = "$BRANCH" ] || die "$repo is not on $BRANCH; not updating it"
  git fetch -q --prune "$REPO_SSH" "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH"
  git merge -q --ff-only "origin/$BRANCH"
  git remote set-url origin "$REPO_HTTPS"
  echo "$BRANCH at $(git log -1 --format='%h %s')"
  # The exercises commit (Module 2 partner check and take-home). Only set an identity if there is none.
  git config --global user.name >/dev/null || git config --global user.name "Workshop participant"
  git config --global user.email >/dev/null || git config --global user.email "student@localhost"

  say "EuroSAT_RGB.zip"
  local zip="$HOME/EuroSAT_RGB.zip"
  if [ "$(md5sum "$zip" 2>/dev/null | cut -c1-32)" != "$EUROSAT_MD5" ]; then
    curl -fsSL --retry 3 -o "$zip" "$EUROSAT_URL"
    [ "$(md5sum "$zip" | cut -c1-32)" = "$EUROSAT_MD5" ] || die "EuroSAT_RGB.zip has the wrong md5"
  fi
  echo "ok ($EUROSAT_MD5)"

  say "Environments: uv sync in every project folder"
  local p
  for p in "${PROJECTS[@]}"; do
    if [ "$p" = 2-reproducibility/1-ladder ]; then
      # The ladder starts without a lock (rung 3 adds it) and runs "whatever is in .venv": fill that
      # .venv from the next folder's lock (same pyproject.toml), then take the lock away again.
      (cd "$repo/$p" && cp ../2-lineage/uv.lock . && uv sync -q --locked; rc=$?; rm -f uv.lock; exit $rc)
    else
      (cd "$repo/$p" && uv sync -q --locked)
    fi
    echo "  $p"
  done

  say "Inbox and bronze in $data"
  local main="$repo/4-scalability/solution"   # any project folder lands the same way
  # build_inbox.py is deterministic, so build to a scratch folder and only replace the inbox
  # when the result differs (it changes when the batch plan or the haze strength changes).
  (cd "$main" && uv run -q --locked --offline python "$repo/instructor/scripts/build_inbox.py" "$zip" "$work/inbox")
  if cmp -s "$work/inbox/manifest.csv" "$data/inbox/manifest.csv"; then
    echo "inbox unchanged"
  else
    if [ -f "$data/bronze/manifest.csv" ] && cut -d, -f1 "$data/bronze/manifest.csv" | tail -n +2 | grep -qvE '^(1|2)$'; then
      die "the inbox changed but bronze already holds batches beyond 1-2; rebuild $data by hand"
    fi
    echo "inbox new or changed: rebuilding the inbox and re-landing batches 1-2"
    rm -rf "$data/inbox" "$data/bronze"
    mkdir -p "$data"
    mv "$work/inbox" "$data/inbox"
  fi
  cd "$main"
  local b
  for b in 1 2; do
    grep -Eq "batch +$b .*landed" <<<"$(make -s batches)" || make -s land BATCH="$b"
  done
  make -s batches

  say "uv cache for Module 2's offline 'uv lock' (rung 3 starts without a lock)"
  # A cache filled only by `uv sync` cannot resolve offline: it needs the index metadata too.
  # Done in a scratch copy, so the ladder folder stays without a lock.
  cp -r "$repo/2-reproducibility/1-ladder" "$work/ladder"
  rm -rf "$work/ladder/.venv"
  (cd "$work/ladder" && uv lock -q && uv sync -q)
  rm -rf "$work/ladder"
  echo "ok"

  say "Container images"
  local img
  for img in "${IMAGES[@]}"; do docker pull -q "$img"; done
  # Pre-build the Module 3 service, so 30 VPSs don't all build it at the first `make serve`.
  # Every folder from 3-monitoring/start on builds the same image from the same files.
  (cd "$repo/3-monitoring/start" && docker compose build -q api)
  docker image ls --format '{{.Repository}}:{{.Tag}}  {{.Size}}' | grep -E 'eurosat-triage-api|prometheus|grafana|python|uv'

  say "Claude Code CLI (backup; signed out, participants sign in with their own account)"
  command -v claude >/dev/null || curl -fsSL https://claude.ai/install.sh | bash
}

# ------------------------------------------------------------------------------------------------
# The final check: run as the student, report every item, fail if any item fails.
# ------------------------------------------------------------------------------------------------
student_check() {
  local fails=0 repo="$HOME/mlops-workshop"
  export PATH="$HOME/.local/bin:$PATH"
  check() {  # check <label> <command...>
    local out
    if out="$("${@:2}" 2>&1)"; then printf '  ok    %-22s %s\n' "$1" "$(head -1 <<<"$out")"
    else printf '  FAIL  %-22s %s\n' "$1" "$(head -1 <<<"$out")"; fails=$((fails + 1)); fi
  }
  say "Check (as $(id -un))"
  check uv uv --version
  check make make --version
  check docker-group bash -c 'id -nG | grep -qw docker && echo yes'
  check docker-run bash -c 'docker run --rm hello-world >/dev/null && echo hello-world ran'
  check docker-compose docker compose version
  check claude claude --version
  check codex codex --version
  check pip3-not-old-venv bash -c "bash -ic '! command -v pip3 | grep -q /opt/mlcourse && command -v python3' 2>/dev/null"
  check repo git -C "$repo" log -1 --format='%h %s'
  check origin-https bash -c "git -C '$repo' remote get-url origin | grep -qx '$REPO_HTTPS' && echo https"
  check branch bash -c "git -C '$repo' branch --show-current | grep -qx '$BRANCH' && echo '$BRANCH'"
  check clean-checkout bash -c "[ -z \"\$(git -C '$repo' status --porcelain)\" ] && echo clean"
  check colleague-patch bash -c "cd '$repo/4-scalability/start' && patch -p1 --dry-run -s < ../colleague-change.patch && echo applies"
  check git-identity git config --global user.name
  check eurosat-zip bash -c "md5sum ~/EuroSAT_RGB.zip | grep -q '^$EUROSAT_MD5' && echo md5 ok"
  check batch-5-haze bash -c "grep -q '$BATCH5_MD5' ~/mlops-data/inbox/manifest.csv && echo md5 ok"
  check landed-1-2 bash -c "cd '$repo/4-scalability/solution' && make -s batches | grep -cE 'batch +[12] .*landed' | grep -qx 2 && echo 'batches 1-2'"
  local p mods
  for p in "${PROJECTS[@]}"; do
    # evidently (Module 3 take-home) needs the pandas<3 pin that only Module 3's lock and later have.
    mods="torch, mlflow, optuna, fastapi"; [[ "$p" = 2-* ]] || mods="$mods, evidently"
    check "env ${p#*-}" bash -c "cd '$repo/$p' && MLFLOW_DISABLE_AGENT_HINT=1 .venv/bin/python -W ignore -c 'import $mods; print(\"imports ok: $mods\")'"
  done
  for img in "${IMAGES[@]}" eurosat-triage-api; do check image docker image inspect --format "$img" "$img"; done
  [ "$fails" = 0 ] || die "$fails check(s) failed"
  echo "all checks passed"
}

# ------------------------------------------------------------------------------------------------
# The root part.
# ------------------------------------------------------------------------------------------------
root_part() {
  local key="$1" bench="$2"
  [ "$(id -u)" = 0 ] || die "run as root"
  id "$STUDENT" >/dev/null 2>&1 || die "no user '$STUDENT'"
  [ -f "$key" ] || die "deploy key not found: $key"
  local home; home="$(getent passwd "$STUDENT" | cut -d: -f6)"
  local work; work="$(mktemp -d /tmp/workshop-provision.XXXXXX)"
  # The key is removed from the VPS however the script ends (the given path and the working copy).
  # The paths are expanded now: `work` and `key` are local, so they are gone when the EXIT trap runs.
  trap "rm -rf $(printf %q "$work"); rm -f $(printf %q "$key")" EXIT
  install -m 600 -o "$STUDENT" "$key" "$work/deploy_key"
  install -m 755 "$0" "$work/provision.sh"
  chown "$STUDENT" "$work"

  say "apt packages"
  export DEBIAN_FRONTEND=noninteractive
  apt-get update -qq
  apt-get install -y -qq make git curl ca-certificates patch nodejs npm >/dev/null

  say "Docker"
  command -v docker >/dev/null || curl -fsSL https://get.docker.com | sh
  docker compose version >/dev/null 2>&1 \
    || apt-get install -y -qq docker-compose-plugin >/dev/null 2>&1 \
    || apt-get install -y -qq docker-compose-v2 >/dev/null
  systemctl enable --now docker >/dev/null 2>&1 || true
  usermod -aG docker "$STUDENT"
  echo "$(docker --version); $(docker compose version); $STUDENT in group docker (takes effect at the next login)"

  say "uv $UV_VERSION in /usr/local/bin"
  if [ "$(uv --version 2>/dev/null | cut -d' ' -f2)" != "$UV_VERSION" ]; then
    curl -LsSf "https://astral.sh/uv/$UV_VERSION/install.sh" \
      | env UV_INSTALL_DIR=/usr/local/bin UV_NO_MODIFY_PATH=1 INSTALLER_NO_MODIFY_PATH=1 sh >/dev/null
  fi
  /usr/local/bin/uv --version

  say "Codex CLI (backup; signed out)"
  command -v codex >/dev/null || npm install -g --silent @openai/codex
  codex --version

  say "Old course venv /opt/mlcourse/venv off the PATH (the venv itself stays)"
  local f
  for f in /etc/environment /etc/environment.d/*.conf /etc/profile /etc/profile.d/*.sh /etc/bash.bashrc \
           "$home/.bashrc" "$home/.profile" "$home/.bash_profile" "$home/.config/environment.d/"*.conf; do
    if [ ! -f "$f" ] || ! grep -q /opt/mlcourse/venv "$f"; then continue; fi
    [ -f "$f.workshop-provision.bak" ] || cp -p "$f" "$f.workshop-provision.bak"
    # Drop the venv from PATH values, then comment out any line that still mentions it (activate).
    sed -i -e 's#/opt/mlcourse/venv/bin:##g' -e 's#:/opt/mlcourse/venv/bin##g' \
           -e '/^[^#]*\/opt\/mlcourse\/venv/s/^/# workshop-provision: /' "$f"
    echo "edited $f (backup: $f.workshop-provision.bak)"
  done

  # The student part runs in a fresh login shell, so it already sees the docker group.
  sudo -iu "$STUDENT" bash "$work/provision.sh" --student "$work"
  sudo -iu "$STUDENT" bash "$work/provision.sh" --check
  if [ "$bench" = 1 ]; then
    say "vps-check.sh --bench (~10 min; the anonymous clone FAILS while the repo is private, as expected)"
    sudo -iu "$STUDENT" bash "$home/mlops-workshop/instructor/scripts/vps-check.sh" --bench
  fi
  say "Done. If $STUDENT is logged in to ThinLinc now, they must log out and in again for docker."
}

case "${1:-}" in
  --student) student_part "$2" ;;
  --check)   student_check ;;
  ""|-h|--help) sed -n '2,13p' "$0"; exit 1 ;;
  *) root_part "$1" "$([ "${2:-}" = --bench ] && echo 1 || echo 0)" ;;
esac
