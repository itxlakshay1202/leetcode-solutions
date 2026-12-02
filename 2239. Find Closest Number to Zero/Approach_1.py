class Solution(object):
    def findClosestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if nums[0] == 0:
            return 0
        elif nums[0] > 0:
            closest = nums[0]
            num = nums[0]
        else:
            closest = nums[0] * -1
            num = nums[0]

        i = 1
        while i < len(nums):
            if nums[i] == 0 :
                return 0
            elif nums[i] > 0:
                if nums[i] <= closest:
                    closest = nums[i]
                    num = nums[i]
            else:
                if nums[i] * -1 < closest:
                    closest = nums[i] * -1
                    num = nums[i]
            i+=1

        return num