import pprint as pp

class Solution():

    def __init__(self):
        self.graph = {}
        self.startingPoint = []

        matrix = []

        with open('Input/input10.txt') as file:
            for i, row in enumerate(file):
                row = row.strip()
                l = [50]
                for j, number in enumerate(row):
                    l.append(int(number))
                l.append(50)
                matrix.append(l)
        
        n = len(matrix[0])
        t = [50] * n
        matrix.insert(0, t)
        matrix.append(t)

        for i in range(1, len(matrix) - 1):
            for j in range(1, len(matrix) - 1):
                value = matrix[i][j]
                if value == 0:
                    self.startingPoint.append((i,j))
                self.graph[(i,j)] = {'value' : value, 'edges' : []}

                if value == matrix[i + 1][j] - 1:
                    self.graph[(i,j)]['edges'].append((i + 1, j))
                if value == matrix[i][j + 1] - 1:
                    self.graph[(i,j)]['edges'].append((i, j + 1))
                if value == matrix[i - 1][j] - 1:
                    self.graph[(i,j)]['edges'].append((i - 1, j))
                if value == matrix[i][j - 1] - 1:
                    self.graph[(i,j)]['edges'].append((i, j - 1))
        
        return
    
    def countScores(self) -> int:
        totalScore = 0
        for startingPos in self.startingPoint:
            totalScore += self.bfs(startingPos)
        return totalScore
    
    def countTrails(self) -> int:
        totalScore = 0
        for startingPos in self.startingPoint:
            totalScore += self.dfs(startingPos)
        return totalScore

    def bfs(self, startingPos: tuple[int]) -> int:
        score = 0
        setOfVisited = set((startingPos))

        coda = [(startingPos)]

        while coda:
            pos = coda.pop()
            if self.graph[pos]['value'] == 9:
                score += 1
            else:
                for newPos in self.graph[pos]['edges']:
                    if newPos not in setOfVisited:
                        setOfVisited.add(newPos)
                        coda.insert(0, newPos)
        
        return score
    
    def dfs(self, startingPos: tuple[int]) -> int:
        score = 0

        pila = [(startingPos)]

        while pila:
            pos = pila.pop()
            if self.graph[pos]['value'] == 9:
                score += 1
            else:
                for newPos in self.graph[pos]['edges']:
                    pila.append(newPos)
        
        return score
                

sol = Solution()
pp.pprint(sol.countTrails())

