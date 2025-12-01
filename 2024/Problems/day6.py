import pprint as pp

NORTH = (-1, 0)
SOUTH = (1, 0)
EAST = (0, 1)
WEST = (0, -1)

DIRECTIONS = [NORTH, EAST, SOUTH, WEST]

STOP = '#'
PASS = 'X'
START = '^'
FREE = '.'


class Solution():


    def __init__(self):
        self.matrix = []
        self.start = ()
        
        with open("Input/input6.txt") as file:
            for i, line in enumerate(file):
                row = []
                for j, char in enumerate(line.strip()):
                    row.append(char)
                    if char == START:
                        self.start = (i, j)  

                self.matrix.append(row)
    
    def countStep(self) -> int:
        steps = 1  
        n, m = len(self.matrix), len(self.matrix[0])

        i, j = self.start
        directionIndex = 0
        self.matrix[i][j] = PASS  

        while 0 <= i < n and 0 <= j < m:
            di, dj = DIRECTIONS[directionIndex]
            ni, nj = i + di, j + dj
            
            if 0 <= ni < n and 0 <= nj < m and self.matrix[ni][nj] != STOP:
                
                i, j = ni, nj
                if self.matrix[i][j] != PASS:  
                    self.matrix[i][j] = PASS
                    steps += 1
            else:
                directionIndex = (directionIndex + 1) % 4

            if not (0 <= ni < n and 0 <= nj < m):
                break

        return steps

    
    def countObstacles(self) -> int:
        obstacles = set()
        n, m = len(self.matrix), len(self.matrix[0])

        i, j = self.start
        directionIndex = 0
        self.matrix[i][j] = PASS

        while 0 <= i < n and 0 <= j < m:
            di, dj = DIRECTIONS[directionIndex]
            ni, nj = i + di, j + dj
            
            if 0 <= ni < n and 0 <= nj < m and self.matrix[ni][nj] != STOP:
                
                i, j = ni, nj
                self.matrix[i][j] = STOP
                if self.checkCicle():
                    obstacles.add((i,j))
                self.matrix[i][j] = FREE

            else:
                directionIndex = (directionIndex + 1) % 4

            if not (0 <= ni < n and 0 <= nj < m):
                break
        
        return len(obstacles)
    

    def checkCicle(self) -> bool:
        n, m = len(self.matrix), len(self.matrix[0])

        i, j = self.start
        directionIndex = 0
        visitedStep = set()

        while 0 <= i < n and 0 <= j < m:
            
            if (i, j, directionIndex) in visitedStep:
                return True
            visitedStep.add((i, j, directionIndex))

            di ,dj = DIRECTIONS[directionIndex]
            ni, nj = i + di, j + dj 


            if 0 <= ni < n and 0 <= nj < m and self.matrix[ni][nj] != STOP:
                i, j = ni, nj

            else:
                directionIndex = (1 + directionIndex) % 4
            
            if not (0 <= ni < n and 0 <= nj < m):
                return False
        
        return False


                
sol = Solution()
#pp.pprint(sol.matrix)
print(sol.start)
print(sol.countObstacles())