class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        """
        - the array is alr sorted, only one element shows up once, 100k nums
        - trick is even and odd halves, odd is the one where single element lives
        - find mid, three options, within bounds
            - if start of the pair, move one pos, and calculate disparity
            - if end of the pair cauclate disparity
            - if != l and r, hence found, return that 
        - edge
            - if len == 1, return that
        - complexity
            - time = O(log n)
            - space = O(1)
        """
        
        #set things up
        l = 0
        r = len(nums)-1

        #find middle
        while l < r:
            mid = (l+r) // 2

            #if start of the pair
            if mid + 1 <= r and nums[mid] == nums[mid + 1]:
                mid += 1
            #if dont match, so return
            elif mid - 1 >= l and nums[mid] != nums[mid - 1]:
                return nums[mid]
            #if end of the pair
            #check left side, if even then single element is on right
            if (mid-l+1) % 2 == 0:
                l = mid+1
            #if odd, hence element is on the left
            else:
                r = mid-2

        #return
        return nums[l]
        