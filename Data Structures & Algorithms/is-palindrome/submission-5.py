class Solution:
    def isPalindrome(self, s: str) -> bool:
        new=""
        for c in s:
            if c.isalnum():
                new+=c.lower()
        return True if new==new[::-1] else False