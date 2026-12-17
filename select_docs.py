from pathlib import Path
from unicodedata import normalize

data = Path(__file__).parent / "data"
files = sorted(p for p in data.rglob("*") if p.suffix.lower() in (".pdf", ".hwp"))

def name(p):  # 비교하기 쉽게 이름 정리
    return normalize("NFC", p.name).replace(" ", "")

picked = [p for p in files if p.suffix.lower() == ".pdf"]  # 1) PDF 전부

def add(words, limit):  # words가 모두 들어간 문서를 limit개까지 추가
    found = [p for p in files if p not in picked and all(w in name(p) for w in words)]
    picked.extend(found[:min(limit, 10 - len(picked))])

# 2) 가이드 질문 예시에 나온 문서
for words in (["국민연금", "이러닝"], ["원자력", "선량"], ["고려대", "포털"], ["광주과학기술원", "학사"]):
    if any(all(w in name(p) for w in words) for p in picked):
        continue  # 이미 PDF로 들어 있음
    before = len(picked)
    add(words, 1)
    if len(picked) == before:
        print("못 찾음:", " ".join(words))

# 3) 남은 자리는 교육 관련 문서, 그래도 모자라면 아무 문서
for w in ("교육", "학습", "이러닝", "학사", ""):
    add([w], 10)

(data / "selected.txt").write_text("\n".join(normalize("NFC", p.name) for p in picked), encoding="utf-8")
print("고른 문서:", len(picked), "개")
for i, p in enumerate(picked, 1):
    print(i, normalize("NFC", p.name))
