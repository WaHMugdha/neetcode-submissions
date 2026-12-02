class Solution:
    def isValid(self, s: str) -> bool:
        valid = {']':'[',
        ')':'(',
        '}':'{'}
        check = []

        if (len(s) % 2 != 0):
            return False
        else:
            for char in s:
                if char in valid:
                    if not check or check[-1] != valid[char]:
                        return False
                    check.pop()
                else:
                    check.append(char)
            return not check
