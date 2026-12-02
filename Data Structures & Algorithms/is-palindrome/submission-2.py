class Solution:
    def isPalindrome(self, s: str) -> bool:
        #clean
        chars = []
        s = s.lower().replace(" ", "")
        for ch in s:
            if ch.isalnum():
                chars.append(ch)
        
        #main
        l = 0
        r = len(chars) - 1
        while l < r:
            if chars[l] != chars[r]:
                return False
            l, r = l + 1, r - 1
        return True
            