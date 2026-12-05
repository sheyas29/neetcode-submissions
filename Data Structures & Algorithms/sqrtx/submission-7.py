class Solution:
    def mySqrt(self, x: int) -> int:
        if x==0:
            return 0
        l,r=1,(x//2)
        while l<r:
            mid = (l+r)//2+1
            if mid*mid<=x:
                l=mid
            else:
                r=mid-1
        return l
        
            