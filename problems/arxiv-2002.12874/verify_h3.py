"""Build the unchanged upstream statement, all of PR 157354, and its H3 proof."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parent.parent
PROJECT = WORKSPACE / ".oma" / "formal-conjectures"
UPSTREAM = Path("OMAStatements/S_arxiv_2002_12874.lean")
STATEMENT_BLOB = "be9a8396ab57fbc72fb551302fb71d5aaf750704"
REDUCTION_BLOB = "68abbda1050206ad56acd09b23c6fe162e192264"


def check_blob(path, expected):
    contents = path.read_bytes()
    header = f"blob {len(contents)}\0".encode("ascii")
    actual = hashlib.sha1(header + contents).hexdigest()
    if actual != expected:
        raise ValueError(f"{path}: expected Git blob {expected}, got {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_lean = WORKSPACE / ".oma/lean-4.33.1-windows/bin/lean.exe"
    parser.add_argument("--lean", default=str(default_lean) if default_lean.exists() else "lean")
    parser.add_argument("--statement", type=Path, default=PROJECT / ".lake/build/lib/lean" / UPSTREAM)
    parser.add_argument("--reduction", type=Path, default=WORKSPACE / ".oma/tmp/dyck-pr157354.lean")
    args = parser.parse_args()
    check_blob(args.statement, STATEMENT_BLOB)
    check_blob(args.reduction, REDUCTION_BLOB)
    with tempfile.TemporaryDirectory(prefix="dyck-h3-") as directory:
        stage = Path(directory)
        (stage / UPSTREAM.parent).mkdir()
        shutil.copyfile(args.statement, stage / UPSTREAM)
        shutil.copyfile(args.reduction, stage / "RomechenkoR1.lean")
        modules = ["Folding", "MarkedSpecialization", "MarkedAnalytic", "MarkedH3"]
        for name in modules:
            shutil.copyfile(HERE / f"{name}.lean", stage / f"{name}.lean")
        env = os.environ.copy()
        packages = PROJECT / ".lake/packages"
        paths = [str(stage)]
        if env.get("LEAN_PATH"):
            paths += env["LEAN_PATH"].split(os.pathsep)
        if packages.is_dir():
            paths.extend(str(p / ".lake/build/lib/lean") for p in packages.iterdir() if p.is_dir())
        env["LEAN_PATH"] = os.pathsep.join(paths)

        def compile_module(path, strict=True):
            arguments = [args.lean]
            if strict:
                arguments.append("-DwarningAsError=true")
            arguments += ["-R", str(stage), "-o", str(path.with_suffix(".olean")), str(path)]
            print(f"Checking {path.name}", flush=True)
            subprocess.run(arguments, env=env, cwd=stage, check=True)

        # The official file itself contains the site's conjecture placeholder.
        # The final axiom audit checks that the H3 proof does not use it.
        compile_module(stage / UPSTREAM, strict=False)
        compile_module(stage / "RomechenkoR1.lean", strict=False)
        for name in modules:
            compile_module(stage / f"{name}.lean")
        audit = stage / "AuditH3.lean"
        audit.write_text(
            "import RomechenkoR1\nimport MarkedH3\n"
            "namespace OMA.R_arxiv_2002_12874_R1\n"
            "theorem verifiedH3 : H3 := Elizalde.Marked.h3\n"
            "#print axioms verifiedH3\nend OMA.R_arxiv_2002_12874_R1\n",
            encoding="utf-8",
        )
        result = subprocess.run(
            [args.lean, "-DwarningAsError=true", "-R", str(stage), str(audit)],
            env=env, cwd=stage, text=True, capture_output=True, check=True,
        )
        print(result.stdout, end="")
        axiom_report = result.stdout.split("depends on axioms:", 1)[-1].strip()
        if axiom_report != "[propext, Classical.choice, Quot.sound]":
            raise ValueError(f"Unexpected axiom report: {axiom_report}")


if __name__ == "__main__":
    main()
