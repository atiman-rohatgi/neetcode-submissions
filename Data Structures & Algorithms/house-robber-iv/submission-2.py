class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        """
        - we have to choose == k houses, not adjacent which is guaranteed
            - because more than k makes the loot high, which we dont want
        - houses are in a row, so not circular constraints
        - at each house we can choose to either loot or not
        -use BS and the search space would be the nums min and max as capability is the max of all the houses robbed, and we are returing the min of capabilities.
            - we check if we can rob non adjaced k houses with vals <= mid and move the boundaries accordingly.
        - complexity
            - time = O(nlogm)
            - space = O(1)
        """

        #set things up
        l = min(nums)
        r = max(nums)
        n = len(nums)

        #BS
        while l <= r:
            mid = (l+r) // 2

            i = 0
            count = 0
            while i < n:
                if nums[i] <= mid:
                    count += 1
                    i += 2
                    #early exit
                    if count == k:
                        break
                else:
                    i += 1

            #move the boundaries
            if count >= k:
                #try smaller vals, since we require the min
                r = mid-1
            else:
                #make it bigger
                l = mid+1

        return l
