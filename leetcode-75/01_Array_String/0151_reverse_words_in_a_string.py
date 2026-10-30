"""
LeetCode 151: Reverse Words in a String
Category: 01_Array_String
URL: https://leetcode.com/problems/reverse-words-in-a-string/description/

Time Complexity:  O(n)
Space Complexity: O(n)
"""


class Solution:
    def reverseWords(self, s: str) -> str:
        result = " ".join(s.strip().split()[::-1])
        return result

if __name__ == "__main__":
    sol = Solution()
    print(sol)
