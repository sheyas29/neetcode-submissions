class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def condition(weights,days,k):
            t = 1        # Start on day 1
            total = 0
            for w in weights:
                if total + w > k:  # Adding w would exceed capacity k
                    t += 1         # Move to the next day
                    total = w      # Put w on the new day's ship
                else:
                    total += w
            return t <= days 
        l,r=max(weights),sum(weights)
        while l<r:
            mid = (l+r)//2
            if condition(weights,days,mid)==False:
                l=mid+1
            else:
                r=mid
        return r
            