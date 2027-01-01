class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
        for i in range(len(cleaned)//2):
            if cleaned[i] != cleaned[-i-1]:
                return False
        return True