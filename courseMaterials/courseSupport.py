"""Codespaces 課程共用小工具：工作目錄、素材、環境變數及圖片顯示。"""
from pathlib import Path
import os
import shutil

ROOT = Path(__file__).resolve().parent
# courseMaterials 是唯一教材來源；個人檔案一律在 Repository 根目錄。
STUDENT_ROOT = ROOT.parent


def copy_missing_files(source, target):
    """複製教師範例到學生工作區，不覆寫任何既有學生檔案。"""
    if not source.is_dir():
        return
    for p in source.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            dest = target / p.relative_to(source)
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                shutil.copy2(p, dest)


def enter_chapter(chapter):
    """每章獨立工作目錄；首次複製內建範例，絕不覆蓋既有檔案。"""
    if chapter not in {f"ch{i:02}" for i in range(1, 18)}:
        raise ValueError("請使用 ch01～ch17")
    target = STUDENT_ROOT / "work" / chapter
    target.mkdir(parents=True, exist_ok=True)
    copy_missing_files(ROOT / "courseData" / chapter, target)
    if chapter == "ch08":
        # 專案必須在個人 work 區操作，不能修改原本的教材。
        copy_missing_files(ROOT / "projectHello", target / "projectHello")
    os.chdir(target)
    print("目前章節工作目錄：", target.relative_to(STUDENT_ROOT))
    return target

def require_file(filename):
    p = Path(filename)
    if not p.is_file():
        raise FileNotFoundError(f"請先在左側檔案總管將教材素材上傳到 {Path.cwd()}：{filename}")
    return p

def require_secret(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"尚未設定 Codespaces Secret：{name}；此範例可先跳過。")
    return value

def cv2_imshow(image):
    """像 Colab 的 cv2_imshow 一樣，在 Notebook 內呈現 OpenCV BGR 或灰階影像。"""
    import cv2
    from IPython.display import display
    from PIL import Image
    if image is None:
        raise ValueError("圖片讀取失敗，請確認檔名及所在目錄。")
    if image.ndim == 2:
        rgb = image
    elif image.shape[2] == 4:
        rgb = cv2.cvtColor(image, cv2.COLOR_BGRA2RGBA)
    else:
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    display(Image.fromarray(rgb))

def chinese_font():
    """使用系統安裝的 Noto 字型，不在每個 Notebook 重新下載。"""
    choices = sorted(Path("/usr/share/fonts/opentype/noto").glob("NotoSansCJK-Regular.ttc"))
    if not choices:
        raise FileNotFoundError("找不到 Noto CJK 字型；請重建 devcontainer。")
    return str(choices[0])

def download_model(url, filename, min_bytes=5000):
    """只在沒有有效快取時下載；失敗不保留半成品。"""
    import requests
    target = Path(filename)
    if target.is_file() and target.stat().st_size >= min_bytes:
        return target
    temp = target.with_name(target.name + ".part")
    try:
        with requests.get(url, stream=True, timeout=(10, 60)) as response:
            response.raise_for_status()
            with temp.open("wb") as f:
                for chunk in response.iter_content(65536):
                    if chunk:
                        f.write(chunk)
        if temp.stat().st_size < min_bytes:
            raise ValueError("模型檔案尺寸異常")
        temp.replace(target)
        return target
    finally:
        temp.unlink(missing_ok=True)
