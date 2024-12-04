class Solution():

    def readInput(self):
        with open("Input/input4.txt") as file:
            self.matrix = []
            for line in file:
                row = list(line.strip())
                row = ["#"] * 4 + row + ["#"] * 4
                self.matrix.append(row)

            n = len(self.matrix[0])  # Determina la lunghezza di una riga
            padding = ["#"] * n
            self.matrix = (
                [padding] * 4 + self.matrix + [padding] * 4
            )
        return self.matrix



    def countString(self)-> int:

        count = 0

        for r in range(len(self.matrix)):
            for c in range(len(self.matrix[0])):
                if self.matrix[r][c] ==  'X':
                    count += self.count(r,c)
        
        return count
    
    
    def count(self, r: int, c: int) -> int:
        count = 0

        #destra
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r][c+i]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        #sinista
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r][c-i]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        #giu
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r+i][c]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        #su
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r-i][c]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        #in basso a destra
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r+i][c+i]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        #in basso a sinistra
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r+i][c-i]
            i += 1
        if s == 'XMAS': 
            count += 1

        #in alto a destra
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r-i][c+i]
            i += 1
        if s == 'XMAS': 
            count += 1

        #in alto a sinistra
        s, i = 'X', 1
        while i <= 3:
            s += self.matrix[r-i][c-i]
            i += 1
        if s == 'XMAS': 
            count += 1
        
        return count
    
    def countString2(self) -> int:

        count = 0

        for r in range(len(self.matrix)):
            for c in range(len(self.matrix[0]) - 2):

                matrix1 = self.matrix[r][c]
                matrix2 = self.matrix[r][c+2]

                if matrix1 ==  'M' and matrix2 == 'S' :
                    count += self.countMas(r, c, 'M', 'S')
                
                elif matrix1 ==  'M' and matrix2 == 'M' :
                    count += self.countMas(r, c, 'M', 'M')
                
                elif matrix1 ==  'S' and matrix2 == 'S' :
                    count += self.countMas(r, c, 'S', 'S')
                
                elif matrix1 ==  'S' and matrix2 == 'M' :
                    count += self.countMas(r, c, 'S', 'M')
           
        return count

    def countMas(self, r:int, c:int, string1: str, string2: str) -> int:
        count = 0

        #in basso a destra
        s, i = string1, 1
        while i <= 2:
            s += self.matrix[r+i][c+i]
            i += 1
        if s == 'MAS' or s == 'SAM': 
            count += 1
        
        #in basso a sinistra
        s, i = string2, 1
        while i <= 2:
            s += self.matrix[r+i][c+2-i]
            i += 1
        if s == 'MAS' or s == 'SAM': 
            count += 1
        
        if count == 2:
            return 1
        else:
            return 0


    


        


sol = Solution()
sol.readInput()
print(sol.countString2())
