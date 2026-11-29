class Solution(object):
    def findDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        lst = []
        dic = {}
        for i in nums:
            if  i not in dic:
                dic[i] = 1
            else:
                dic[i] += 1

        for i in dic:
            if dic[i] == 2:
                lst.append(i)

        return lst