class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        dic1 = {}
        dic2 = {}
        for i in s:
            if i not in dic1:
                dic1[i] = 1
            else:
                dic1[i] += 1

        for j in t:
            if j not in dic2:
                dic2[j] = 1
            else:
                dic2[j] += 1
        print(dic1)
        print(dic2)
        if dic1 == dic2:
            return True
        else:
            return False