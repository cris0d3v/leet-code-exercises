"""
LeetCode 1768: Merge Strings Alternately
Category: 01_Array_String
URL: https://leetcode.com/problems/merge-strings-alternately/description/

Time Complexity:  O(m + n)
Space Complexity: O(m + n) -> cadena de resultado
"""

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        i = j = 0
        while i < len(word1) and j < len(word2):
            result.append(word1[i])
            result.append(word2[j])
            i += 1
            j += 1 
        return "".join(result) + word1[i:] + word2[j:]

if __name__ == "__main__":
    sol = Solution()
    print(sol)
