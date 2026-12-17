import math

class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        """
        - spells times potions >= success
        - order of output matters
        - sort potions, divide sucess with element in spell, BS to find the closest val to that num, then make l to that, subtract that ind from total len since all the nums in the array after it would work, and append to output.
        - complexity
            - time = O(mlogm + nlogm)
            - space = O(1)
        """

        #set things up
        output = []
        potions.sort()

        #main loop
        for spell in spells:
            num = math.ceil(success / spell)
            idx = len(potions) #by defualt if none then append would be 0

            #doing BS
            l, r = 0, len(potions)-1
            while l <= r:
                mid = (l+r) // 2
                if potions[mid] >= num:
                    idx = mid
                    r = mid-1
                else:
                    l = mid+1

            #output
            output.append(len(potions)-idx)
        
        return output

        
