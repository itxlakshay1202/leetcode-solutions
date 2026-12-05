class Solution(object):
    def generateTag(self, caption):
        """
        :type caption: str
        :rtype: str
        """
        string = "#"
        lst = caption.split(" ")
        print(lst)
        j = 0
        for i in lst:
            if i == '':
                continue
            if j == 0:
                string += "".join(i.lower())
                j+=1
            else:
                string += "".join(i.capitalize())

        if len(string) <= 100:
            return string
        else:
            return string[0:100]
            