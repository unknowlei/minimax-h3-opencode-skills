#!/usr/bin/env bash
set -euo pipefail

script_dir="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' 'python3 is required to validate the MiniMax H3 skills.' >&2
  exit 127
fi

exec python3 "$script_dir/validate_skills.py"
