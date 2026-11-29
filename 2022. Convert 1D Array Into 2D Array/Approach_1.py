class Solution(object):
    def construct2DArray(self, original, m, n):
        """
        :type original: List[int]
        :type m: int
        :type n: int
        :rtype: List[List[int]]
        """
        if len(original) != m*n:
            return []
        else:
            lst = []
            i = 1
            while i <= m:
                lst.append(original[n*(i-1) : n *i])
                i+=1
            return lst