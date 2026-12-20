class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        new = []
        lst = s.split(" ")
        for i in lst:
            if i !=  u'':
                new.append(i)
        return " ".join(new[::-1])
        