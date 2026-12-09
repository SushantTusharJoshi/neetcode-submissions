class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r = max(weights), sum(weights)
        res = r

        while l <= r:
            currMax = l + (r-l) // 2
            ships, cur = 1,0

            for w in weights:    
                if cur + w > currMax:
                    cur = w
                    ships += 1
                else:
                    cur += w
        

            if ships <= days:
                res = min(res, currMax)
                r = currMax - 1
            else:
                l = currMax + 1
        
        return res



        