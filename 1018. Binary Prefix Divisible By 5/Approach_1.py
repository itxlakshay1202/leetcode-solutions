class Solution(object):
    def prefixesDivBy5(self, nums):
        """
        :type nums: List[int]
        :rtype: List[bool]
        """
        i = 0
        num = 0
        res = []
        while i < len(nums):
            num = num * 2 + nums[i]
            if num % 5 == 0:
                res.append(True)
            else:
                res.append(False)
            i+=1
        return res