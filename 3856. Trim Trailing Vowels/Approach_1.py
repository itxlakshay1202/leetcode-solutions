class Solution(object):
    def trimTrailingVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        ei = len(s) -1
        while ei >= 0 and (s[ei] == 'a' or s[ei] == 'e' or s[ei] == 'i' or s[ei] == 'o' or s[ei] == 'u'):
            ei -= 1
        if ei == -1:
            return ""
        return s[:ei+1]