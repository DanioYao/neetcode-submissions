class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {')': '(', '}': '{', ']': '['}
        lst = []
        for char in s:
            if char in parentheses:
                if lst and lst[-1] == parentheses[char]:
                    lst.pop()
                else:
                    return False
            else:
                lst.append(char)
        if not lst:
            return True
        else:
            return False 