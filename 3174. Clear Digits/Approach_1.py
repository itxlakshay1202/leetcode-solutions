class Solution(object):
    def clearDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if ord(i) >= 48 and ord(i) <= 57:
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)