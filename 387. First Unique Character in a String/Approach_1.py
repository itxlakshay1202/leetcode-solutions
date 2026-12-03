class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        unique = []
        not_unique = []
        for i in s:
            if i not in unique and i not in not_unique:
                unique.append(i)
            elif i in unique :
                unique.remove(i)
                not_unique.append(i)
            
        if len(unique) == 0:
            return -1
        else:
            return s.find(unique[0])
