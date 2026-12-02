"""Download checksum-verified public CALPOST 7.1.0 source and patch for gfortran."""
import hashlib
import io
from pathlib import Path
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "source"
URL = "https://www.calpuff.org/calpuff/download/Mod7_Files/CALPOST_v7.1.0_L141010.zip"
EXPECTED_SHA256 = "56887dc4fc5f6144c65be3d89d73f60a7b5775518b44941c894486cc3114d491"

def replace_once(content, old, new, label):
    n = content.count(old)
    if n != 1:
        raise RuntimeError(f"{label}: expected one matching source statement, found {n}")
    return content.replace(old, new, 1)

req = urllib.request.Request(URL, headers={"User-Agent": "CALPOST-GitHubActions-build/1.0"})
with urllib.request.urlopen(req, timeout=120) as response:
    archive = response.read()
digest = hashlib.sha256(archive).hexdigest()
print(f"Public CALPOST ZIP SHA256: {digest}")
if digest != EXPECTED_SHA256:
    raise RuntimeError("Official ZIP checksum differs from inspected source. Build stopped.")

OUT.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    for member in z.infolist():
        name = Path(member.filename).name
        if not name or Path(name).suffix.lower() not in {".for", ".pst", ".crd", ".cal"}:
            continue
        target = OUT / name
        if target.exists():
            raise RuntimeError(f"Duplicate archive basename: {name}")
        target.write_bytes(z.read(member))

params = OUT / "params.pst"
data = params.read_bytes()
data = replace_once(data, b"PARAMETER(mxdrec=10000, mxring=40)", b"PARAMETER(mxdrec=25000, mxring=40)", "MXDREC")
params.write_bytes(data)

source = OUT / "calpost.for"
data = source.read_bytes()
for old, new in [
    (b"read(line_ver(17:32),'(f)') rver", b"read(line_ver(17:32),*) rver"),
    (b"read(line_ver((i1+4):32),'(f)') rver", b"read(line_ver((i1+4):32),*) rver"),
    (b"read(awork2(1:n2),'(i)') irmap(nsamp)", b"read(awork2(1:n2),*) irmap(nsamp)")
]:
    data = replace_once(data, old, new, old.decode("ascii"))
source.write_bytes(data)
print(f"Prepared {len(list(OUT.iterdir()))} include/source files. MXDREC=25000.")
