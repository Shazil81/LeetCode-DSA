class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n-1
        # 3 se divide krne pe remainder 0, 1, 2 aayenge to jab 1 aaye to usko 1 mat chhoro usko 4 bna lo taaki multiplication max ho jaye
        res = 1
        while n > 4:
            res *= 3
            n -= 3
        
        return res * n