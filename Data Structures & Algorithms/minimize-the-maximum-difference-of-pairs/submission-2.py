class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        """
        - we need to find (p) pairs, whose diff is low and return the max of those absolute diffs.
        - cant repeat indexes
        - one way is, we sort the nums so diff stays at a min and we can use BS on the difference array.
        - use mid to guess a diff, and check on the array if pairs with <= mid diff exisit.
        - if yes then try lowering the mid else increment it.
        - since we check each pair for the min diff, if we get a pair we just return the l, not their actual max diff.
        - complexity
            - time = O(nlogn + nlogm)
            - space = O(1)
        """

        #edge, if no pair needed
        if p == 0:
            return 0
        
        #set things up
        nums.sort()
        l = 0
        r = nums[-1] - nums[0]
        n = len(nums)

        #do BS to get the mid
        while l <= r:
            mid = (l+r) // 2
            pairs = 0

            #check pairs
            i = 0
            while i < n-1 and pairs < p:
                #if the diff fits, move i+2
                if (nums[i+1] - nums[i]) <= mid:
                    pairs += 1
                    i += 2
                #else i+1
                else:
                    i += 1

            #move the boundaries
            #if the pairs fit the rule, we check smaller diff, pairs would not be higher than p
            if pairs == p:
                r = mid-1
            #else if they dont, we try for a larger diff
            else:
                l = mid+1

        #return
        return l

        