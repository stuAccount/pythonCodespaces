"""Check project-local Markdown links (including Notebook markdown cells and HTML images)."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def documents():
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".venv", "work", "teacherMaterials"} for part in path.relative_to(ROOT).parts):
            continue
        yield path, path.read_text(encoding="utf-8")
    for path in sorted((ROOT / "courseMaterials").glob("ch??.ipynb")):
        for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
            if cell["cell_type"] == "markdown":
                yield path, "".join(cell["source"])


def destinations(text):
    # Markdown links and images, plus HTML href/src attributes; code fences excluded.
    text = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*", "", text)
    return (re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text)
            + re.findall(r'''(?:href|src)\s*=\s*["']([^"']+)["']''', text, re.I))


def main():
    count = 0
    external = set()
    for source, text in documents():
        for link in destinations(text):
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                external.add(link)
                continue
            if not parts.path:
                continue
            path = (source.parent / unquote(parts.path)).resolve()
            assert path.is_relative_to(ROOT) and path.exists(), f"{source.relative_to(ROOT)} → {link}"
            count += 1
    print(f"PASS {count} local Markdown/Notebook links; {len(external)} external linked URLs (availability separate)")


if __name__ == "__main__":
    main()
