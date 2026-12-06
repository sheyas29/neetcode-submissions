from bisect import bisect_left
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def condition(piles,k,h):
            hr = 0
            for pile in piles:
                if k>pile:
                    hr+=1
                else:
                    if pile%k == 0:
                        hr+=pile//k
                    else:
                        hr+=(pile//k + 1)
            if hr<=h:
                return True
            return False
        l,r=1,max(piles)
        while l<r:
            mid = (l+r)//2
            if condition(piles,mid,h)==False:
                l=mid+1
            else:
                r=mid
        return r
            


        

        