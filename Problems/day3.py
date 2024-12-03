import pprint as pp

class Solution():

    def readInput(self)-> list[str]:
        string = ''
        with open("Input/input3.txt") as file:
            for riga in file:
                string += str(riga[0:len(riga)-1])
        return string 

    def checkMul(self)-> int:
        digit = {'1','2','3','4','5','6','7','8','9','0'}
        total_sum = 0
        i = 0
        string = self.readInput()
        while i < len(string) - 4:
            skip = False
            if string[i] == 'm' and string[i : i+4] == 'mul(':
                j = 0
                i += 4
                while j < 3:
                    if string[i+j] in digit:
                        j += 1
                    elif string[i+j] == ',':
                        break
                    else:
                        skip = True
                        break
                if not skip and string[i+j] == ',':
                    firstInt = int(string[i : i+j])
                    i += j+1
                    j = 0

                    while j < 3:
                        if string[i+j] in digit:
                            j += 1
                        elif string[i+j] == ')':
                            break
                        else:
                            skip = True
                            break
                    if not skip and string[i+j] == ')':
                        secondInt = int(string[i : i+j])
                        total_sum += (firstInt * secondInt)
                        
            i += 1
        return total_sum
    
    def checkMul2(self)-> int:
        digit = {'1','2','3','4','5','6','7','8','9','0'}
        total_sum = 0
        i = 0
        string = self.readInput()
        do = True
        while i < len(string) - 4:
            if string[i] == 'd' and string[i : i+4] == 'do()':
                do = True
            elif string[i] == 'd' and string[i : i+7] == "don't()":
                do = False

            skip = False

            if do and string[i] == 'm' and string[i : i+4] == 'mul(':
                j = 0
                i += 4
                while j < 3:
                    if string[i+j] in digit:
                        j += 1
                    elif string[i+j] == ',':
                        break
                    else:
                        skip = True
                        break
                if not skip and string[i+j] == ',':
                    firstInt = int(string[i : i+j])
                    i += j+1
                    j = 0

                    while j < 3:
                        if string[i+j] in digit:
                            j += 1
                        elif string[i+j] == ')':
                            break
                        else:
                            skip = True
                            break
                    if not skip and string[i+j] == ')':
                        secondInt = int(string[i : i+j])
                        total_sum += (firstInt * secondInt)
                        
            i += 1
        return total_sum

        
    
sol = Solution()

print(sol.checkMul2())


