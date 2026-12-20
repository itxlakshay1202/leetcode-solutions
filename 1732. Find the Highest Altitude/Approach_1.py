class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        max = 0
        altitude = [0]
        i = 0
        while i < len(gain):
            height = altitude[i] + gain[i]
            altitude.append(height)
            if height > max:
                max = height
            i+=1
        return max