class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        """
        - we have to choose == k houses, not adjacent which is guaranteed, need to return the max of min loot.
            - because mroe than k makes the loot high, which we dont want.
        - houses are in a row, so not circular constraints
        - at each house we can choose to either loot or not, and use remain to make sure k houses are robbed.
        - BS would be used to search within the nums.
        - complexity
            - time = O(n)
            - space = O(n)
        """
        
        #dp
        memo = {}

        def dp(i, remain):
            #exit case
            if remain == 0:
                return 0
            if i >= len(nums): #to prevent not looting at all
                return float("inf")
            
            #check in memo
            if (i, remain) in memo:
                return memo[(i, remain)]

            #recurse
            loot = max(nums[i], dp(i+2, remain-1))
            not_loot = dp(i+1, remain)
            res = min(loot, not_loot)
            
            #store in memo and return
            memo[(i, remain)] = res
            return memo[(i, remain)]

        #call the start
        return dp(0, k)

