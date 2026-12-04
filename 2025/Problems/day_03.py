def readInput()-> list[str]:
    with open("Input/input_03.txt") as file:
        data = []
        for line in file:
            data.append(line.rstrip())
    return data


def solution_1(data: list[str]) -> int:
    value = 0

    for battery in data:
        first = 0
        second = 0

        for i, digit in enumerate(battery):
            digit = int(digit)
            if digit > first and i < (len(battery) - 1):
                first = digit
                second = 0
            elif digit > second:
                second = digit
        
        value += int(str(first) + str(second))
    
    return value

def solution_2(data: list[str]) -> int:
    value = 0

    for battery in data:
        twelves = [0]*12

        for i, digit in enumerate(battery):
            digit = int(digit)
            
            if i < len(battery) - 12:
                j = 0
            else:
                j = i -(len(battery) - 12)

            while j < 12:
                if digit > twelves[j]:
                    twelves[j] = digit
                    k = 1
                    while k + j < 12:
                        twelves[k+j] = 0
                        k += 1

                    break 
                j += 1

        newValue = ""
        for digit in twelves:
            newValue += str(digit)
        value += int(newValue)
    
    return value

print(solution_1(readInput()))
print(solution_2(readInput()))

        

