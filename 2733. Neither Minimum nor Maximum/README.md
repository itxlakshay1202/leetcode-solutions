# 2733. Neither Minimum nor Maximum

### Difficulty: Easy

## Description
Given an integer array nums containing distinct positive integers, find and return any number from the array that is neither the minimum nor the maximum value in the array, or -1 if there is no such number.

Return the selected integer.

 
Example 1:


Input: nums = [3,2,1,4]
Output: 2
Explanation: In this example, the minimum value is 1 and the maximum value is 4. Therefore, either 2 or 3 can be valid answers.


Example 2:


Input: nums = [1,2]
Output: -1
Explanation: Since there is no number in nums that is neither the maximum nor the minimum, we cannot select a number that satisfies the given condition. Therefore, there is no answer.


Example 3:


Input: nums = [2,1,3]
Output: 2
Explanation: Since 2 is neither the maximum nor the minimum value in nums, it is the only valid answer. 


 
Constraints:


	1 <= nums.length <= 100
	1 <= nums[i] <= 100
	All values in nums are distinct

## Submission Details
- **Status**: Accepted
- **Runtime**: 44
- **Memory**: 12020000
- **Language**: python

## Code
```python
class Solution(object):
    def findNonMinOrMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) == 2 or len(nums) == 1:
            return -1
        
        if nums[0] > nums[1]:
            max = nums[0]
            min = nums[1]
        else:
            max = nums[1]
            min = nums[0]

        i = 2
        while i < len(nums):
            if nums[i] > max:
                max = nums[i]
            if nums[i] < min:
                min = nums[i]

            i += 1

        nums.remove(max)
        nums.remove(min)
        return nums[0]
```
