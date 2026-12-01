with open("input.txt", "r", encoding="utf-8") as input:
    content = input.read()
data = []
for line in content.splitlines():
    data.append(line)
def alreadyFound(array, value):
    for i in range(len(array)):
        if array[i][0] == value:
            return i
    return -1
occurrences = []
for value in data:
    location = alreadyFound(occurrences, value)
    if location >= 0:
        occurrences[location][1]+=1
    else:
        occurrences.append([value, 1])
occurrences.sort(key=lambda x: x[1], reverse=False)
print(int(occurrences[0][0])*int(occurrences[1][0])*int(occurrences[2][0]))