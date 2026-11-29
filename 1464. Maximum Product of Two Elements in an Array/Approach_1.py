class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if nums[0] > nums[1]:
            max = nums[0]
            max_2 = nums[1]
        else:
            max_2 = nums[0]
            max = nums[1]
        i = 2
        while i < len(nums):
            if nums[i] > max:
                max_2 = max
                max = nums[i]
            elif nums[i] > max_2:
                max_2 = nums[i]
            i+=1
        print(max)
        print(max_2)
        return (max-1) * (max_2 -1)