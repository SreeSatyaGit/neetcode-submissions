class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum = nums[0]
        sumnum = nums[0]
        for i in range(1,len(nums)):
            sumnum = max(nums[i],sumnum + nums[i])
            maxsum = max(maxsum,sumnum)
        return maxsum