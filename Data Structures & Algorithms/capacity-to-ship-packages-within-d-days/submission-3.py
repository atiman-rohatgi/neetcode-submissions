class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        """
        - the stuff needs to be send within days, so list can be broken into days number of parts
        - return the min weight the belt has to support, so all can go
        - the min_cap needs to be max of the list and max_cap is sum of all- this is where we BS
        - we sum the wights till total is <= cap, if higher then day += 1. 
            - if day <= days, move r, else move l till they both merge
        - complexity
            - time = nlogm
            - space = O(1)
        """
        
        #get the range
        l = max(weights)
        r = sum(weights)

        #do BS on the range
        while l <= r:
            mid = (l+r) // 2

            #sum to get that number of day
            day = 1
            summ = 0
            for num in weights:
                summ += num
                if summ > mid:
                    day += 1
                    summ = num
                    #adding early exit
                    if day > days:
                        break

            #move the ends
            if day <= days:
                r = mid - 1
            else:
                l = mid + 1

        #return the meeting point
        return l


