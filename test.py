from pathlib import Path
from collections import Counter
import csv

data = Path(__file__).parent / "data"
files = [p for p in data.rglob("*") if p.is_file()]

# 확장자별 파일 개수
print("data 폴더 있음?", data.exists())
print("파일 종류:", Counter(p.suffix.lower() for p in files))

# csv가 있으면 열 이름만 출력
for p in files:
    if p.suffix.lower() == ".csv":
        with open(p, encoding="utf-8-sig") as f:
            print("csv 열 이름:", next(csv.reader(f)))