class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum1=sum(nums[:k])
        maxsum=sum1
        for i in range(k,len(nums)):
            sum1+=nums[i]-nums[i-k]
            maxsum=max(sum1,maxsum)
        return maxsum/k