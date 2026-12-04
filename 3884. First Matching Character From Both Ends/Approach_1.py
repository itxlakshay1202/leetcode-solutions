class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = 0
        n = len(s) - 1
        while i <= n//2:
            if s[i] == s[n-i]:
                return i
            i+=1
        return -1