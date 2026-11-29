class Solution(object):
    def checkXMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: bool
        """
        size = len(grid) -1
        n = 0
        for i in grid:
            if i[n] == 0 or i[size-n] == 0:
                return False
            j = 0
            while j < len(i):
                if j == n or j == size-n:
                    j+= 1
                    continue
                if i[j] != 0:
                    return False
                j+=1
            n+=1
        return True