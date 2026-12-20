class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maximum = 0
        for i in range(len(nums)):
            mx = mn = nums[i]
            for j in range(i,len(nums)):
                mx = max(mx,nums[j])
                mn = min(mn,nums[j])
                maximum += mx-mn
            
        return maximum
        