def readInput() -> List[int]:
    with open("Input/01_input.txt") as file:
        data = []
        for riga in file:
            data.append(int(riga.rstrip()))

    return data

def solution_1(data: List[int]) -> int:
    dictOfFrequences = {}

    for number in data:
        if number in dictOfFrequences:
            dictOfFrequences[number] += 1
        else:
            dictOfFrequences[number] = 1

    listOfFrequnces = list(dictOfFrequences.items())
    listOfFrequnces.sort(key = lambda x:x[1], reverse = True)

    return listOfFrequnces[0][0] * listOfFrequnces[1][0] * listOfFrequnces[2][0]

def solution_2(data: List[int]) -> int:
    dictOfFrequences = {}

    for number in data:
        if number in dictOfFrequences:
            dictOfFrequences[number] += 1
        else:
            dictOfFrequences[number] = 1

    listOfFrequnces = list(dictOfFrequences.items())
    listOfFrequnces.sort(key = lambda x:x[1])

    return listOfFrequnces[0][0] * listOfFrequnces[1][0] * listOfFrequnces[2][0]


data = readInput()
print(f"Sol 1: {solution_1(data)}")
print(f"Sol 2: {solution_2(data)}")
