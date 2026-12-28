class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        best = 0
        last_map = {}

        for right, curr in enumerate(s):
            if curr in last_map and last_map[curr] >= left:
                left = last_map[curr] + 1
            last_map[curr] = right

            if right - left + 1 > best:
                best = right - left + 1
        
        return best