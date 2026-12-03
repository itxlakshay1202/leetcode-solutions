class Solution(object):
    def vowelConsonantScore(self, s):
        """
        :type s: str
        :rtype: int
        """
        v = 0
        c = 0
        for i in s:
            if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
                v += 1
            elif ord(i) >= 97 and ord(i) <= 122:
                c += 1

        if c == 0:
            return 0
        return v // c