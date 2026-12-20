class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        i = 0
        while i < len(s):
            if s[i] != '*':
                stack.append(s[i])
            elif len(stack) == 0:
                i += 1
                continue
            else:
                stack.pop()
            i += 1
        
        if len(stack) == 0:
            return ""
        else:
            return "".join(stack)
