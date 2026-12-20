class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        visited = {}
        for i, num in enumerate(nums):
            rem = target - num 
            if rem in visited: 
                return [visited[rem], i]
            visited[num] = i

