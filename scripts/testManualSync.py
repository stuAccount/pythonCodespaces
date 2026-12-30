"""Simulate teacher main -> student's fork -> existing Codespace using local Git."""
import subprocess
import tempfile
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def git(cwd, *args, check=True):
    result = subprocess.run(["git", "-c", "user.name=Course Test", "-c",
                             "user.email=test@example.invalid", *args],
                            cwd=cwd, capture_output=True, text=True, timeout=30)
    if check and result.returncode:
        raise AssertionError(result.stderr)
    return result


def pull(cwd):
    git(cwd, "fetch", "origin", "main")
    return git(cwd, "merge", "--ff-only", "--no-overwrite-ignore", "FETCH_HEAD", check=False)


def main():
    with tempfile.TemporaryDirectory(prefix="manual-sync-") as temp:
        base = Path(temp)
        teacher = base / "teacher"
        shutil.copytree(ROOT, teacher, ignore=shutil.ignore_patterns(".git", ".venv", "work", "exercises", "teacherMaterials*", ".courseSync", "__pycache__"))
        (teacher / "exercises").mkdir()
        shutil.copy2(ROOT / "exercises/README.md", teacher / "exercises/README.md")
        git(teacher, "init", "-b", "main")
        git(teacher, "add", ".")
        git(teacher, "commit", "-m", "Course v1")
        fork = base / "student.git"
        git(base, "clone", "--bare", str(teacher), str(fork))
        student = base / "student"
        git(base, "clone", str(fork), str(student))
        git(fork, "remote", "add", "upstream", str(teacher))
        # Student saved work, ignored by default. Existing tracked work is also tested.
        practice = student / "exercises/ch00Practice.ipynb"
        practice.write_text("student practice")
        work = student / "work/ch07"
        work.mkdir(parents=True)
        (work / "input.txt").write_text("student input")
        tracked = student / "exercises/oldTracked.py"
        tracked.write_text("old committed student file")
        git(student, "add", "-f", "exercises/oldTracked.py")
        git(student, "commit", "-m", "Previously tracked exercise")
        git(student, "push", "origin", "main")
        tracked.write_text("modified tracked student file")
        assert git(student, "check-ignore", "exercises/ch00Practice.ipynb", "work/ch07/input.txt").returncode == 0

        course = teacher / "courseMaterials/ch00.md"
        course.write_text(course.read_text() + "\nTeacher version 2\n")
        git(teacher, "add", "courseMaterials/ch00.md")
        git(teacher, "commit", "-m", "Update lesson")
        # Simulate GitHub Sync fork: merge teacher changes into the student's main.
        git(fork, "fetch", "upstream", "main")
        # A bare fork cannot merge using a worktree. Use a temporary checkout as GitHub's server operation.
        server = base / "server"
        git(base, "clone", str(fork), str(server))
        git(server, "fetch", str(teacher), "main")
        git(server, "merge", "--no-edit", "FETCH_HEAD")
        git(server, "push", "origin", "main")
        assert not (student / "courseMaterials/ch00.md").read_text().endswith("Teacher version 2\n")
        assert pull(student).returncode == 0
        assert (student / "courseMaterials/ch00.md").read_text().endswith("Teacher version 2\n")
        assert practice.read_text() == "student practice"
        assert (work / "input.txt").read_text() == "student input"
        assert tracked.read_text() == "modified tracked student file"
        print("PASS Sync fork simulation then local update; ignored and tracked modified student work unchanged")

        # A teacher must not add a conflicting student path, even if ignored.
        git(server, "pull", "--ff-only")
        collision = server / "exercises/ch00Practice.ipynb"
        collision.write_text("bad upstream collision")
        git(server, "add", "-f", "exercises/ch00Practice.ipynb")
        git(server, "commit", "-m", "Simulated forbidden collision")
        git(server, "push", "origin", "main")
        assert pull(student).returncode != 0
        assert practice.read_text() == "student practice"
        print("PASS no-overwrite-ignore refuses upstream collision with ignored exercise")

        # If local commits diverge, refuse a fast-forward rather than force.
        tracked.write_text("different student commit")
        git(student, "add", "exercises/oldTracked.py")
        git(student, "commit", "-m", "Local-only student commit")
        assert pull(student).returncode != 0
        assert tracked.read_text() == "different student commit"
        print("PASS diverged local branch refuses automatic merge")
    print("All manual sync tests passed.")


if __name__ == "__main__":
    main()
