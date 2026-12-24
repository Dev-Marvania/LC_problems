class Solution:
    def dayscal(self,weights,cap):
        day, load = 1,0
        for i in weights:
            if i+load > cap:
                day+=1
                load = i
            else:
                load+=i
        return day
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low, high = max(weights), sum(weights)
        while low<=high:
            mid = low + (high-low)//2
            ans = self.dayscal(weights, mid)
            if ans <= days:
                high = mid - 1
            else:
                low = mid + 1
        return low