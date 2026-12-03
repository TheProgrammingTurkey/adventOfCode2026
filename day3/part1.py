with open("input.txt", "r", encoding="utf-8") as input:
    map = [list(line.strip()) for line in input]
count = 0
for i in range(0, len(map)-1):
    for j in range(0, len(map[i])-1):
        if map[i][j] == ".":
            continue
        smallestDist = min(len(map)-i, len(map[i])-j)
        for k in range(1, smallestDist):
            if map[i][j+k] == "#" and map[i+k][j] == "#" and map[i+k][j+k] == "#":
                count+=1
print(count)
        