# Reverse Words in a String III

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s`, reverse the order of characters in each word within a sentence while still preserving whitespace and initial word order.

 

Original
Python
**Example 1:**

```
Input: s = "Let's take LeetCode contest"
Output: "s'teL ekat edoCteeL tsetnoc"

```

**Example 2:**

```
Input: s = "Mr Ding"
Output: "rM gniD"

```

 

**Constraints:**

- 1 <= s.length <= 5 * 104
- s contains printable ASCII characters.
- s does not contain any leading or trailing spaces.
- There is at least one word in s.
- All the words in s are separated by a single space.

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 50.34%)  
**Memory:** 12.9 MB (beats 29.78%)  
**Submitted:** 2026-12-22T18:01:32.954Z  

```py
class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        words = s.split()
        res = []
        for word in words:
            rev = word[::-1]
            res.append(rev)
        return " ".join(res)
        
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-words-in-a-string-iii/)