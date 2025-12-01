import pprint as pp
class Solution():

    def __init__(self):
        
        with open('Input/input11.txt') as file:
            self.list = file.read().split()
        
        self.sketch = {}
        for i in range(10):
            list, iteration = self.findSketch(str(i))
            dict = {}
            for stone in list:
                if stone not in dict:
                    dict[stone] = 1
                else:
                    dict[stone] += 1

            self.sketch[i] = {'dict': dict, 'iteration': iteration}

        return
    
    def countStonesNaive(self)-> int:

        for _ in range(75):
            list = []
            for stone in self.list:
                i = len(stone)
                if stone == '0':
                    list.append('1')
                elif i % 2 == 0:
                    list.append(str(int(stone[: i//2])))
                    list.append(str(int(stone[i//2: ])))
                else:
                    list.append(str(int(stone) * 2024))
            self.list = list
        
        return len(self.list)
    
    def countStones(self)-> int:
        
        count = 0
        for stone in self.list:
            count += self.ricorsiveStone(stone, 5)
        
        return count
    
    def ricorsiveStone(self, stone: str, remainingBlinks: int) -> int:
        count = 0

        if remainingBlinks == 0:
            return 1
        
        elif stone in self.sketch:
            dictOfNewStones = self.sketch[stone]['dict']
            iteration = self.sketch[stone]['iteration']

            if remainingBlinks - iteration >= 0:
                for newStone, occurences in dictOfNewStones.items():
                    count += occurences * self.ricorsiveStone(newStone, remainingBlinks - iteration)

            else:
                for newStone, occurences in dictOfNewStones.items():
                    i = len(stone)
                    if stone == '0':
                        count += occurences * self.ricorsiveStone('1', remainingBlinks - 1)
                    elif i % 2 == 0:
                        count += occurences * self.ricorsiveStone(str(int(stone[: i//2])), remainingBlinks - 1)
                        count += occurences * self.ricorsiveStone(str(int(stone[i//2: ])), remainingBlinks - 1)
                    else:
                        count += occurences * self.ricorsiveStone((str(int(stone) * 2024)), remainingBlinks - 1)

        else:
            i = len(stone)
            if stone == '0':
                count += self.ricorsiveStone('1', remainingBlinks - 1)
            elif i % 2 == 0:
                count += self.ricorsiveStone(str(int(stone[: i//2])), remainingBlinks - 1)
                count += self.ricorsiveStone(str(int(stone[i//2: ])), remainingBlinks - 1)
            else:
                count += self.ricorsiveStone((str(int(stone) * 2024)), remainingBlinks - 1)
        
        return count
            


    def findSketch(self, number: int)-> list[int]:
        oldList = [number]
        j = 0

        while(True):
            list = []
            count = 0
            for stone in oldList:
                i = len(stone)
                if stone == '0':
                    list.append('1')
                elif i % 2 == 0:
                    list.append(str(int(stone[: i//2])))
                    list.append(str(int(stone[i//2: ])))
                else:
                    list.append(str(int(stone) * 2024))
            for element in list:
                if len(element) == 1:
                    count += 1
            j += 1

            oldList = list
            if count == len(list) and count != 1 or (oldList[-1] == '16192' and not len(list) == 1):
                break
        
        return oldList , j
    
    
sol = Solution()
pp.pprint(sol.countStones())