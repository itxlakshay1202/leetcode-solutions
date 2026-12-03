class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        dic1 = {}
        for i in s:
            if i not in dic1:
                dic1[i] = 1
            else:
                dic1[i] += 1

        dic2 = {}
        for j in t:
            if j not in dic2:
                dic2[j] = 1
            else:
                dic2[j] += 1

        for i in dic2:
            if dic1.get(i, 0) != dic2[i]:
                return i