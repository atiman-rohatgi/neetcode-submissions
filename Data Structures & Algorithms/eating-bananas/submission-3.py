import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        - decide k/hr eating speed, to each each pile <= h
        - min k to be used
        - create an array of (1, max), which is the eating rates, do BS to find the most optimal
        - if while calculating hours, already higher than h, exit.
        - complexity
            - time = O(nlogm)
            - space = O(1)
        """

        #set things up
        l = 1
        r = max(piles)

        #BS
        while l <= r:
            mid = (l+r) // 2

            #calculate the hours
            hours = 0
            for p in piles:
                hours += math.ceil(p/mid)
                #early exit
                if hours > h:
                    break

            #if can eat less than h, move r
            if hours <= h:
                r = mid-1
            #else move l
            else:
                l = mid+1

        return l