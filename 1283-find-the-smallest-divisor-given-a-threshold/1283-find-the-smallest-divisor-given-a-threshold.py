class Solution:
    def divisor(self,nums,th,mid):
        s1 = 0
        for i in nums:
            s1 += math.ceil(i/mid)
        return s1<=th

    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low,high = 1,max(nums)
        while low<=high:
            mid = low+(high-low)//2
            ans = self.divisor(nums,threshold,mid)
            if ans:
                high = mid-1
            else:
                low = mid+1
        return low