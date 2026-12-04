def readInput()->tuple[list[tuple[int]],list[int]]:
    with open("Input/input_05.txt") as file:
        ranges = []
        freshes = []
        for line in file:
            line = line.rstrip()
            if '-' in line:
                first , last = line.split('-')
                ranges.append((int(first), int(last)))
            else:
                if line:
                    freshes.append(int(line))
        return (ranges, freshes)

def solution_1(data):
    ranges, freshes = data

    value = 0

    for item in freshes:
        for first, last in ranges:
            if first <= item <= last:
                value += 1
                break
    
    return value

def solution_2(data):
    ranges, freshes = data

    value = 0

    ranges.sort()
    newRanges = []

    for first, last in ranges:
        if not newRanges:
            newRanges.append((first, last))
        if first > newRanges[-1][1]:
            newRanges.append((first, last))
        elif last > newRanges[-1][1]:
            newRanges[-1] = (newRanges[-1][0], last)
    
    for first, last in newRanges:
        value += last - first + 1
    
    
    return value

print(solution_1(readInput()))
print(solution_2(readInput()))