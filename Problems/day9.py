import heapq as hq
import pprint as pp

class Solution():

    def __init__(self):
        self.list = []
        with open('/home/francesco/AdventOfCode2024/Input/input9.txt') as file:
            for number in file.read().strip():
                self.list.append(int(number))
        return

    def countChecksum(self)-> int:
        checkSumTot = 0
        n = len(self.list)
        
        j = n - 1
        i = 0
        totalIndex = 0
        while i < n:

            if self.list[i] == 0 or (j < i and i % 2 != 0):
                i += 1
            elif i % 2 == 0:
                while self.list[i] > 0:
                    checkSumTot += (totalIndex * (i // 2))
                    self.list[i] -= 1
                    totalIndex += 1
                i += 1
            else:
                while self.list[i] > 0 and self.list[j] > 0:
                    checkSumTot += (totalIndex * (j // 2))  
                    self.list[i] -= 1
                    self.list[j] -= 1
                    totalIndex += 1
                if self.list[j] == 0:
                    j -= 2
                elif self.list[i] == 0:
                    i += 1

        return checkSumTot
    
    def countChecksum2(self):

        checkSumTot = 0

        dictOfFile = {}

        listOfHole = []
        for _ in range(10):
            listOfHole.append([float('inf')])
        
        totalIndex = 0

        for i, lenght in enumerate(self.list):
            if lenght == 0:
                continue
            elif i % 2 == 0:
                dictOfFile[i//2] = {'lenght': lenght, 'position': totalIndex}
                totalIndex += lenght
            else:
                if listOfHole[lenght][0] == float('inf'):
                    listOfHole[lenght].pop()
                hq.heappush(listOfHole[lenght], totalIndex)
                totalIndex += lenght
        
        fileId = len(dictOfFile) - 1

        while fileId > 0:
            lenght = dictOfFile[fileId]['lenght']
            position = dictOfFile[fileId]['position']
            listOfMinHole = []

            for j in range(lenght, 10):
                listOfMinHole.append((listOfHole[j][0], j))

            newIndex, lenghtOfHole = min(listOfMinHole)
            if newIndex != float('inf') and newIndex < position: 
                hq.heappop(listOfHole[lenghtOfHole])
                if len(listOfHole[lenghtOfHole]) == 0:
                    listOfHole[lenghtOfHole].append(float('inf'))
                if lenghtOfHole > lenght:
                    hq.heappush(listOfHole[lenghtOfHole - lenght], newIndex + lenght)

                dictOfFile[fileId]['position'] = newIndex

            fileId -= 1

        fileId = len(dictOfFile) - 1

        while fileId > 0:  
            lenght = dictOfFile[fileId]['lenght']
            position = dictOfFile[fileId]['position']

            i = 0
            while i < lenght:
                checkSumTot += fileId * (position + i)
                i += 1
            fileId -= 1
        
        return checkSumTot

        


sol = Solution()
print(sol.countChecksum2())


# l = [0,0,9,9,2,1,1,1,7,7,7,0,4,4,0,3,3,3,0,0,0,0,5,5,5,5,0,6,6,6,6,0,0,0,0,0,8,8,8,8]
# t = []
# for i, num in enumerate(l):
#    if i == 0:
#        t.append(0)
#    else:
#        t.append((i*num))
# print(t)