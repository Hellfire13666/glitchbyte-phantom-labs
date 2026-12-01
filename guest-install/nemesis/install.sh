#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 - "$root/nemesis.py" <<'PY'
import pathlib, shlex, sys
source = pathlib.Path(sys.argv[1]).resolve()
compile(source.read_bytes(), str(source), 'exec')
dest = pathlib.Path.home() / '.local/bin/nemesis'
dest.parent.mkdir(parents=True, exist_ok=True)
try:
    with dest.open('x', encoding='utf-8') as f:
        f.write('#!/bin/sh\nexec ' + shlex.quote(sys.executable) + ' ' + shlex.quote(str(source)) + ' "$@"\n')
except FileExistsError:
    print("Existing NEMESIS launcher preserved. Run python3 nemesis.py to preview this separate guest edition.")
    sys.exit(1)
dest.chmod(0o755)
print("NEMESIS Signature guest launcher installed.")
PY
