def get_direction(data: str):
    "Get the direction of dial"
    letter = "".join([i for i in data if i.isalpha()])
    return letter

def get_rotation(data: str):
    "get number of rotations of dial"
    digits = "".join([c for c in data if c.isdigit()])
    return int(digits)

with open("data.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

dial = [50]

for i in lines:
    if get_direction(i) == "R":
        POS = (dial[-1] + get_rotation(i)) % 100
        dial.append(POS)
    else:
        POS = (dial[-1] - get_rotation(i)) % 100
        dial.append(POS)

print(dial.count(0))