"""Run offline ch01–06 code cells with fixed input; verify known teaching exceptions."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1] / "courseMaterials"
# Zero-based cell indexes checked against original notebooks.
EXPECTED = {(4, 13): "KeyError", (5, 27): "KeyError", (5, 40): "TypeError",
            (5, 44): "AttributeError", (5, 45): "AttributeError", (5, 47): "AttributeError",
            (6, 29): "ValueError"}
for n in range(1, 7):
    cells = json.loads((ROOT / f"ch{n:02}.ipynb").read_text())["cells"]
    code = '''
import builtins, json
from contextlib import redirect_stdout
from io import StringIO
def fake_input(p=""):
    if N == 4:
        return "離開"
    return "+" if "運算:+,-,*,/" in p else "2"
builtins.input = fake_input
ns = {"__name__": "__main__"}
failures = []
count = 0
for i, c in enumerate(cells):
    if c["cell_type"] != "code":
        continue
    count += 1
    try:
        with redirect_stdout(StringIO()):
            exec(compile("".join(c["source"]), f"chapter:{i}", "exec"), ns)
    except Exception as e:
        failures.append([i, type(e).__name__])
print(json.dumps([count, failures]))
'''
    result = subprocess.run([sys.executable, "-c", f"N={n}\ncells={cells!r}\n" + code],
                            capture_output=True, text=True, timeout=20)
    assert result.returncode == 0, result.stderr
    count, failures = json.loads(result.stdout)
    expected = sorted((i, name) for (chapter, i), name in EXPECTED.items() if chapter == n)
    print(f"ch{n:02}: {count} cells, exceptions {failures}")
    assert sorted(map(tuple, failures)) == expected, (n, failures, expected)
print("All ch01–06 basic tests passed; only documented teaching exceptions occurred.")
