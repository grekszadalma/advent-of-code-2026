

def read_input(file_path):
    with open(file_path, 'r') as f:
        return [int(line.strip()) for line in f.readlines()]

def part_one():
    ids = read_input('day1/input.txt')
    map = {}

    for id in ids:
        if id in map:
            map[id] += 1
        else:
            map[id] = 1


    map = {k: v for k, v in sorted(map.items(), key=lambda item: item[1], reverse=True)}
    first_three = list(map.keys())[:3]
    print(f"First three IDs: {first_three}")

    answer = 1
    for id in first_three:
        answer *= id

    print(f"The product of the three most frequent IDs is: {answer}")

def part_two():
    ids = read_input('day1/input.txt')
    map = {}

    for id in ids:
        if id in map:
            map[id] += 1
        else:
            map[id] = 1


    map = {k: v for k, v in sorted(map.items(), key=lambda item: item[1])}
    first_three = list(map.keys())[:3]
    print(f"First three IDs: {first_three}")

    answer = 1
    for id in first_three:
        answer *= id

    print(f"The product of the three least frequent IDs is: {answer}")

part_one()
part_two()