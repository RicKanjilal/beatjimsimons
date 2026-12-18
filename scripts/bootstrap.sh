#!/usr/bin/env bash
# Creates the shared venv + data dir used by every agent on this machine.
# Usage: source scripts/bootstrap.sh   (idempotent; puts the venv's python on PATH)
export IMI_HOME="${IMI_HOME:-$HOME/.imi}"
export IMI_DATA_DIR="${IMI_DATA_DIR:-$IMI_HOME/data}"
mkdir -p "$IMI_DATA_DIR"
_here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ ! -x "$IMI_HOME/venv/bin/python" ]; then
  python3 -m venv "$IMI_HOME/venv"
fi
# flock so parallel agents don't pip-install concurrently
flock "$IMI_HOME/.pip.lock" "$IMI_HOME/venv/bin/pip" install -q -r "$_here/requirements.txt"
export PATH="$IMI_HOME/venv/bin:$PATH"
export PYTHONPATH="$_here${PYTHONPATH:+:$PYTHONPATH}"
