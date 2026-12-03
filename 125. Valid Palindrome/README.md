# 125. Valid Palindrome

### Difficulty: Easy

## Description
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

 
Example 1:


Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.


Example 2:


Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.


Example 3:


Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.


 
Constraints:


	1 <= s.length <= 2 * 105
	s consists only of printable ASCII characters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 17
- **Memory**: 12700000
- **Language**: python

## Code
```python
class Solution(object):
    def isPalindrome(self, s):
        string = s.lower()
        si, ei = 0, len(string) - 1

        while si < ei:
            if not (97 <= ord(string[si]) <= 122 or 48 <= ord(string[si]) <= 57):
                si += 1
            elif not (97 <= ord(string[ei]) <= 122 or 48 <= ord(string[ei]) <= 57):
                ei -= 1
            elif string[si] != string[ei]:
                return False
            else:
                si += 1
                ei -= 1
        return True
```
