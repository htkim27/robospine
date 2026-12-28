#!/bin/bash
# Install HexaShell and its three uv environments as lock.yml says, or compare this machine with it.
#
#   harnesses/hexashell/setup.sh              install; what is already right is left alone
#   harnesses/hexashell/setup.sh --no-assets  the same without RoboCasa's kitchens (23 GB)
#   harnesses/hexashell/setup.sh --check      change nothing; exit 1 when something differs
#
# HEXASHELL_HOME: where the checkout is (default ~/dev/HexaShell).
set -euo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
HOME_DIR=${HEXASHELL_HOME:-$HOME/dev/HexaShell}
ENVS="policy bench-robocasa sam3"
CASA=third_party/robocasa
ASSETS=$CASA/robocasa/models/assets
lock() { sed -n "s/^$1: *//p" "$HERE/lock.yml"; }
wanted() { grep -v '^#' "$HERE/requirements/$1.txt" | sort; }
installed() { uv pip freeze --quiet --python "$HOME_DIR/.venvs/$1/bin/python" 2>/dev/null | sort; }

check() {
    local bad=0
    same() { if [ "$2" != "$3" ]; then echo "harness: $1 is '$2', the lock says '$3'"; bad=1; fi; }
    cd "$HOME_DIR" 2>/dev/null || { echo "harness: no checkout in $HOME_DIR"; return 1; }
    same "HexaShell commit" "$(git rev-parse HEAD)" "$(lock hexashell_commit)"
    same "HexaShell's changed files" "$(git status --porcelain --untracked-files=no --ignore-submodules=dirty)" ""
    same "robocasa commit" "$(git -C $CASA rev-parse HEAD)" "$(lock robocasa_commit)"
    same "robosuite commit" "$(git -C third_party/robosuite rev-parse HEAD)" "$(lock robosuite_commit)"
    same "robocasa diff" "$(git -C $CASA diff | sha256sum | cut -d' ' -f1)" "$(lock robocasa_diff_sha256)"
    same "robosuite's changed files" "$(git -C third_party/robosuite status --porcelain --untracked-files=no)" ""
    for env in $ENVS; do
        same "$env Python" "$(.venvs/$env/bin/python -c 'import platform; print(platform.python_version())' 2>&1)" "$(lock python_$env)"
        diff <(installed $env) <(wanted $env) > /dev/null || { echo "harness: the packages of $env differ from requirements/$env.txt"; bad=1; }
    done
    same "asset files" "$(find $ASSETS -type f 2>/dev/null | wc -l)" "$(lock asset_files)"
    [ -f config/env.sh ] || { echo "harness: config/env.sh is missing"; bad=1; }
    [ $bad = 0 ] && echo "ok   harness: HexaShell $(lock hexashell_commit | cut -c1-7) as locked"
    return $bad
}

if [ "${1:-}" = "--check" ]; then check; exit; fi

echo "== checkout $HOME_DIR"
[ -d "$HOME_DIR/.git" ] || git clone -q "$(lock hexashell_repo)" "$HOME_DIR"
cd "$HOME_DIR"
if [ "$(git rev-parse HEAD)" != "$(lock hexashell_commit)" ]; then
    [ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "the checkout has changes; not switching commits"; exit 1; }
    git fetch -q origin && git checkout -q "$(lock hexashell_commit)"
fi
git submodule update -q --init $CASA third_party/robosuite
python3 scripts/patch_third_party.py

for env in $ENVS; do
    echo "== environment $env"
    [ -x .venvs/$env/bin/python ] || uv venv -q --python "$(lock python_$env)" .venvs/$env
    index=()
    [ $env = sam3 ] && index=(--extra-index-url https://download.pytorch.org/whl/cu128 --index-strategy unsafe-best-match)
    diff -q <(installed $env) <(wanted $env) > /dev/null ||
        uv pip sync -q --python .venvs/$env/bin/python "${index[@]}" "$HERE/requirements/$env.txt"
done
site=$(.venvs/bench-robocasa/bin/python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
printf '%s\n%s\n' "$PWD/$CASA" "$PWD/third_party/robosuite" > "$site/hexashell_bench_casa.pth"

if [ ! -f .venvs/bench-robocasa/bench-env.sh ]; then
    cat > .venvs/bench-robocasa/bench-env.sh <<EOF
# read by hexashell.benches: one export per line
export HEXA_ROBOCASA_ASSETS=$PWD/$ASSETS
export PYTHONHASHSEED=0
export MUJOCO_GL=egl
export PYOPENGL_PLATFORM=egl
export OMP_NUM_THREADS=4
export OPENBLAS_NUM_THREADS=4
export MKL_NUM_THREADS=4
EOF
fi
if [ ! -f config/env.sh ]; then
    cat > config/env.sh <<EOF
# written by robospine/harnesses/hexashell/setup.sh
export SAM3_PYTHON=$PWD/.venvs/sam3/bin/python
export SAM3_CHECKPOINT_PATH=$PWD/checkpoints/sam3.pt
export HEXASHELL_PYTHON=$PWD/.venvs/policy/bin/python
export HEXASHELL_ROBOCASA_PYTHON=$PWD/.venvs/bench-robocasa/bin/python
export HEXASHELL_ROBOCASA_ENV=$PWD/.venvs/bench-robocasa/bench-env.sh
export HEXASHELL_ROBOCASA_SPLIT=$(lock robocasa_split)
unset HTTP_PROXY HTTPS_PROXY http_proxy https_proxy ALL_PROXY all_proxy
export PYTHONNOUSERSITE=1
export TMPDIR=/tmp/\$USER-hexashell; mkdir -p "\$TMPDIR"
EOF
fi

if [ "${1:-}" != "--no-assets" ] && [ "$(find $ASSETS -type f | wc -l)" != "$(lock asset_files)" ]; then
    echo "== kitchens (23 GB)"
    for type in $(lock asset_types); do
        yes y | .venvs/bench-robocasa/bin/python -m robocasa.scripts.download_kitchen_assets --type "$type" || [ "${PIPESTATUS[1]}" = 0 ]
    done
fi

[ -f checkpoints/sam3.pt ] || echo "SAM 3's weights are missing: after Hugging Face approves access,
  hf download facebook/sam3 sam3.pt --local-dir $HOME_DIR/checkpoints"
echo "== check"
check
