class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        dic = {}
        res = []
        min = 101 
        max = 0
        for i in nums:
            dic[i] = 1
            if i > max:
                max = i
            if i < min:
                min = i

        for i in range(min,max):
            if i not in dic:
                res.append(i)

        return res