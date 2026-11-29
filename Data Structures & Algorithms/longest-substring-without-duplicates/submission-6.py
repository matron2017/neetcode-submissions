class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        past = set()
        longest = 0
        n = len(s)
        l = 0
        for r in range(n):
            while s[r] in past:
                past.remove(s[l])
                l += 1

            past.add(s[r])
            length = (r - l) + 1
            longest = max(length, longest)
        
        return longest
