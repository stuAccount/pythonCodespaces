"""Inventory external course URLs; HEAD probes documentation only, never execute API cells."""
import concurrent.futures
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from validateLinks import documents, ROOT

URL = re.compile(r'''https?://[^\s<>"'`\[\]\\()，。；、｜]+''')
OUT = ROOT / "scripts/testResults/externalLinkAudit.csv"


def urls(text):
    for match in URL.finditer(text):
        url = match.group().rstrip(").,;:，。；、｜")
        # Markdown pipe and Chinese explanatory punctuation are not URL data.
        url = url.split("｜")[0]
        yield url


def check(item):
    url, refs = item
    docs = sorted(source for source, typ in refs if typ == "document")
    code = sorted(source for source, typ in refs if typ == "runtime")
    location = "; ".join(sorted(set(docs + code)))
    if not docs or "{" in url or "}" in url:
        return [url, location, "runtime_reference", "僅檢查程式字串；未呼叫 API、下載模型或提交資料"]
    try:
        req = Request(url, method="HEAD", headers={"User-Agent": "CourseLinkCheck/1.0"})
        with urlopen(req, timeout=5) as response:
            return [url, location, f"HTTP {response.status}", "HEAD 回應；不代表素材權限或執行成功"]
    except HTTPError as e:
        return [url, location, f"HTTP {e.code}", "HEAD 被拒絕或異常；需瀏覽器複核，非直接判定失效"]
    except (URLError, OSError, ValueError) as e:
        return [url, location, "unverified", str(e)[:220]]


def main():
    seen = defaultdict(set)
    for source, text in documents():
        # documentation links only; avoid URLs embedded in command examples in fenced blocks
        text = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*", "", text)
        for url in urls(text):
            seen[url].add((str(source.relative_to(ROOT)), "document"))
    for source in sorted((ROOT / "courseMaterials").glob("ch??.ipynb")):
        for i, c in enumerate(json.loads(source.read_text())["cells"], 1):
            if c["cell_type"] == "code":
                for url in urls("".join(c["source"])):
                    seen[url].add((f"{source.relative_to(ROOT)} cell {i}", "runtime"))
    OUT.parent.mkdir(exist_ok=True)
    prior = {}
    if "--reuse" in __import__("sys").argv and OUT.is_file():
        with OUT.open(encoding="utf-8-sig") as stream:
            prior = {row["URL"]: row for row in csv.DictReader(stream)
                     if row["Status"] == "HTTP 200"}
    def audit(item):
        url, refs = item
        if url in prior and any(typ == "document" for _, typ in refs):
            old = prior[url]
            return [url, "; ".join(sorted({source for source, _ in refs})),
                    old["Status"], old["Note"]]
        return check(item)
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        rows = list(pool.map(audit, sorted(seen.items())))
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["URL", "Source", "Status", "Note"])
        writer.writerows(rows)
    from collections import Counter
    print(f"{len(rows)} unique external URLs", dict(Counter(r[2] for r in rows)))


if __name__ == "__main__":
    main()
