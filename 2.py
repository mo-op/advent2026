from collections import Counter
from pathlib import Path

def read_file(path: str, cast=int) -> list:
    path = Path(path)
    with path.open("r", encoding="utf-8") as file:
        items = [cast(line.strip()) for line in file if line.strip()]
        return items

def sort_file_by_frequency(items: list) -> list:
  counts = Counter(items)
  return [item for item, _ in sorted(counts.items(), key=lambda pair: pair[1])]

botton3 = sort_file_by_frequency(read_file("input/1.txt"))
result = botton3[0] * botton3[1] * botton3[2]
print(result)