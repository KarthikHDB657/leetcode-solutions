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
        