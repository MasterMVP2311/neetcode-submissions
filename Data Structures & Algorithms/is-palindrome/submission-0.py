class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = normalize(s)
        for i in range(len(s)):
            if s[i] != s[len(s)-1-i]:
                return False
        return True


def normalize(s):
    return ''.join(c.lower() for c in s if c.isalnum())