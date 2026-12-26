class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = set()
        for num in bulbs:
            if num in seen:
                seen.remove(num)
            else:
                seen.add(num)
        
        return sorted(list(seen))