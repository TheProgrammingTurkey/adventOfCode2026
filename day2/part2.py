with open("input.txt", "r", encoding="utf-8") as input:
    program = input.read()
distance = 0
i = 0
sequence = ["r", "o", "y", "g", "b", "v"]
startingVal = program[0]
program = list(program)
SORT_ORDER = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
program.sort(key=lambda val: SORT_ORDER[val[-1]])
for instruction in program:
    destination = sequence.index(instruction)
    if destination == i:
        move = 6
    elif destination > i:
        move = destination-i
    else:
        move = 6-(i-destination)
    i+=move
    if i >= 6:
        i-=6
    distance+=move
print(distance)