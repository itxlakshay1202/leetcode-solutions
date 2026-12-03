class Solution(object):
    def largestEven(self, s):
        """
        :type s: str
        :rtype: str
        """
        ei = len(s) - 1
        while ei >= 0:
            if ord(s[ei]) % 2 == 0:
                return s[:ei+1]
            else:
                ei -= 1

        return ""