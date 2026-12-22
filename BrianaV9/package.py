"""Package tested MSVC artifacts and their actual corresponding sources."""
import hashlib
import os
from pathlib import Path
import struct
import subprocess
import zipfile

root = Path.cwd().parent
output = root / "dist"
output.mkdir(exist_ok=True)
target = Path(os.environ["CARGO_TARGET_DIR"]) / "x86_64-pc-windows-msvc" / "release"
base = "Briana-Complete-v9-VISF-0.1.25"
binary = output / (base + "-Windows-x64.zip")
source = output / (base + "-Source.zip")
patch = root / "BrianaV9/Briana-Complete-v9.patch"
notes = root / "BrianaV9/README.md"
binaries = {"bbc_mods.dll": target / "bbc_mods.dll", "mods/salon_plus.dll": target / "salon_plus.dll"}
sha = lambda b: hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(binary, "w", zipfile.ZIP_DEFLATED) as z:
    sums = []
    for name, file in binaries.items():
        data = file.read_bytes()
        pe = struct.unpack_from("<I", data, 0x3c)[0]
        assert data[:2] == b"MZ" and data[pe:pe+4] == b"PE\x00\x00"
        machine, = struct.unpack_from("<H", data, pe+4)
        characteristics, magic = struct.unpack_from("<HH", data, pe+22)
        assert machine == 0x8664 and magic == 0x20b and characteristics & 0x2000
        if name == "bbc_mods.dll":
            for marker in (b"Briana Complete v9 | VISF 0.1.25", b"Duo roster installed: Jason + cs_briana", b"Briana outfit slot", b"Briana Identity", b"Briana auto outfit"):
                assert marker in data, marker
        print(name, len(data), sha(data))
        z.writestr(name, data)
        sums.append(f"{sha(data)}  {name}\n")
    z.write(notes, "README.md")
    z.write(patch, patch.name)
    z.write(root / "Briana/briana-ui.ini", "briana-ui.ini")
    z.write("LICENSE")
    z.writestr("SHA256.txt", "".join(sums))
tree = subprocess.check_output(["git", "write-tree"], text=True).strip()
subprocess.run(["git", "archive", "--format=zip", "--prefix=src/", "-o", str(source), tree, "LICENSE", "Cargo.toml", "Cargo.lock", "src", "payload",
    "mods/classic-mode", "mods/first-person", "mods/salon-plus", "mods/undress-wardrobe",
    "mods/intimacy/Cargo.toml", "mods/intimacy/src", "mods/intimacy/assets"], check=True)
with zipfile.ZipFile(source, "a", zipfile.ZIP_DEFLATED) as z:
    z.write(patch, patch.name)
    z.write(notes, "README.md")
    z.write(root / "BrianaV9/package.py", "package.py")
    z.write(root / ".github/workflows/briana-visf-0125.yml", "build.yml")
    for folder in ("mods/classic-mode", "mods/first-person", "payload", "mods/salon-plus", "mods/undress-wardrobe", "mods/intimacy"):
        p = Path(folder) / "Cargo.lock"
        name = "src/" + p.as_posix()
        if p.exists() and name not in z.namelist():
            z.write(p, name)
with zipfile.ZipFile(binary) as z:
    assert z.testzip() is None
    assert {n for n in z.namelist() if n.endswith(".dll")} == set(binaries)
with zipfile.ZipFile(source) as z:
    assert z.testzip() is None
    assert {"src/LICENSE", "src/mods/undress-wardrobe/src/swap/identity.rs",
            "src/src/pause_entries/briana_images.rs"}.issubset(z.namelist())
(output / "SHA256SUMS.txt").write_bytes("".join(f"{sha(p.read_bytes())}  {p.name}\n" for p in (binary, source)).encode())
