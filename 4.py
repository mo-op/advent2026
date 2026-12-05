from collections import Counter

from pathlib import Path

def read_file(path: str, cast=int) -> list:
    path = Path(path)
    with path.open("r", encoding="utf-8") as file:
        content = file.read().strip()
        items = list(content)
        return items

def step_distance(current_position: int, target_position: int) -> int:
    return (target_position - current_position) % 6 or 6

def return_distance(target_position: int, current_position: int) -> int:
    return (target_position - current_position) % 6 or 6

def max_rearranged_distance(items: list) -> int:
    colour_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    counts = Counter(items)
    total_steps = sum(counts.values())

    current_position = 0 
    total_distance = 0
    rearranged = []

    for _ in range(total_steps):
        best_item = None
        best_position = -1
        best_distance = -1

        for item, count in counts.items():
            if count > 0:
                position = colour_index[item]
                distance = step_distance(current_position, position)
                if distance > best_distance:
                    best_distance = distance
                    best_item = item
                    best_position = position

        counts[best_item] -= 1
        total_distance += best_distance
        current_position = best_position
        rearranged.append(best_item)

    return total_distance

result = max_rearranged_distance(read_file("input/3.txt"))
print(result)

