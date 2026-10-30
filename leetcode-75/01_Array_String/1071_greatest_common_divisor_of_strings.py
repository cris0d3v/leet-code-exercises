"""
LeetCode 1071: Greatest Common Divisor of Strings
Category: 01_Array_String
URL: https://leetcode.com/problems/greatest-common-divisor-of-strings/description/

Time Complexity:  O(m + n)
Space Complexity: O(m + n) -> por las concatenaciones
"""

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        a,b = len(str1),len(str2)
        while b != 0:
            a,b = b, a % b
        long_mcd = a
        return str1[:long_mcd]

if __name__ == "__main__":
    sol = Solution()
    print(sol)
