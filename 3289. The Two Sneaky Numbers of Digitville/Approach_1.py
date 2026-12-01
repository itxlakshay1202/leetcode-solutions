class Solution(object):
    def getSneakyNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        dic = {}
        res = []
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                if len(res) == 0:
                    res.append(i)
                else:
                    res.append(i)
                    return res 