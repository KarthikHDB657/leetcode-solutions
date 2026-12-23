class Solution(object):
    def duplicateZeros(self, arr):
        """
        :type arr: List[int]
        :rtype: None Do not return anything, modify arr in-place instead.
        """
        res = []
        for x in arr:
         res.append(x)
         if x == 0:
            res.append(0)
        for i in range(len(arr)):
          arr[i] = res[i]
            
        
        