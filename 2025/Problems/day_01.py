def readInput() -> List[str]:
    with open("Input/input_01.txt") as file:
        data = []
        for line in file:
            data.append(line.strip())
    return data

def solution_1(data: str) -> int:
    count = 0
    pos = 50

    for instruction in data:
        direction = instruction[0]
        value = int(instruction[1:])%100

        if direction == "L":
            pos -= value
        else:
            pos += value

        pos %= 100

        if pos == 0:
            count += 1

    return count

def solution_2(data: str) -> int:
    count = 0
    pos = 50

    for instruction in data:
        direction = instruction[0]
        value = int(instruction[1:])

        if direction == "L":
            oldPos = pos
            pos -= value
            if pos <= 0 and oldPos != 0:
                count += 1
            count += abs(pos)//100

        else:
            pos += value
            count += abs(pos)//100

        pos %= 100

    return count

data = readInput()
x = solution_1(data)
y = solution_2(data)
print(y)
