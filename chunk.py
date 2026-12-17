from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

folder = Path(__file__).parent / "data" / "text"
file = min(folder.glob("*.txt"), key=lambda p: p.stat().st_size)  # 가장 작은 파일
text = file.read_text(encoding="utf-8")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,    # 한 조각의 최대 글자 수
    chunk_overlap=200,  # 앞 조각과 겹치는 최대 글자 수
)
chunks = splitter.split_text(text)

print("전체 글자 수:", len(text))
print("조각 개수:", len(chunks))
for i in (10, 11):
    print(f"\n===== {i}번 조각 ({len(chunks[i])}자) =====")
    print(chunks[i])
