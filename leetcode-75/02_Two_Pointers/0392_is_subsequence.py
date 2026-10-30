"""
LeetCode 392: Is Subsequence
Category: 02_Two_Pointers
URL: https://leetcode.com/problems/is-subsequence/description/

Time Complexity:  O(m + n)
Space Complexity: O(1)
"""

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i,j = 0,0
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            j += 1
        return i == len(s)

if __name__ == "__main__":
    sol = Solution()
    print(sol)
