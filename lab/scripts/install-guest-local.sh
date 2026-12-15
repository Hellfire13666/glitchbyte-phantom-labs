#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
name=${1:-}
case "$name" in
  screamframe) script='tools/screamframe-pixel-autopsy/screamframe_pixel_autopsy.py' ;;
  ghostmark) script='tools/ghostmark_integrity_atlas.py' ;;
  hexwake) script='tools/hexwake_palette_foundry.py' ;;
  cipherbox) script='tools/phantom_cipherbox.py' ;;
  artvault) script='tools/glitchbyte-art-vault-converter/glitchbyte_art_new_only_v2.py' ;;
  *) echo 'Choose screamframe, ghostmark, hexwake, cipherbox or artvault'; exit 2 ;;
esac
command -v python3 >/dev/null
test -f "$root/$script"
bin="$HOME/.local/bin"
mkdir -p "$bin"
dest="$bin/$name"
if [ -e "$dest" ] || [ -L "$dest" ]; then echo "STOP: launcher already exists: $name"; exit 1; fi
py=$(command -v python3)
if [ "$name" = screamframe ]; then
  python3 -c 'import PIL' || { echo 'Install python3-pil first'; exit 1; }
fi
if [ "$name" = artvault ]; then
  python3 -c 'import PIL' || { echo 'Install python3-pil first'; exit 1; }
fi
python3 - "$dest" "$py" "$root/$script" <<'PY'
import os, shlex, sys
dest, py, script = sys.argv[1:]
with open(dest, 'x', encoding='utf-8') as f:
    f.write('#!/bin/sh\nexec ' + shlex.quote(py) + ' ' + shlex.quote(script) + ' "$@"\n')
os.chmod(dest, 0o700)
PY
echo "START // $name"
echo 'Keep the source checkout; launcher points to it.'
