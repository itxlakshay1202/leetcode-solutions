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
        visited = []
        for i in nums2:
            if i not in dic :
                dic[i] = 1
                visited.append(i)
                print(visited)
            elif i not in visited:
                dic[i] = 2
        visited = []
        for i in nums3:
            visited = []
            if i in dic and i not in visited:
                dic[i] += 1
                visited.append(i)
        
        for i in dic:
            if dic[i] >= 2:
                res.append(i)

        return res