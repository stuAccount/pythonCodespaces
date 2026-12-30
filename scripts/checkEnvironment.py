"""Codespaces 建置後的基礎環境檢查；不呼叫外部服務、不下載模型。"""
import importlib
import shutil
import sys
from pathlib import Path
assert sys.version_info[:2] == (3, 11), f"預期 Python 3.11，實際為 {sys.version}"
for name in ("ipykernel", "requests", "bs4", "numpy", "pandas", "matplotlib", "PIL", "openpyxl"):
    module = importlib.import_module(name)
    print(f"OK {name}: {getattr(module, '__version__', '已載入')}")
for name in ("ffmpeg", "tesseract"):
    assert shutil.which(name), f"缺少系統工具 {name}"
    print(f"OK {name}")
assert Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc").is_file(), "缺少 Noto CJK 字型"
print("基礎環境檢查完成，請將 courseMaterials/ch00.ipynb 複製到 exercises/ 後開啟並選擇 Python 3.11 (課程)。")
