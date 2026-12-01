#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 - "$root" <<'END'
import pathlib, shlex, sys
root=pathlib.Path(sys.argv[1]); app=root/'domaininfo.py'
for f in (app,root/'purple_venom_banner.py'): compile(f.read_bytes(),str(f),'exec')
dest=pathlib.Path.home()/'.local/bin/domaininfo'
dest.parent.mkdir(parents=True,exist_ok=True)
try:
    with dest.open('x') as f: f.write('#!/bin/sh\nexec '+shlex.quote(sys.executable)+' '+shlex.quote(str(app))+' "$@"\n')
except FileExistsError:
    sys.exit('Existing launcher preserved. Use python3 domaininfo.py from this guest folder.')
dest.chmod(0o755)
print('PURPLE VENOM // Guest launcher installed')
END
