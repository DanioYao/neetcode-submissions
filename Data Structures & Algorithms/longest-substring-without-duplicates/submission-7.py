class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 1
        checker = 0
        holder = 0
        sub = set()
        if s == "":
            return 0
        while checker < len(s):
            if s[checker] not in sub:
                sub.add(s[checker])                    # add, not append
                max_length = max(max_length, len(sub))
            else:
                while s[checker] in sub:
                    sub.remove(s[holder])              # remove the front char by value
                    holder += 1
                sub.add(s[checker])
            checker += 1
        return max_length