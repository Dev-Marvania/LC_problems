class Solution:
    def hourstaken(self,k,piles):
        ans = 0
        for i in piles:
            ans += math.ceil(i/k)
        return ans
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low,high = 1, max(piles)
        while low<=high:
            mid = low + (high-low)//2
            totalh = self.hourstaken(mid,piles)
            if totalh <= h:
                high = mid-1
            else:
                low = mid+1
        return low