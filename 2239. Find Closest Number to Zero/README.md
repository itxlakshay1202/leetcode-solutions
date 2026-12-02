# 2239. Find Closest Number to Zero

### Difficulty: Easy

## Description
Given an integer array nums of size n, return the number with the value closest to 0 in nums. If there are multiple answers, return the number with the largest value.
 
Example 1:


Input: nums = [-4,-2,1,4,8]
Output: 1
Explanation:
The distance from -4 to 0 is |-4| = 4.
The distance from -2 to 0 is |-2| = 2.
The distance from 1 to 0 is |1| = 1.
The distance from 4 to 0 is |4| = 4.
The distance from 8 to 0 is |8| = 8.
Thus, the closest number to 0 in the array is 1.


Example 2:


Input: nums = [2,-1,1]
Output: 1
Explanation: 1 and -1 are both the closest numbers to 0, so 1 being larger is returned.


 
Constraints:


	1 <= n <= 1000
	-105 <= nums[i] <= 105

## Submission Details
- **Status**: Accepted
- **Runtime**: 10
- **Memory**: 12160000
- **Language**: python

## Code
```python
class Solution(object):
    def findClosestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if nums[0] == 0:
            return 0
        elif nums[0] > 0:
            closest = nums[0]
            num = nums[0]
        else:
            closest = nums[0] * -1
            num = nums[0]

        i = 1
        while i < len(nums):
            if nums[i] == 0 :
                return 0
            elif nums[i] > 0:
                if nums[i] <= closest:
                    closest = nums[i]
                    num = nums[i]
            else:
                if nums[i] * -1 < closest:
                    closest = nums[i] * -1
                    num = nums[i]
            i+=1

        return num
```
