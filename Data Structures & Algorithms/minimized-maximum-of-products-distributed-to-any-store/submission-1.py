import math
class Solution:
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:
        """
        - so like there are n stores, we need to distribute the quantities among them.
        - one store can only hold a single type or be empty and return the smallest possible max of possible quantity any store is holding from the bunch, not 0.
        - we will use BS to search the space l = 1, and r is max(q) since single store can hold that.
            - using ceil, we check the mid we get if a single store is allowed to keep as much as mid how many stores we would need in total for each quantity, sum them and check wrt n and move the boundaries accordingly.
        - complexity
            - time = O(nlogm)
            - space = O(1)
        """
        #set things up
        l = 1
        r = max(quantities)

        #BS
        while l <= r:
            mid = (l+r) // 2

            #check stores
            stores = 0
            for q in quantities:
                stores += math.ceil(q/mid)

            #move the boundaries
            if stores <= n:
                r = mid-1
            else:
                l = mid+1
        
        #return
        return l
            