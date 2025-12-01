import pprint as pp

class Solution(): 
    
    def __init__(self):
        with open("Input/input5.txt") as file:
            self.grapf = {}
            self.matrix = []

            half = False

            for line in file:
                if line[0] == '\n':
                    half = True

                elif not half:
                    v, u = line.split('|')
                    v = int(v)
                    u = int(u.removesuffix('\n'))
                    if v not in self.grapf:
                        self.grapf[v] = set()
                        self.grapf[v].add(u)
                    if u not in self.grapf:
                        self.grapf[u] = set()
                    self.grapf[v].add(u)
                
                elif half:
                    line = line.split(',')
                    for i in range(len(line)):
                        line[i] = int(line[i])
                    self.matrix.append(line)

        return 
    
    def checkPath(self) -> int:
        sumToReturn = 0
        wrongToReturn = 0
        
        for row in self.matrix:
            wrong = False
            i = 0
            while i < len(row) - 1:
                if row[i+1] in self.grapf[row[i]]:
                    i += 1
                else:
                    wrong = True
                    break

            if not wrong:
                sumToReturn += row[len(row)//2]
            else:
                wrongToReturn += self.topologicalOrdinament(row)[len(row)//2]
    

        return sumToReturn, wrongToReturn

    def topologicalOrdinament(self, row : list[int]) -> int:

        subGraph = {}
        for x in row:
            subGraph[x] = {'enter':0, 'exit':set()}

        for x in row:
            for y in self.grapf[x]:
                if y in row:
                    subGraph[x]['exit'].add(y)
                    subGraph[y]['enter'] += 1 
    
        sortedList = []

        i = 0
        while i < len(row):
            for x in subGraph.keys():
                if subGraph[x]['enter'] == 0:
                    sortedList.append(x)
                    for y in subGraph[x]['exit']:
                        subGraph[y]['enter'] -= 1
                    node = x
                    break
            subGraph.pop(node)
            
            i += 1

        return sortedList




sol = Solution()
print(sol.checkPath())


