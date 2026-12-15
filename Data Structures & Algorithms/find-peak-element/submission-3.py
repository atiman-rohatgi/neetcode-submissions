class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        """
        - need to find peak element, which is greater than both neighbors, return the index.
        - boundary elements are considered greater than out of bounds elements.
        - if multiple peaks, return any
        - can be about 1000 elements, and no nums are equal
        - we do BS, and for each middle, we check the neighbors, either peak then return mid
            - if not then use greedy to keep searching side with a larger neighbor.
        - complexity
            - time = O(logn)
            - space = O(1)
        """

        #set things up
        l = 0
        r = len(nums)-1

        #main BS
        while l < r:
            mid = (l+r) // 2

            #if mid is peak
            if (mid-1) >= l and (mid+1) <= r and nums[mid-1] < nums[mid] > nums[mid+1]:
                return mid

            #if mid is not, go to larger side
            elif (mid+1) <= r and nums[mid+1] > nums[mid]:
                l = mid+1
            else:
                r = mid-1
        
        return l
