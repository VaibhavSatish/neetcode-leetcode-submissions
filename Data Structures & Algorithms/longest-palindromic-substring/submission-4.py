class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_len = 1
        best_start = 0
        size = len(s)
        def expand(left:int, right:int):
            nonlocal best_start
            nonlocal best_len
            if not s:
                return ""
            while (left >= 0 and right<size and s[left] == s[right]):
                curr_len = right-left+1
                if (curr_len > best_len):
                    best_start = left
                    best_len = curr_len
                left-=1
                right+=1
        for i in range(size):
            expand(i, i)
            expand(i, i+1)
        return s[best_start:best_start+best_len]