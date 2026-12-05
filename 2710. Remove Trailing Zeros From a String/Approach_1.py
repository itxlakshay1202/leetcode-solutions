class Solution(object):
    def removeTrailingZeros(self, num):
        """
        :type num: str
        :rtype: str
        """
        
        ei = len(num)-1
        while ei >= 0 and num[ei] == '0':
            ei -= 1

        if ei == -1:
            return ""
        else:
            return num[0:ei+1]
