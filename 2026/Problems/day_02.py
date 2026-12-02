def readInput() -> List[int]:
    with open("Input/02_input.txt") as file:
        for riga in file:
            data = riga.rstrip()

    return data

def solution_1(data: str) -> int:

    translator = {
        "r" : 1,
        "o" : 2,
        "y" : 3,
        "g" : 4,
        "b" : 5,
        "v" : 6
    }

    pos = 1
    color = 1

    for instruction in data:
        if translator[instruction] > color:
            pos += translator[instruction] - color
        else:
            pos += (6 - color) + translator[instruction]

        color = translator[instruction]

    return pos - 1

def solution_2(data:str):
    dictOfFrequences = {
        "r" : 0,
        "o" : 0,
        "y" : 0,
        "g" : 0,
        "b" : 0,
        "v" : 0
        }

    for instruction in data:
        dictOfFrequences[instruction] += 1

    keys = ["r", "v", "b", "g", "y", "o"]

    newInstruction = ""
    for key in keys:
        newInstruction += key * dictOfFrequences[key]

    return solution_1(newInstruction)

print(solution_2(readInput()))
