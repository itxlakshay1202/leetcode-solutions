class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        max = candies[0]
        for i in candies :
            if i > max:
                max = i
        res = []
        for i in candies:
            if i + extraCandies >= max:
                res.append(True)
            else:
                res.append(False)

        return res