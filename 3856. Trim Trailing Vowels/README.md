# 3856. Trim Trailing Vowels

### Difficulty: Easy

## Description
You are given a string s that consists of lowercase English letters.

Return the string obtained by removing all trailing vowels from s.

The vowels consist of the characters 'a', 'e', 'i', 'o', and 'u'.

 
Example 1:


Input: s = "idea"

Output: "id"

Explanation:

Removing "idea", we obtain the string "id".


Example 2:


Input: s = "day"

Output: "day"

Explanation:

There are no trailing vowels in the string "day".


Example 3:


Input: s = "aeiou"

Output: ""

Explanation:

Removing "aeiou", we obtain the string "".


 
Constraints:


	1 <= s.length <= 100
	s consists of only lowercase English letters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 2
- **Memory**: 12240000
- **Language**: python

## Code
```python
class Solution(object):
    def trimTrailingVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        ei = len(s) -1
        while ei >= 0 and (s[ei] == 'a' or s[ei] == 'e' or s[ei] == 'i' or s[ei] == 'o' or s[ei] == 'u'):
            ei -= 1
        if ei == -1:
            return ""
        return s[:ei+1]
```
