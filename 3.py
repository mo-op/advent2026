from pathlib import Path

def read_file(path: str, cast=int) -> list:
    path = Path(path)
    with path.open("r", encoding="utf-8") as file:
        content = file.read().strip()
        items = list(content)
        return items

def return_distance(items: list) -> int:
    colour_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    
    current_position = 0  
    total_distance = 0
    
    for item in items:
        target_position = colour_index[item]
        step = (target_position - current_position) % 6 or 6
        total_distance += step
        current_position = target_position
        
    return total_distance

result = return_distance(read_file("input/3.txt"))
print(result)