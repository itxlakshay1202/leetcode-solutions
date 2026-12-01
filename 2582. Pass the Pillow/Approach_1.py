class Solution(object):
    def passThePillow(self, n, time):
        """
        :type n: int
        :type time: int
        :rtype: int
        """
        i = 1
        people = 1
        operator = 1
        while i <= time:
            if operator == 1:
                people += 1
                if people % n == 0:
                    operator += 1
            else:
                people -= 1
                if people == 1:
                    operator-=1
            i+=1

        return people