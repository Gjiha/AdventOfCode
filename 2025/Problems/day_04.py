import pprint as pp

def readInput()->list[list[str]]:
    with open("Input/input_04.txt") as file:
        data = []
        for line in file:
            data.append(list('#' + line.rstrip() + '#'))
        n = len(data[0])
        data.insert(0, ['#']*n)
        data.append(['#']*n)
    
    return data


def solution_1(data: list[list[str]]) -> int:

    value = 0

    rows = len(data)
    cols = len(data[0])

    paper = '@'

    for r in range(rows):
        for c in range(cols):
            if data[r][c] == paper:
                neigh = 0
                if data[r - 1][c - 1] == paper:
                    neigh += 1

                if data[r - 1][c] == paper:
                    neigh += 1

                if data[r - 1][c + 1] == paper:
                    neigh += 1
                
                if data[r][c - 1] == paper:
                    neigh += 1
                
                if data[r][c + 1] == paper:
                    neigh += 1
            
                if data[r + 1][c - 1] == paper:
                    neigh += 1

                if data[r + 1][c] == paper:
                    neigh += 1

                if data[r + 1][c + 1] == paper:
                    neigh += 1

                if neigh < 4:
                    value += 1
    return value

def solution_2(data: list[list[str]]) -> int:
    value = 0

    rows = len(data)
    cols = len(data[0])

    paper = '@'

    removed = True

    while(removed):
        oldValue = value

        for r in range(rows):
            for c in range(cols):
                if data[r][c] == paper:
                    neigh = 0
                    if data[r - 1][c - 1] == paper:
                        neigh += 1
    
                    if data[r - 1][c] == paper:
                        neigh += 1
    
                    if data[r - 1][c + 1] == paper:
                        neigh += 1
                    
                    if data[r][c - 1] == paper:
                        neigh += 1
                    
                    if data[r][c + 1] == paper:
                        neigh += 1
                
                    if data[r + 1][c - 1] == paper:
                        neigh += 1
    
                    if data[r + 1][c] == paper:
                        neigh += 1
    
                    if data[r + 1][c + 1] == paper:
                        neigh += 1
    
                    if neigh < 4:
                        value += 1
                        data[r][c] = 'x'

        if value == oldValue:
            removed = False
    return value


print(solution_1(readInput()))
print(solution_2(readInput()))