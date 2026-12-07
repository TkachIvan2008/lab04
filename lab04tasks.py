ITEMS = {
    'r': {'price': 25, 'cells': 3},
    'p': {'price': 15, 'cells': 2},
    'a': {'price': 15, 'cells': 2},
    'm': {'price': 20, 'cells': 2},
    'i': {'price': 5,  'cells': 1},
    'k': {'price': 15, 'cells': 1},
    'x': {'price': 20, 'cells': 3},
    't': {'price': 25, 'cells': 1},
    'f': {'price': 15, 'cells': 1},
    'd': {'price': 10, 'cells': 1},
    's': {'price': 20, 'cells': 2},
    'c': {'price': 20, 'cells': 2},
}
print(ITEMS.get(""))

def solve(rows, cols, start_points=100):
    free_cells = rows * cols
    chosen = []
    score = start_points

    for key in ITEMS:
        score -= ITEMS[key]['price']

    need = 'd'

    if need != '':
        chosen.append(need)
        free_cells -= ITEMS[need]['cells']
        score += ITEMS[need]['price'] * 2

    table = []
    for _ in range(free_cells + 1):
        table.append([0, []])

    for key in ITEMS:
        if key == need:
            continue
        price = ITEMS[key]['price'] * 2
        cells = ITEMS[key]['cells']

        for space in range(free_cells, cells - 1, -1):
            new_score = table[space - cells][0] + price
            if new_score > table[space][0]:
                table[space][0] = new_score
                table[space][1] = table[space - cells][1] + [key]

    score += table[free_cells][0]
    for key in table[free_cells][1]:
        chosen.append(key)

    backpack = []
    for key in chosen:
        for _ in range(ITEMS[key]['cells']):
            backpack.append(f"[{key}]")

    while len(backpack) < rows * cols:
        backpack.append("[ ]")

    for r in range(rows):
        line = ""
        for c in range(cols):
            line += backpack[r * cols + c]
            if c < cols - 1:
                line += ","
        print(line)

    print(f"Итоговые очки выживания: {score}\n")


solve(3, 3, start_points=15)
solve(1, 7, start_points=15)

