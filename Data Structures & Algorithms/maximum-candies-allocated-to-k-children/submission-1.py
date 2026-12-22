class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        """
        - each child should have candies from a single bag
        - leftover are allowed, but mixing is not, and not using a pile is also allowed
        - if sum(candies) < k, return 0
        - using BS, left = 1(min anyone can get), right = max(max from a single pile), we get the distributions rate, then we check of covers all children and move the bounds accordingly.
        - complexity
            - time = O(nlogm)
            - space = O(1)
        """

        #edge
        if sum(candies) < k:
            return 0
        
        #set things up
        l = 1 #min we can give
        r = max(candies) #max we can give, which woudnt work unless all equal

        while l <= r:
            mid = (l+r) // 2
            
            served = 0
            for c in candies:
                served += (c // mid)
                #break early
                if served > k:
                    break

            if served < k: #too big
                r = mid-1
            else: #try to check if larger works
                l = mid+1

        return r
