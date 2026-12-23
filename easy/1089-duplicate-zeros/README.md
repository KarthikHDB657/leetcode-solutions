# Duplicate Zeros

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a fixed-length integer array `arr`, duplicate each occurrence of zero, shifting the remaining elements to the right.

**Note** that elements beyond the length of the original array are not written. Do the above modifications to the input array in place and do not return anything.

 

Original
Python
**Example 1:**

```
Input: arr = [1,0,2,3,0,4,5,0]
Output: [1,0,0,2,3,0,0,4]
Explanation: After calling your function, the input array is modified to: [1,0,0,2,3,0,0,4]

```

**Example 2:**

```
Input: arr = [1,2,3]
Output: [1,2,3]
Explanation: After calling your function, the input array is modified to: [1,2,3]

```

 

**Constraints:**

- 1 <= arr.length <= 104
- 0 <= arr[i] <= 9

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 81.18%)  
**Memory:** 12.6 MB (beats 25.81%)  
**Submitted:** 2026-12-23T18:32:46.102Z  

```py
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
            
        
        
```

---

[View on LeetCode](https://leetcode.com/problems/duplicate-zeros/)