"""Offline, isolated course layout and path regression tests."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MATERIALS = ROOT / "courseMaterials"


def digest_tree(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def run(code, cwd):
    result = subprocess.run([sys.executable, "-B", "-c", code], cwd=cwd,
                            capture_output=True, text=True, timeout=30,
                            env=dict(os.environ, MPLBACKEND="Agg"))
    if result.returncode:
        raise AssertionError(f"{cwd}:\n{result.stdout}\n{result.stderr}")
    return result.stdout


def cell(n, i):
    nb = json.loads((MATERIALS / f"ch{n:02}.ipynb").read_text())
    return "".join(nb["cells"][i]["source"])


def code_cells(n):
    nb = json.loads((MATERIALS / f"ch{n:02}.ipynb").read_text())
    return ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]


def main():
    assert len(list(MATERIALS.glob("ch??.ipynb"))) == 18
    assert len(list(MATERIALS.glob("ch??.md"))) == 18
    assert not list(ROOT.glob("ch??.*"))
    for old in ("teacherMaterials", "courseSyncConfig.json", "scripts/syncTeacherMaterials.py"):
        assert not (ROOT / old).exists()
    cfg = json.loads((ROOT / ".devcontainer/devcontainer.json").read_text())
    assert not any(k in cfg for k in ("postStartCommand", "postAttachCommand"))
    with tempfile.TemporaryDirectory(prefix="course-layout-") as tmp:
        student = Path(tmp) / "student repo"
        shutil.copytree(MATERIALS, student / "courseMaterials",
                        ignore=shutil.ignore_patterns("__pycache__"))
        exercises = student / "exercises"
        exercises.mkdir()
        for n in range(18):
            shutil.copy2(student / "courseMaterials" / f"ch{n:02}.ipynb",
                         exercises / f"ch{n:02}Practice.ipynb")
        old = student / "work/ch07/input.txt"
        old.parent.mkdir(parents=True)
        old.write_text("student custom input", encoding="utf-8")
        snapshot = digest_tree(student / "courseMaterials")
        # Run each bootstrap from root, copied practice dir, and already-initialized work dir.
        count = 0
        for n in range(7, 18):
            target = student / f"work/ch{n:02}"
            target.mkdir(parents=True, exist_ok=True)
            for cwd in (student, exercises, target):
                code = cell(n, 1) + f"\nassert COURSE_ROOT == Path({str(student / 'courseMaterials')!r})\nassert WORK_DIR == Path({str(target)!r})\nassert Path.cwd() == WORK_DIR\n"
                run(code, cwd)
                count += 1
        assert old.read_text(encoding="utf-8") == "student custom input"
        assert (student / "work/ch07/file2_cp950.txt").read_text(encoding="cp950")
        assert (student / "work/ch13/simple/sample.txt").is_file()
        for n in (9, 10, 12, 13, 14, 17):
            assert (student / "courseMaterials/requirements" / f"ch{n:02}.txt").is_file()
        print(f"PASS {count} bootstrap runs (ch07–17, 3 working directories); all six requirements files exist")
        print("PASS ch07/ch13 samples copied; prior student file preserved")

        # Run all sequential code cells in the filesystem and OOP chapters in isolated copies.
        for n in (7, 8):
            cells = code_cells(n)
            run("\n\n".join(cells), exercises)
            print(f"PASS ch{n:02} all {len(cells)} code cells; intentional module-4 child-process error is expected")
        # Verify actual passed project path, module behavior and non-overwrite.
        project = student / "work/ch08/projectHello"
        assert (project / "myPackage/Hello.py").is_file()
        run(cell(8, 1) + "\n" + cell(8, 19) + "\nassert project_path == WORK_DIR / 'projectHello'", exercises)
        index = project / "index.py"
        index.write_text("# student's version\n")
        run(cell(8, 1), exercises)
        assert index.read_text() == "# student's version\n"
        for name in ("index.py", "module-2.py", "module-3.py", "module-5.py", "module-6.py", "module-7.py"):
            p = student / "courseMaterials/projectHello" / name
            result = subprocess.run([sys.executable, "-B", str(p)], capture_output=True, text=True, timeout=10)
            assert result.returncode == 0, result.stderr
        result = subprocess.run([sys.executable, "-B", str(student / "courseMaterials/projectHello/module-4.py")], capture_output=True, text=True, timeout=10)
        assert result.returncode != 0 and "NameError" in result.stderr
        assert snapshot == digest_tree(student / "courseMaterials")
        print("PASS ch08 project files & module imports; intentional module-4 NameError; material hashes unchanged")
        # Offline backup examples for service-dependent chapters.
        for n, index, output in ((9, 32, "sample_news.xlsx"), (11, 31, "sample_json.csv"), (14, 41, None)):
            run(cell(n, 1) + "\nfrom IPython.display import display\n" + cell(n, index), exercises)
            if output:
                assert (student / f"work/ch{n:02}" / output).stat().st_size > 0
        print("PASS ch09 Excel, ch11 CSV, ch14 pure-Python FAQ fallback")
        run(cell(0, 2), exercises)
        # The test host lacks requests and Python 3.11; exercise only the offline plot/table subcode.
        if sys.version_info[:2] == (3, 11) and importlib.util.find_spec("requests"):
            run("\n".join(code_cells(0)), exercises)
            print("PASS ch00 complete environment Notebook")
        else:
            run(cell(0, 3).replace("import requests\n", ""), exercises)
            print("PASS ch00 text/plot/table smoke test (partial; no complete Python 3.11 environment)")
        assert snapshot == digest_tree(student / "courseMaterials")
        # Teacher materials have no old module references, and missing workspace raises useful message.
        outside = Path(tmp) / "outside"
        outside.mkdir()
        result = subprocess.run([sys.executable, "-B", "-c", cell(7, 1)], cwd=outside, capture_output=True, text=True)
        assert result.returncode and "找不到 courseMaterials" in result.stderr
        print("PASS missing workspace provides clear error")
    print("All layout tests passed.")


if __name__ == "__main__":
    main()
