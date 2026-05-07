#!/bin/zsh
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p "$PWD/.cache/fontconfig" "$PWD/.mplconfig"

export XDG_CACHE_HOME="$PWD/.cache"
export MPLCONFIGDIR="$PWD/.mplconfig"
export LOKY_MAX_CPU_COUNT="${LOKY_MAX_CPU_COUNT:-1}"

python3 main.py --no-plot "$@"
