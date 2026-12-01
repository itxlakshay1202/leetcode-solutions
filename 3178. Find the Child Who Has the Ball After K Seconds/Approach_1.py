class Solution(object):
    def numberOfChild(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        i = 1
        people = 1
        operator = 1
        while i <= k:
            if operator == 1:
                people += 1
                if people % n == 0:
                    operator += 1
            else:
                people -= 1
                if people == 1:
                    operator-=1
            i+=1

        return people-1