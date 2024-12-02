
class Solution():

    def readInput(self)-> list[list]:
        matrix = []
        with open("Input/input2.txt") as file:
            for riga in file:
                l = riga.split()
                t = []
                for number in l:
                    t.append(int(number))
                matrix.append(t)
        return matrix

    def safeLevels(self, matrix: list[list]) -> list:

        numberOfSafeLevels = 0

        for rows in matrix:
            exceed = False
            decrescent = 0
            crescent = 0
            equal = 0

            for i in range(1, len(rows)):
                if rows[i-1] > rows[i] and abs(rows[i-1] - rows[i]) <= 3:
                    decrescent += 1
                elif rows[i-1] < rows[i] and abs(rows[i-1] - rows[i]) <= 3:
                    crescent += 1
                elif rows[i-1] == rows[i]:
                    equal += 1
                elif abs(rows[i-1] - rows[i]) > 3:
                    exceed = True
                    break
                
            l = [crescent, decrescent, equal]
            print(f'rows: {rows}, l: {l}')


            if max(l) == len(rows) - 1 and not exceed:
                numberOfSafeLevels += 1

        return numberOfSafeLevels


    def safeLevels2(self, matrix: list[list]) -> list:

        numberOfSafeLevels = 0

        for rows in matrix:

            exceed = False
            decrescent = 0
            crescent = 0
            equal = 0

            for i in range(1, len(rows)):
                if rows[i-1] > rows[i] and abs(rows[i-1] - rows[i]) <= 3:
                    decrescent += 1
                elif rows[i-1] < rows[i] and abs(rows[i-1] - rows[i]) <= 3:
                    crescent += 1
                elif rows[i-1] == rows[i]:
                    equal += 1
                elif abs(rows[i-1] - rows[i]) > 3:
                    exceed = True
                    break
                
            l = [crescent, decrescent, equal]
            print(f'rows: {rows}, l: {l}')


            if max(l) == len(rows) - 1 and not exceed:
                numberOfSafeLevels += 1
            else:
                for j in range(len(rows)):
                    exceed = False
                    decrescent = 0
                    crescent = 0
                    equal = 0

                    rows1 = rows[0:j] + rows[j+1:]
                    for i in range(1, len(rows1)):
                        if rows1[i-1] > rows1[i] and abs(rows1[i-1] - rows1[i]) <= 3:
                            decrescent += 1
                        elif rows1[i-1] < rows1[i] and abs(rows1[i-1] - rows1[i]) <= 3:
                            crescent += 1
                        elif rows1[i-1] == rows1[i]:
                            equal += 1
                        elif abs(rows1[i-1] - rows1[i]) > 3:
                            exceed = True
                            break
                    l = [crescent, decrescent, equal]

                    if max(l) == len(rows1) - 1 and not exceed:
                        numberOfSafeLevels += 1
                        break


                    
        return numberOfSafeLevels

sol = Solution()
print(sol.safeLevels2(sol.readInput()))
            

            


