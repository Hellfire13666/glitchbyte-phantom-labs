#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
command -v python3 >/dev/null
python3 - "$root/rainbow.py" <<'PY'
import os, pathlib, shlex, sys
source = pathlib.Path(sys.argv[1]).resolve()
compile(source.read_bytes(), str(source), 'exec')
dest = pathlib.Path.home() / '.local/bin/rainbow'
dest.parent.mkdir(parents=True, exist_ok=True)
with dest.open('x', encoding='utf-8') as f:
    f.write('#!/bin/sh\nif [ "$#" -eq 0 ]; then set -- --preview; fi\nexec ' + shlex.quote(sys.executable) + ' ' + shlex.quote(str(source)) + ' "$@"\n')
os.chmod(dest, 0o700)
print('RAINBOW // FILES INSTALLED')
print('START COMMAND // rainbow')
print('Keep the source checkout in place.')
PY
