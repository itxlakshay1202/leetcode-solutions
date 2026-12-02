class Solution(object):
    def maxFrequencyElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max = 0
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] +=1
            if dic[i] > max:
                max = dic[i]

        count = 0
        for i in dic:
            if dic[i] == max:
                count+=max

        return count