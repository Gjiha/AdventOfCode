import pprint as pp

def readInput() -> List[List[str]]:
    with open("Input/03_input.txt") as file:
        data = []
        for riga in file:
            riga = riga.rstrip()
            line = list(riga)
            data.append(line)
    return data

def solution_1(data: List[List[int]]) -> int:
    tree = "#"
    point = "."

    rows = len(data)
    cols = len(data[0])

    count = 0

    for r in range(rows):

        leftCorner = []

        for c in range(cols):
            if data[r][c] == tree:
                for leftRows, leftCols in leftCorner:
                    distance = c - leftCols

                    if leftRows + distance >= rows:
                        continue
                    elif data[leftRows + distance][leftCols] == tree and data[r + distance][c] == tree:
                        count += 1

                leftCorner.append((r,c))


    return count

def solution_2(data: List[List[int]]):
    tree = "#"
    point = "."

    rows = len(data)
    cols = len(data[0])

    count = 0

    for r in range(rows):
        for c in range(cols):
            for w in range(min((cols - c), (rows - r))):
                for t in range(w):
                    if  0 < c + w - t < cols and 0< r + w -t < rows:
                        if data[r][c + t] == tree and data[r + t][c + w] == tree and data[r + w - t][c] == tree and data[r + w][c + w - t] == tree:
                            count += 1
    return count


print(solution_1(readInput()))
print(solution_2(readInput()))

