import pprint as pp

class Solution():

    def __init__(self):
        self.dict = {}
        self.matrix = []

        with open ('Input/input8.txt') as file:
            for i, row in enumerate(file):
                l = []
                for j, char in enumerate(row.strip()):
                    if char != '.':
                        if char not in self.dict:
                            self.dict[char] = set()
                        self.dict[char].add((i,j))
                    l.append(char)
                self.matrix.append(l)
        return 

    def countAntinode(self)-> int:
        antinodes = 0

        for frequences, positions in self.dict.items():
            for position in positions:
                i, j = position
                for otherPosition in positions:
                    otherI, otherJ = otherPosition
                    checkI, checkJ = otherI + 2*(i - otherI), otherJ + 2*(j - otherJ)

                    if 0 <= checkI < len(self.matrix) and 0 <= checkJ < len(self.matrix[0]) and checkJ != j and checkI != i and self.matrix[checkI][checkJ] != '#':
                        self.matrix[checkI][checkJ] = '#'
                        antinodes += 1
        
        return antinodes
    
    def countMoreAntinode(self)-> int:
        antinodes = 0

        for frequences, positions in self.dict.items():
            for position in positions:
                i, j = position
                for otherPosition in positions:

                    otherI, otherJ = otherPosition
                    #checkI, checkJ = otherI + 2*(i - otherI), otherJ + 2*(j - otherJ)
                    checkI, checkJ = i - otherI, j - otherJ
                    if  checkI == checkJ == 0:
                        continue
                    else:
                        #positivo
                        t = 1
                        while 0 <= i + (t*checkI) < len(self.matrix) and 0 <= j + (t*checkJ) < len(self.matrix[0]):
                            tI = i + (t*checkI)
                            tJ = j + (t*checkJ)
                            if self.matrix[tI][tJ] != '#':
                                antinodes += 1
                                self.matrix[tI][tJ] = '#'
                            t += 1
                        #negativo
                        t = -1
                        while 0 <= i + (t*checkI) < len(self.matrix) and 0 <= j + (t*checkJ) < len(self.matrix[0]):
                            tI = i + (t*checkI)
                            tJ = j + (t*checkJ)
                            if self.matrix[tI][tJ] != '#':
                                antinodes += 1
                                self.matrix[tI][tJ] = '#'
                            t -= 1

        return antinodes

            

sol = Solution()
pp.pprint(sol.dict)
#pp.pprint(sol.matrix)
print(sol.countMoreAntinode())