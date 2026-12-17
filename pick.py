from pathlib import Path
from unicodedata import normalize
import csv

data = Path(__file__).parent / "data"
files = sorted(p for p in data.rglob("*") if p.suffix.lower() in (".pdf", ".hwp"))

print("== PDF ==")
for p in files:
    if p.suffix.lower() == ".pdf":
        print(p.name)

for k in ["국민연금", "원자력", "고려대", "광주과학기술원", "교육", "학습", "이러닝"]:
    print(f"\n== {k} ==")
    for p in files:
        if k in normalize("NFC", p.name):  # 맥의 한글 파일명 문제 방지
            print(p.name)

for p in data.rglob("*.csv"):
    with open(p, encoding="utf-8-sig", newline="") as f:
        print("\ncsv 열 이름:", next(csv.reader(f)))
