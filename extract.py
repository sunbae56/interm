from pathlib import Path
import pymupdf

data = Path(__file__).parent / "data"
out = data / "text"          # 꺼낸 글자를 저장할 폴더
out.mkdir(exist_ok=True)

files = [p for p in data.rglob("*") if p.is_file()]
pdfs = sorted(p for p in files if p.suffix.lower() == ".pdf")
hwps = [p for p in files if p.suffix.lower() == ".hwp"]
print("PDF:", len(pdfs), "개 / HWP:", len(hwps), "개")

for i, p in enumerate(pdfs):
    with pymupdf.open(p) as doc:
        pages = len(doc)
        text = "\n".join(page.get_text() for page in doc)
    (out / f"{p.stem}.txt").write_text(text, encoding="utf-8")
    print(f"{i}번 | {pages}쪽 | {len(text)}자")