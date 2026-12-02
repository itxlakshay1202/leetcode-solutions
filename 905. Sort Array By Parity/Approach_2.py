class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        si = 0
        ei = len(nums)-1
        while nums[si] % 2 == 0 and si < ei:
            si += 1

        while nums[ei] % 2 == 1 and ei > si:
            ei -= 1

        while si <= ei:
            if nums[si] % 2 == 1 and nums[ei]%2 == 0:
                temp = nums[si]
                nums[si] = nums[ei]
                nums[ei] = temp
                si += 1
                ei -= 1
            elif nums[si] % 2 == 0:
                si += 1
            else:
                ei -= 1

        return nums
        