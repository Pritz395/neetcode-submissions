class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r=max(piles)
        total=0

        while l<=r:
            k=(l+r)//2
            total=sum(math.ceil(i/k) for i in piles)
            if total <= h:
                res=k
                r=k-1
            else:
                l=k+1
        return res
