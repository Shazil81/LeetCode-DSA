class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mask = 0
        for num in bulbs:
            mask ^= (1 << num)
        
        res = []
        for i in range(1, 101):
            if mask & (1 << i):
                res.append(i)
        
        return res