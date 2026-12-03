"""Build or check the private research notebook snapshot from the original workspace."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


SECTIONS = ("prize", "tournaments", "graph", "diophantine",
            "asymptotic-lean", "tournament-kernel-lean")
EXTENSIONS = set("""
    .md .txt .tex .py .lean .gp .sage .cpp .c .hpp .h .sh .cmd .ps1
    .json .jsonl .sing .ms .log .out .dat .tree .g6 .npy .npz .gz
""".split())
SKIP_NAMES = {"platform.json", "claude-exploration.json", "brief.txt"}
# These particular working files contain operational notes, internal identifiers,
# or complete reference arrays transcribed from other authors.
LOCAL_ONLY = {
    "prize/boyer-bimagic/Boyer-4b-研究目标.md",
    "prize/boyer-bimagic/near_square_masks.py",
    "prize/boyer-bimagic/sixth_cube_mobius.py",
    "prize/boyer-bimagic/sixth_cube_shirakawa.py",
    "prize/boyer-bimagic/two-latin-rich-01-exact.log",
    "prize/boyer-bimagic/two-latin-rich-06-exact.log",
    "prize/boyer-products/bellver_transform.py",
    "prize/boyer-products/howell.py",
    "prize/boyer-products/positive_five.py",
    "prize/boyer-products/toric5.py",
    "prize/cubic-abundance.md",
    "tournaments/T10-proof.md",
    "tournaments/claude-independent-exploration.md",
}
MANIFEST = "SHA256SUMS.txt"


def originals(root):
    files = {}
    for section in SECTIONS:
        directory = root / section
        if not directory.is_dir():
            raise FileNotFoundError(directory)
        for path in directory.rglob("*"):
            relative = path.relative_to(root)
            if any(p.startswith(".") or p in {"tmp", "__pycache__"} for p in relative.parts):
                continue
            if path.is_symlink() or not path.is_file():
                continue
            name = relative.as_posix()
            if path.name in SKIP_NAMES or name in LOCAL_ONLY or path.stat().st_size == 0:
                continue
            if path.suffix.lower() in EXTENSIONS:
                files[name] = path
    return files


def entry(name):
    item = ZipInfo(name, date_time=(2026, 12, 4, 0, 0, 0))
    item.create_system = 3
    item.external_attr = 0o100644 << 16
    item.compress_type = ZIP_DEFLATED
    return item


def verify(snapshot, files):
    with ZipFile(snapshot) as archive:
        names = archive.namelist()
        if len(names) != len(files) + 1 or set(names) != set(files) | {MANIFEST}:
            raise ValueError("Snapshot file list differs from source")
        expected = []
        for name, path in sorted(files.items()):
            digest = sha256(path.read_bytes()).hexdigest()
            if sha256(archive.read(name)).hexdigest() != digest:
                raise ValueError(f"Content differs: {name}")
            expected.append(f"{digest}  {name}\n")
        if archive.read(MANIFEST) != "".join(expected).encode():
            raise ValueError("Manifest differs from source")


def build(snapshot, files):
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=snapshot.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        with ZipFile(temporary, "w") as archive:
            rows = []
            for name, source in sorted(files.items()):
                data = source.read_bytes()
                archive.writestr(entry(name), data)
                rows.append(f"{sha256(data).hexdigest()}  {name}\n")
            archive.writestr(entry(MANIFEST), "".join(rows).encode())
        verify(temporary, files)
        temporary.replace(snapshot)
    finally:
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="original gold-research directory")
    parser.add_argument("snapshot", type=Path, help="target ZIP")
    parser.add_argument("--check", action="store_true", help="compare existing ZIP with source")
    args = parser.parse_args()
    files = originals(args.source)
    if args.check:
        verify(args.snapshot, files)
    else:
        build(args.snapshot, files)
    for section, count in sorted(Counter(n.split("/")[0] for n in files).items()):
        print(section, count)
    print(f"{len(files)} source files; {args.snapshot.stat().st_size} ZIP bytes")
    print(sha256(args.snapshot.read_bytes()).hexdigest())
