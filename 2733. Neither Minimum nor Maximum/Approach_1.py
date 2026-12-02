class Solution(object):
    def findNonMinOrMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) == 2 or len(nums) == 1:
            return -1
        
        if nums[0] > nums[1]:
            max = nums[0]
            min = nums[1]
        else:
            max = nums[1]
            min = nums[0]

        i = 2
        while i < len(nums):
            if nums[i] > max:
                max = nums[i]
            if nums[i] < min:
                min = nums[i]

            i += 1

        nums.remove(max)
        nums.remove(min)
        return nums[0]