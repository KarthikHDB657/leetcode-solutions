# Valid Palindrome II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s`, return `true` *if the *`s`* can be palindrome after deleting **at most one** character from it*.

 

Original
Python
**Example 1:**

```
Input: s = "aba"
Output: true

```

**Example 2:**

```
Input: s = "abca"
Output: true
Explanation: You could delete the character 'c'.

```

**Example 3:**

```
Input: s = "abc"
Output: false

```

 

**Constraints:**

- 1 <= s.length <= 105
- s consists of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 41 ms (beats 93.05%)  
**Memory:** 12.5 MB (beats 33.57%)  
**Submitted:** 2026-12-20T10:44:03.562Z  

```py
class Solution(object):
    def validPalindrome(self, s):
        left, right = 0, len(s) - 1
        
        while left < right:
            if s[left] != s[right]:
                # Only two possibilities at the first mismatch:
                skip_left = s[left + 1 : right + 1]
                skip_right = s[left : right]
                return skip_left == skip_left[::-1] or skip_right == skip_right[::-1]
            left += 1
            right -= 1
            
        return True

```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome-ii/)