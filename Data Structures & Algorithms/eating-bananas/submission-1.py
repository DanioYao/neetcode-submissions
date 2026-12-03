class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        working_hours = r
        while l <= r:
            m = (l + r) // 2
            total = 0 
            for banana in piles:
                total += math.ceil(banana/m)
            if total <= h:
                working_hours = min(working_hours, m)
                r = m - 1
            else: 
                l = m + 1
        return working_hours
