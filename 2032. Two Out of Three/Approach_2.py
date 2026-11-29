class Solution(object):
    def twoOutOfThree(self, nums1, nums2, nums3):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type nums3: List[int]
        :rtype: List[int]
        """
        dic = {}
        res = []
        for i in nums1:
            if i not in dic:
                dic[i] = 1
        for i in set(nums2):
            if i not in dic :
                dic[i] = 1
            else:
                dic[i] = 2
        for i in set(nums3):
            if i in dic:
                dic[i] += 1
        
        for i in dic:
            if dic[i] >= 2:
                res.append(i)

        return res