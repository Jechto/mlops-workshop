#!/usr/bin/env bash
# Probe a participant VPS for what the workshop exercises need.
# Run as a *test participant* account (not an admin account), in a ThinLinc terminal:
#   bash vps-check.sh            # facts only (~1 min)
#   bash vps-check.sh --bench    # also downloads EuroSAT and times training (~10 min)
# Non-destructive: installs nothing system-wide, writes only under $WORK (deleted at the end
# unless KEEP=1). Paste the whole report back into the ticket.
set -u
WORK="${WORK:-$HOME/vps-check-tmp}"
REPO_URL="${REPO_URL:-https://github.com/SkafteNicki/mlops-workshop.git}"
EUROSAT_URL="https://zenodo.org/records/7711810/files/EuroSAT_RGB.zip"
EUROSAT_MD5="f46e308c4d50d4bf32fedad2d3d62f3b"
BENCH=0; [ "${1:-}" = "--bench" ] && BENCH=1
mkdir -p "$WORK"; cd "$WORK" || exit 1

h() { printf '\n## %s\n' "$*"; }
kv() { printf '%-28s %s\n' "$1" "$2"; }
ver() { if command -v "$1" >/dev/null 2>&1; then kv "$1" "$("$@" 2>&1 | head -1)"; else kv "$1" "MISSING"; fi; }

h "System"
kv date "$(date -Is)"
kv user "$(id -un) (groups: $(id -Gn))"
kv os "$(. /etc/os-release 2>/dev/null; echo "${PRETTY_NAME:-unknown}")"
kv kernel "$(uname -r)"
kv vcpu "$(nproc)"
kv cpu "$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs)"
kv mem_total "$(free -h | awk '/Mem:/{print $2}') (available $(free -h | awk '/Mem:/{print $7}'))"
kv swap "$(free -h | awk '/Swap:/{print $2}')"
kv disk_home "$(df -h "$HOME" | awk 'NR==2{print $4" free of "$2}')"
kv disk_tmp "$(df -h /tmp | awk 'NR==2{print $4" free of "$2}')"
kv sudo "$(sudo -n true 2>/dev/null && echo 'passwordless sudo' || echo 'no passwordless sudo')"
kv gpu "$(command -v nvidia-smi >/dev/null && nvidia-smi -L | head -1 || echo none)"

h "Tools"
ver git --version
ver python3 --version
ver uv --version
ver pip3 --version
ver code --version
ver claude --version
ver codex --version
ver docker --version
ver podman --version
ver curl --version
ver make --version
for b in firefox chromium chromium-browser google-chrome; do command -v "$b" >/dev/null && kv browser "$b"; done

h "Containers"
kv docker_group "$(id -nG | grep -qw docker && echo yes || echo no)"
if command -v docker >/dev/null; then
  kv docker_run "$(timeout 120 docker run --rm hello-world >/dev/null 2>&1 && echo OK || echo FAILED)"
fi
if command -v podman >/dev/null; then
  kv podman_run "$(timeout 120 podman run --rm docker.io/library/hello-world >/dev/null 2>&1 && echo OK || echo FAILED)"
fi
kv subuid "$(grep -q "^$(id -un):" /etc/subuid 2>/dev/null && grep "^$(id -un):" /etc/subuid || echo 'no entry (rootless needs one)')"
kv newuidmap "$(command -v newuidmap || echo MISSING)"
kv userns_max "$(cat /proc/sys/user/max_user_namespaces 2>/dev/null || echo ?)"
kv userns_unpriv "$(cat /proc/sys/kernel/unprivileged_userns_clone 2>/dev/null || echo 'n/a (default allowed)')"
kv cgroup "$(stat -fc %T /sys/fs/cgroup 2>/dev/null)"
kv systemd_user "$(systemctl --user is-system-running 2>&1 | head -1)"
kv virt "$(systemd-detect-virt 2>/dev/null; true)"

h "Network (any HTTP status = reachable; FAILED/000 = blocked)"
for u in https://github.com https://pypi.org/simple/ https://files.pythonhosted.org \
         https://download.pytorch.org/whl/cpu/ https://zenodo.org https://registry-1.docker.io/v2/ \
         https://ghcr.io https://astral.sh https://huggingface.co https://www.kaggle.com; do
  kv "$u" "$(curl -s -o /dev/null -m 15 -w '%{http_code} %{time_total}s' "$u" || echo FAILED)"
done
kv proxy_env "$(env | grep -i '_proxy=' | sed 's/=.*//' | xargs || true)"

h "Repo clone (anonymous HTTPS)"
rm -rf repo
kv clone "$(GIT_TERMINAL_PROMPT=0 GIT_CONFIG_GLOBAL=/dev/null timeout 60 git -c credential.helper= clone -q --depth 1 "$REPO_URL" repo 2>&1 && echo OK || echo 'FAILED (private repo or no access?)')"

h "Ports"
kv listening "$(ss -tln 2>/dev/null | awk 'NR>1{print $4}' | sed 's/.*://' | sort -un | xargs)"

if [ "$BENCH" = 1 ]; then
  h "Benchmark: EuroSAT small CNN"
  if ! command -v uv >/dev/null; then
    echo "uv missing: installing a private copy into $WORK/bin"
    curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$WORK/bin" INSTALLER_NO_MODIFY_PATH=1 sh >/dev/null 2>&1
    export PATH="$WORK/bin:$PATH"
  fi
  export UV_CACHE_DIR="$WORK/uv-cache"
  t0=$(date +%s); curl -sL -o EuroSAT_RGB.zip "$EUROSAT_URL"; kv download "$(( $(date +%s) - t0 ))s, md5 $(md5sum EuroSAT_RGB.zip | cut -c1-32) (expect $EUROSAT_MD5)"
  python3 -c "import zipfile; zipfile.ZipFile('EuroSAT_RGB.zip').extractall('.')"
  DATA="$(dirname "$(find "$WORK" -type d -name AnnualCrop | head -1)")"
  cat > bench.py <<'PY'
# /// script
# requires-python = ">=3.11"
# dependencies = ["torch", "numpy", "pillow"]
# [tool.uv.sources]
# torch = { index = "pytorch-cpu" }
# [[tool.uv.index]]
# name = "pytorch-cpu"
# url = "https://download.pytorch.org/whl/cpu"
# explicit = true
# ///
import os, sys, time, resource
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
torch.set_num_threads(int(os.environ["THREADS"])); torch.manual_seed(0)
root, epochs = sys.argv[1], int(sys.argv[2])
cls = sorted(os.listdir(root)); X, y = [], []
for i, c in enumerate(cls):
    for f in sorted(os.listdir(os.path.join(root, c))):
        X.append(np.asarray(Image.open(os.path.join(root, c, f)).convert("RGB"))); y.append(i)
X, y = np.stack(X), torch.tensor(y)  # keep uint8, convert per batch
idx = np.random.default_rng(0).permutation(len(X)); te, tr = idx[: len(X) // 5], idx[len(X) // 5 :]
f = lambda a: torch.from_numpy(a).float().div(255).permute(0, 3, 1, 2).sub(0.4).div(0.2)
net = nn.Sequential(nn.Conv2d(3, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                    nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                    nn.Conv2d(64, 128, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                    nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(128, 10))
opt = torch.optim.Adam(net.parameters(), 2e-3); t0 = time.time()
for ep in range(epochs):
    p = np.random.permutation(tr)
    for i in range(0, len(p), 128):
        b = p[i : i + 128]; loss = F.cross_entropy(net(f(X[b])), y[b]); opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        acc = sum((net(f(X[te[i:i+512]])).argmax(1) == y[te[i:i+512]]).sum().item() for i in range(0, len(te), 512)) / len(te)
    print(f"threads={os.environ['THREADS']} epoch {ep+1} acc {acc:.3f} {time.time()-t0:.0f}s "
          f"peak_rss {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f}MB", flush=True)
PY
  t0=$(date +%s); uv run -q --script bench.py --help >/dev/null 2>&1; kv torch_install "$(( $(date +%s) - t0 ))s (cold uv cache)"
  echo "-- one run, 4 threads, 3 epochs"
  THREADS=4 uv run -q --script bench.py "$DATA" 3
  echo "-- four parallel runs, 1 thread each, 1 epoch (HPO-style)"
  t0=$(date +%s)
  for k in 1 2 3 4; do THREADS=1 uv run -q --script bench.py "$DATA" 1 & done
  minfree=999999
  while jobs -r | grep -q .; do a=$(free -m | awk '/Mem:/{print $7}'); [ "$a" -lt "$minfree" ] && minfree=$a; sleep 2; done
  kv parallel_wall "$(( $(date +%s) - t0 ))s, min available RAM ${minfree}MB"
fi

h "Manual checks (see ticket)"
echo "Start a test web UI now:  python3 -m http.server 8799 --directory $HOME"
echo "then open http://localhost:8799 in the ThinLinc browser and in VS Code's Ports panel."
[ "${KEEP:-0}" = 1 ] || { cd "$HOME"; rm -rf "$WORK"; echo "(removed $WORK; KEEP=1 to keep)"; }
