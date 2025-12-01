def readInput()-> list:
    l1, l2 = [], []
    with open("Input/input1.txt") as file:
        for riga in file:
            firstInt, secondInt = riga.split()
            l1.append(int(firstInt))
            l2.append(int(secondInt))
    return l1, l2


def findDistanceFromList() -> int:
    l1, l2 = readInput()
    l1.sort()
    l2.sort()

    sumOfDistance = 0

    for i in range(len(l1)):
        sumOfDistance += abs(l1[i] - l2[i])
    
    return sumOfDistance


def countOccurrences() -> int:
    l1, l2 = readInput()

    occurences = {}

    for number in l2:
        if number not in occurences:
            occurences[number] = 1
        else:
            occurences[number] += 1
    
    sumOfSimilarities = 0

    for number in l1:
        if number in occurences:
            sumOfSimilarities += number * occurences[number]
    
    return sumOfSimilarities

print(findDistanceFromList())
print(countOccurrences())