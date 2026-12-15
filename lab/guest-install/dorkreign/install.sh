#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 - "$root/dorkreign.py" <<'PY'
import pathlib, shlex, sys
source = pathlib.Path(sys.argv[1]).resolve()
compile(source.read_bytes(), str(source), 'exec')
dest = pathlib.Path.home() / '.local/bin/dorkreign'
dest.parent.mkdir(parents=True, exist_ok=True)
with dest.open('x', encoding='utf-8') as f:
    f.write('#!/bin/sh\nexec ' + shlex.quote(sys.executable) + ' ' + shlex.quote(str(source)) + ' "$@"\n')
dest.chmod(0o755)
print("Installed:", dest)
PY
