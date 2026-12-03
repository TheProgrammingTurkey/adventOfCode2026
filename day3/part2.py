with open("input.txt", "r", encoding="utf-8") as input:
    map = [list(line.strip()) for line in input]
count = 0
for i in range(0, len(map)-1):
    for j in range(0, len(map[i])-1):
        if map[i][j] == ".":
            continue
        smallestDist = min(len(map)-i, len(map[i])-j)
        for k in range(1, smallestDist):
            smallestDiag = min(j+1, len(map)-(i+k))
            for l in range(0, smallestDiag):
                if map[i+l][j+k] == "#" and map[i+k][j-l] == "#" and map[i+k+l][j+k-l] == "#":
                    count+=1
print(count)