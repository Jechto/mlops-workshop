# Provisioning the participant VPSs

For whoever prepares the VPSs. `provision.sh` sets up one participant VPS. Run it as root, once per VPS. Running it again is the update: it pulls the newest materials and rebuilds what changed.

## What you need

- Root SSH access to every VPS (the participant account is `student`).
- The repo's **read-only deploy key** (a private SSH key file, here called `deploy-key`). Don't commit or share it. It's revoked after the workshop.
- This folder. The repo is private, so clone it with the key:

  ```bash
  GIT_SSH_COMMAND="ssh -i ~/deploy-key -o IdentitiesOnly=yes" git clone git@github.com:SkafteNicki/mlops-workshop.git
  ```

## Run it

One VPS:

```bash
scp mlops-workshop/instructor/scripts/provision.sh ~/deploy-key root@HOST:/root/
ssh root@HOST 'bash /root/provision.sh /root/deploy-key'           # ~15-20 min the first time
ssh root@HOST 'bash /root/provision.sh /root/deploy-key --bench'   # same + the benchmark (~10 min more)
```

The script **deletes the key file from the VPS** when it exits, so copy it over again for every run. If a run is killed hard (reboot, `kill -9`), the key stays, including a copy the participant can read: remove both with `ssh root@HOST 'rm -f /root/deploy-key; rm -rf /tmp/workshop-provision.*'`. It ends with a checklist that must say `all checks passed`; otherwise it stops at the first failure and says why.

Every VPS (`hosts.txt`, one host per line), in parallel, with one log per host:

```bash
mkdir -p logs
while read -r h; do
  ( scp -q mlops-workshop/instructor/scripts/provision.sh ~/deploy-key "root@$h:/root/" \
    && ssh -n "root@$h" 'bash /root/provision.sh /root/deploy-key' ) > "logs/$h.log" 2>&1 &
done < hosts.txt
wait
grep -L 'all checks passed' logs/*.log     # the VPSs that need a look
```

If a participant is logged in to ThinLinc while the script runs, they have to log out and back in before `docker` works for them.

The re-run refuses to update a VPS whose `~/mlops-workshop` has local changes or is not on `main`, so it never overwrites participant work. Don't run the dry run's exercises on a VPS a participant will use: they land batches and fill the MLflow store.

## What ends up on each VPS

**System (root):**
- apt: `make`, `git`, `curl`, `patch`, `nodejs`, `npm`
- Docker with the Compose plugin (installed if missing); `student` added to the `docker` group
- uv 0.12.0 in `/usr/local/bin`
- Codex CLI (`npm -g`), installed signed out as a backup
- `/opt/mlcourse/venv` taken off the PATH: the lines that mention it are edited, with a `.workshop-provision.bak` backup next to each file. The venv itself stays.

**For `student`:**
- `~/mlops-workshop` on `main`. `origin` points at the HTTPS URL; no credential stays on the VPS.
- A `.venv` in each of the nine project folders (`2-reproducibility/1-ladder` … `4-scalability/solution`), synced from the folder's `uv.lock`, so the exercises run with `--offline`. `1-ladder` has no lock on purpose (rung 3 adds it); its `.venv` is filled from `2-lineage`'s lock.
- A placeholder git identity ("Workshop participant"), only if none is set, because the exercises make commits.
- `~/EuroSAT_RGB.zip` (md5 `f46e308c4d50d4bf32fedad2d3d62f3b`)
- `~/mlops-data/inbox/` with the 11 batches and `manifest.csv` (batch 5 md5 `e43524d89cf9f80d012b8e6613a81112`), and batches 1–2 landed in `~/mlops-data/bronze/`
- The uv cache warmed for Module 2's offline `uv lock` (in a scratch copy of `1-ladder`)
- Docker images: `python:3.12-slim`, `ghcr.io/astral-sh/uv:0.12`, `prom/prometheus:v3.16.0`, `grafana/grafana:13.3.1`, and `eurosat-triage-api` built from `3-monitoring/start` (about 3 GB)
- Claude Code CLI in `~/.local/bin`, installed signed out as a backup

**Not installed:** DVC, and no load-testing tool or CI server. The exercises use `make` instead.

**Ports used on localhost:** 5000 MLflow, 8000 service, 8080 optuna-dashboard, 9090 Prometheus, 3000 Grafana (take-home). Participants open them in ThinLinc's Firefox by typing `http://localhost:<port>`.

## `build_inbox.py`

Provisioning only: `EuroSAT_RGB.zip` → the 11 batches + `manifest.csv` in `~/mlops-data/inbox`. It is deterministic: the same zip gives the same batch md5s on every VPS. Run it with any project folder's environment:

```bash
cd ~/mlops-workshop/4-scalability/solution
uv run python ../../instructor/scripts/build_inbox.py ~/EuroSAT_RGB.zip ~/mlops-data/inbox
```

## `vps-check.sh`

`vps-check.sh` is the read-only probe. Run it as `student`; `--bench` also times EuroSAT training. `provision.sh --bench` runs it for you. While the repo is private, its "anonymous clone" line fails; that is expected.
