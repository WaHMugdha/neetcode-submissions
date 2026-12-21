class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_len = 0
        res = ""

        def palindrome_check(l, r):
            nonlocal max_len, res
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > max_len:
                    max_len = r - l + 1
                    res = s[l:r+1]
                l -= 1
                r += 1
        
        for i in range(len(s)):
            # odd len palindromes
            palindrome_check(i, i)

            # even length palindromes
            palindrome_check(i, i + 1)

        return res


