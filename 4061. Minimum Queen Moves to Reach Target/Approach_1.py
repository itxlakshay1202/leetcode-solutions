class Solution(object):
    def minQueenMoves(self, source, target):
        """
        :type source: List[int]
        :type target: List[int]
        :rtype: int
        """
        if source == target:
            return 0
        elif source[0] == target[0] or source[1] == target[1]:
            return 1

        diff_x = source[0] - target[0]
        diff_y = source[1] - target[1]
        if diff_x == diff_y * -1 or diff_x == diff_y:
            return 1
        else:
            return 2 