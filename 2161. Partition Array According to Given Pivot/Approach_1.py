class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        before = []
        num_pivot = []
        after = []
        for i in nums:
            if i < pivot:
                before.append(i)
            elif i == pivot:
                num_pivot.append(pivot)
            else:
                after.append(i)

        return before+num_pivot+after