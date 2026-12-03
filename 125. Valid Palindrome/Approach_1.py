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