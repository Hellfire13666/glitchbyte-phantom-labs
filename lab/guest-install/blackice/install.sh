#!/bin/sh
set -eu
command -v python3 >/dev/null || { echo 'Install Python 3 first.'; exit 1; }
python3 - <<'PYBLACKICE'
import base64, hashlib, io, os, pathlib, shlex, shutil, tempfile, zipfile
payload = (
    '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'
    'f5/DpTd8oxSiM4k7vQB93vLsjLkUuZMWgIaqK9zt6GVN5VhOVr7+7D9HgU/eY/8BUEsDBBQAAAAIAEUSb10Qb6CC7gMAAACQ'
    'AAAzAAAAQkxBQ0tJQ0UtVE9YSUMtTUFUUklYLUNPTlNPTEUtdjYvZGVtby12YXVsdC5zcWxpdGUz7dxda9tWGAfwI1mxo67O'
    '2Z0oiRctsKVmSSz5JbYzukxJ1S5r4qSeAyslCNk+rkX9kkpyCL1zoGMX+xAbjN3tE4xejA32FXo51rveD3Y52Urql9juIKwp'
    '7f+HJUvnRNLRw/HFo0fkq7vblsvkStOum66cIO8TjiOfyzIhZMpbRNIjnC5nOPJqU2Tl8aMw/YdMX31KaIj+MfPezLPw9+E/'
    'rz4Ns/9wPAAAAAAAgK/9USgkLS5yJ6JrFmvMYY5jNRtGzWo8dAZ2pjfzulbQ5YK2sa3LA13Xz/assryVK+i39byc2y3Iuf3t'
    '7aWWXZML+teFXouXKbUaZcNqDLfv5bd2tPw9+Y5+r++UnTNEo9npoLSzyBGrUWbHzqOal3EZZsttdveNgeEY6sCu+NlUUJIk'
    '7qB7g92m7io4cEP+jbwcbN9QotFgULohjbv06SW7X6H2l4GQNDvLnTz0o9ls2SVvLP6XMBhBv3Fi7Py/MRpmnQ3Fqmg6zDgf'
    'WqdqxlOrQ42u5daGjx8T6r4LRqPLQlDSZseG3B+/F2x/Y6p9gwtJkQh3stM/k84mkcOPmj/O9b7b7hvTkmzVD5u2y8pGyy0N'
    'zxObdfqMqulUB7vk/dzW3X19SWaNB1Zj+J5PQ26UvOnnngt2NMYHpc3IK2ZYb3I5Ae/XM935CYW9haPfEe8DAAAAAAAAAK+B'
    'zYXIejsc4+JKfHVZVZfVZEHNrqnpNTX1iaKsKQrLJlaTiZKSTFZMNZvMxovpNKtkVDWRyDK1orBEIpnJZpMpVU2lU6WUWsyk'
    'V9NKJa4mMkWVZfa+0HKF3R35pq7vyUfKSpK/Qjr5/y/E+wAAAAAAAADAm+em0A6LF30i0Kn/83SG0G+8FQAAAAAAAMA74YgP'
    'iVKqHc5qtwp6vuq6h85aLMaOzfphja007Qcx5YLyzGGmXarKmreyjpisVVxmH3Mh8Zp33U839Fu7ef21XHiDVZo269T/efqC'
    '0Bf078uOPgAAAAAAAABc1BVBlLjucw3e27wm+o8aOvV/gX5L6HP6O/3J2wAAAAAAAACA/82cwGvDZf8Gc2P+v/2bC5zv7bwU'
    '4FRNm5UjPL85qtdm9eYRK89y/PqobrNcZuVO/V+gTwh9Qp/T3+iPlx0HAAAAAAAAgLfWBwGNG5/8C6O6e9l/YD6wObL7NP3n'
    '5wLr4tj836//3yb0Gf2ZPvY2AAAAAAAAAGAcVRBELTE+h7+/4L9uv7AkL3TfwV84UAOjDunl9SMOifKCuPnhhFz/5TEHH3OC'
    'uD4/Nu2/f3ZKv/7fJrRN/6K/0h8uO5AAAAAAAAAAb6V5QZxY/B/Z31f9lwVxcvk/IogT6v//AlBLAQIUAxQAAAAIAKkSb10Q'
    'nb0w5RUAAPg8AAA0AAAAAAAAAAAAAACkgQAAAABCTEFDS0lDRS1UT1hJQy1NQVRSSVgtQ09OU09MRS12Ni9ibGFja2ljZV9j'
    'b25zb2xlLnB5UEsBAhQDFAAAAAgAqRJvXacdnU9iBAAAdggAADAAAAAAAAAAAAAAAKSBNxYAAEJMQUNLSUNFLVRPWElDLU1B'
    'VFJJWC1DT05TT0xFLXY2L3Rlc3RfY29uc29sZS5weVBLAQIUAxQAAAAIAEUSb12ubBThfAAAAIQAAAAuAAAAAAAAAAAAAACk'
    'gecaAABCTEFDS0lDRS1UT1hJQy1NQVRSSVgtQ09OU09MRS12Ni9TVEFSVC1ERU1PLnNoUEsBAhQDFAAAAAgAqRJvXVZHaEOY'
    'AgAACAQAACsAAAAAAAAAAAAAAKSBrxsAAEJMQUNLSUNFLVRPWElDLU1BVFJJWC1DT05TT0xFLXY2L1JFQURNRS50eHRQSwEC'
    'FAMUAAAACABFEm9dEG+ggu4DAAAAkAAAMwAAAAAAAAAAAAAApIGQHgAAQkxBQ0tJQ0UtVE9YSUMtTUFUUklYLUNPTlNPTEUt'
    'djYvZGVtby12YXVsdC5zcWxpdGUzUEsFBgAAAAAFAAUA1gEAAM8iAAAAAA=='
)
raw = base64.b64decode(''.join(payload), validate=True)
expected = "0cf25db47c000c48182774db5a4fd60af7e2243a0170d62c38f501253f5097a8"
if hashlib.sha256(raw).hexdigest() != expected:
    raise SystemExit("BLACK ICE v6: checksum mismatch")
base = pathlib.Path.home() / ".local/share/glitchbyte/blackice-v6"
folder = base / "BLACKICE-TOXIC-MATRIX-CONSOLE-v6"
bin_dir = pathlib.Path.home() / ".local/bin"
launcher = bin_dir / "blackice"
if folder.exists() or folder.is_symlink() or launcher.exists() or launcher.is_symlink():
    raise SystemExit("STOP: existing BLACK ICE files or launcher preserved")
allowed = {"blackice_console.py", "test_console.py", "START-DEMO.sh", "README.txt", "demo-vault.sqlite3"}
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    names = z.namelist()
    if len(names) != len(allowed) or set(names) != {folder.name + "/" + n for n in allowed}:
        raise SystemExit("Unexpected package contents")
    base.mkdir(parents=True, exist_ok=True)
    bin_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".blackice-", dir=base) as temp:
        stage = pathlib.Path(temp)
        for name in allowed:
            (stage / name).write_bytes(z.read(folder.name + "/" + name))
        folder.mkdir()
        for name in allowed:
            shutil.copyfile(stage / name, folder / name)
python = shutil.which("python3")
with launcher.open("x", encoding="utf-8") as f:
    f.write("#!/bin/sh\nexec " + shlex.quote(python) + " -B " + shlex.quote(str(folder / "blackice_console.py")) + ' --demo "$@"\n')
os.chmod(launcher, 0o700)
print("BLACK ICE v6 // FILES INSTALLED")
print("START COMMAND // blackice")
PYBLACKICE
