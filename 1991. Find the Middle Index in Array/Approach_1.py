class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sum_l = 0
        sum_r = 0
        i = 1
        while i < len(nums):
            sum_r+=nums[i]
            i+=1
        print(sum_r)
        i = 0
        while i < len(nums):
            if i == len(nums) -1 and sum_l != 0:
                return -1

            if sum_l == sum_r:
                return i
            else:
                sum_l += nums[i]
                sum_r -= nums[i+1]
                i+=1