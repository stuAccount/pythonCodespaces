"""只做 Notebook JSON/語法檢查，不執行程式、不連線、不安裝套件。"""
from pathlib import Path
import ast
import json
from IPython.core.inputtransformer2 import TransformerManager

root = Path(__file__).resolve().parents[1] / "courseMaterials"
tm = TransformerManager()
checked = 0
for i in range(18):
    path = root / f"ch{i:02}.ipynb"
    nb = json.loads(path.read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4
    assert len({c["id"] for c in nb["cells"]}) == len(nb["cells"])
    for k, cell in enumerate(nb["cells"], 1):
        if cell["cell_type"] == "code":
            code = "".join(cell["source"])
            compile(tm.transform_cell(code), f"{path.name}:{k}", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
            checked += 1
print(f"18 份 Notebook / {checked} 個程式格：JSON 與 IPython 語法檢查通過。")
