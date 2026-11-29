class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        stack = []
        for i in word:
            if i == ch:
                stack.append(i)
                break
            else:
                stack.append(i)

        if len(stack) == len(word) and stack[len(stack) -1] != ch:
            return word
        else:
            stack.reverse()
            return "".join(stack) + word[len(stack):len(word)] 
            
