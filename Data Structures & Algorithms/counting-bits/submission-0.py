class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for n in range (0,n+1):
            res.append(bin(n).count('1'))
        return res