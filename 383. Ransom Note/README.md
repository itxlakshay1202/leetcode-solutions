# 383. Ransom Note

### Difficulty: Easy

## Description
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

 
Example 1:
Input: ransomNote = "a", magazine = "b"
Output: false
Example 2:
Input: ransomNote = "aa", magazine = "ab"
Output: false
Example 3:
Input: ransomNote = "aa", magazine = "aab"
Output: true

 
Constraints:


	1 <= ransomNote.length, magazine.length <= 105
	ransomNote and magazine consist of lowercase English letters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 36
- **Memory**: 12456000
- **Language**: python

## Code
```python
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        dic1 = {}
        for i in ransomNote:
            if i not in dic1:
                dic1[i] = 1
            else:
                dic1[i] += 1

        dic2 = {}
        for j in magazine:
            if j not in dic2:
                dic2[j] = 1
            else:
                dic2[j] += 1

        for i in dic1:
            if i not in dic2 or dic1[i] > dic2[i] :
                return False
        return True
```
