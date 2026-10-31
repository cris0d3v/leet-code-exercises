"""
LeetCode 1456: Maximum Number of Vowels in a Substring of Given Length
Category: 03_Sliding_Window
URL: https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {"a", "e", "i", "o", "u"}
        current_vowels = sum(1 for char in s[:k] if char in vowels)
        max_vowels = current_vowels
        if max_vowels == k:
            return k
        for i in range(k, len(s)):
            if s[i - k] in vowels:
                current_vowels -= 1
            if s[i] in vowels:
                current_vowels += 1


if __name__ == "__main__":
    sol = Solution()
    print(sol)
