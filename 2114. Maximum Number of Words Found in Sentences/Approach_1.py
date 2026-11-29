class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        lst = []
        for i in sentences:
            lst.append(i.count(" ") + 1)

        return max(lst)