class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r
        while l <= r:
            m = l + ((r-l) //2)
            ptotal = 0
            for p in piles:
                ptotal += math.ceil(float(p)/m)

            if ptotal >h:
                l = m + 1
            else:
                r = m -1
            
        return l

