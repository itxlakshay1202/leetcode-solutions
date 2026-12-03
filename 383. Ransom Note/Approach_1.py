class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        dic1 = {}
        for i in ransomNote:
            if i not in dic1:
                dic1[i] = 1
            else:
                dic1[i] += 1

        dic2 = {}
        for j in magazine:
            if j not in dic2:
                dic2[j] = 1
            else:
                dic2[j] += 1

        for i in dic1:
            if i not in dic2 or dic1[i] > dic2[i] :
                return False
        return True