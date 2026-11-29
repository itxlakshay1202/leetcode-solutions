class Solution(object):
    def minLength(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack = []
        for i in s:
            top = len(stack) -1
            if top < 0:
                stack.append(i)
                continue
            if i == 'B' and stack[top] == 'A' or i == 'D' and stack[top] == 'C':
                stack.pop()
            else:
                stack.append(i)

        return len(stack)