class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sum_r = 0
        sum_l = 0
        res = []
        for i in nums:
            sum_r += i
        i = 0
        while i < len(nums):
            sum_r -= nums[i]
            if i > 0:
                sum_l += nums[i-1]

            if sum_l >= sum_r:
                res.append(sum_l-sum_r)
            else:
                res.append(sum_r - sum_l)

            i+=1
        return res 