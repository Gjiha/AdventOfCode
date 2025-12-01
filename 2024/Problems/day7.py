import pprint as pp

class Solution():

    def __init__(self):
        self.list = []
        
        with open("Input/input7.txt") as file:
            for row in file:
                l = []
                row = row.split()
                for number in row:
                    l.append(int(number.replace(':', '')))
                self.list.append(l)

        return

    def calibrationSum(self)-> int:
        totalSum = 0
        for list in self.list:
            if self.calibrationCheck(list[0], list[1:]):
                totalSum += list[0]
        
        return totalSum

    def calibrationCheck(self, tot: int,  list: list[int]) -> bool:
        
        add = list[0] + list[1]
        mul = list[0] * list[1]
        con = int(str(list[0]) +  str(list[1]))

        if len(list) == 2:
            return add == tot or mul == tot or con == tot
        
        return self.calibrationCheck(tot, [add] + list[2:]) or self.calibrationCheck(tot, [mul] + list[2:]) or self.calibrationCheck(tot, [con] + list[2:])
    


sol = Solution()
print(sol.calibrationSum())
