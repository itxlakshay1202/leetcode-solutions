class Solution(object):
    def transformArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res = []
        for i in nums:
            if i % 2 == 0:
                res.insert(0,0)
            else:
                res.append(1)

        return res