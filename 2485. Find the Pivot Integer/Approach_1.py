class Solution(object):
    def pivotInteger(self, n):
        """
        :type n: int
        :rtype: int
        """
        n_c = n
        sum_l = n * (n+1) / 2
        sum_r = n
        while n_c > 0:
            if sum_l == sum_r:
                return n_c
            else:
                sum_r += n_c-1
                sum_l -= n_c
                n_c -= 1

        return -1