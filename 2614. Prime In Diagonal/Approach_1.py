class Solution(object):
    def isPrime(self,n):
        i = 2
        if n < 2:
            return False

        while i <= n ** 0.5:
            if n % i == 0:
                return False
            if i == 2:
                i += 1
            else:
                i+=2

        return True

    def diagonalPrime(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        i = 0
        n = len(nums) -1
        max = 0
        while i <= n:
            if self.isPrime(nums[i][i]):
                if nums[i][i] > max:
                    max = nums[i][i]
                if i == n-i:
                    i+=1
                    continue
            if self.isPrime(nums[i][n-i]):
                if nums[i][n-i] > max:
                    max = nums[i][n-i]
            i += 1
        
        return max