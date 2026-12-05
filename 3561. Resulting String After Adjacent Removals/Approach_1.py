class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if len(stack) == 0:
                stack.append(i)
            else:
                top = len(stack)-1
                if ord(i)+1 == ord(stack[top]) or ord(stack[top]) + 1 == ord(i):
                    stack.pop()
                    continue
                elif (ord(i) == 97 and ord(stack[top]) == 122) or (ord(i) == 122 and ord(stack[top]) == 97):
                    stack.pop()
                    continue
                else:
                    stack.append(i)

        return "".join(stack)
