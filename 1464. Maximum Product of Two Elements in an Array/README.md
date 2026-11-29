# 1464. Maximum Product of Two Elements in an Array

### Difficulty: Easy

## Description
You are given an array of integers nums.

Choose two different indices i and j of that array.

Return the maximum value of (nums[i] - 1) * (nums[j] - 1).

 
Example 1:


Input: nums = [3,4,5,2]
Output: 12 
Explanation: If you choose the indices i=1 and j=2 (indexed from 0), you will get the maximum value, that is, (nums[1]-1)*(nums[2]-1) = (4-1)*(5-1) = 3*4 = 12. 


Example 2:


Input: nums = [1,5,4,5]
Output: 16
Explanation: Choosing the indices i=1 and j=3 (indexed from 0), you will get the maximum value of (5-1)*(5-1) = 16.


Example 3:


Input: nums = [3,7]
Output: 12


 
Constraints:


	2 <= nums.length <= 500
	1 <= nums[i] <= 10^3

## Submission Details
- **Status**: Accepted
- **Runtime**: 0 ms
- **Memory**: 12068000
- **Language**: python

## Code
```python
class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if nums[0] > nums[1]:
            max = nums[0]
            max_2 = nums[1]
        else:
            max_2 = nums[0]
            max = nums[1]
        i = 2
        while i < len(nums):
            if nums[i] > max:
                max_2 = max
                max = nums[i]
            elif nums[i] > max_2:
                max_2 = nums[i]
            i+=1
        print(max)
        print(max_2)
        return (max-1) * (max_2 -1)
```
