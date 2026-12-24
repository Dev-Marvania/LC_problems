class Solution:
    def possible(self,m,k,bloomDay,mid):
        bc = 0
        bouquets = 0
        for i in bloomDay:
            if i<=mid:
                bc+=1
                if bc == k:
                    bouquets+=1
                    bc=0
            else:
                bc = 0
        return bouquets>=m

    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m*k > len(bloomDay):
            return -1

        low, high = min(bloomDay), max(bloomDay)
        while low<=high:
            mid = low + (high-low)//2
            ans = self.possible(m,k,bloomDay,mid)
            if ans:
                high = mid-1
            else:
                low = mid+1
        return low