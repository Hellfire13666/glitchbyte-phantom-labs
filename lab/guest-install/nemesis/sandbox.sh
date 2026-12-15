#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
# Disposable offline classroom environment; no package downloads.
sandbox=$(mktemp -d)
trap 'rm -rf -- "$sandbox"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
python3 -m venv --without-pip "$sandbox/venv"
"$sandbox/venv/bin/python" -I "$root/nemesis.py" "$@"
