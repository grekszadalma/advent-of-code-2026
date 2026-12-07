colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def read_input(file_path):
    with open(file_path) as f:
        content = f.read()
        chars = [character for character in content]

        return chars
            
def part_one():
    chars = read_input('day2/input.txt')
    


part_one()