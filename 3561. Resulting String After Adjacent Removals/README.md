# 3561. Resulting String After Adjacent Removals

### Difficulty: Medium

## Description
You are given a string s consisting of lowercase English letters.

You must repeatedly perform the following operation while the string s has at least two consecutive characters:


	Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
	Shift the remaining characters to the left to fill the gap.


Return the resulting string after no more operations can be performed.

Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.

 
Example 1:


Input: s = "abc"

Output: "c"

Explanation:


	Remove "ab" from the string, leaving "c" as the remaining string.
	No further operations are possible. Thus, the resulting string after all possible removals is "c".



Example 2:


Input: s = "adcb"

Output: ""

Explanation:


	Remove "dc" from the string, leaving "ab" as the remaining string.
	Remove "ab" from the string, leaving "" as the remaining string.
	No further operations are possible. Thus, the resulting string after all possible removals is "".



Example 3:


Input: s = "zadb"

Output: "db"

Explanation:


	Remove "za" from the string, leaving "db" as the remaining string.
	No further operations are possible. Thus, the resulting string after all possible removals is "db".



 
Constraints:


	1 <= s.length <= 105
	s consists only of lowercase English letters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 1528
- **Memory**: 13960000
- **Language**: python

## Code
```python
class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if len(stack) == 0:
                stack.append(i)
            else:
                top = len(stack)-1
                if ord(i)+1 == ord(stack[top]) or ord(stack[top]) + 1 == ord(i):
                    stack.pop()
                    continue
                elif (ord(i) == 97 and ord(stack[top]) == 122) or (ord(i) == 122 and ord(stack[top]) == 97):
                    stack.pop()
                    continue
                else:
                    stack.append(i)

        return "".join(stack)

```
