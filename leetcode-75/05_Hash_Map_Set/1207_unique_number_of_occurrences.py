"""
LeetCode 1207: Unique Number of Occurrences
Category: 05_Hash_Map_Set
URL: https://leetcode.com/problems/unique-number-of-occurrences/description/

Time Complexity:  O(n)
Space Complexity: O(n)
"""

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = {}
        for num in arr:
            counts[num] = counts.get(num,0) + 1
        frequencies = counts.values()
        return len(frequencies) == len(set(frequencies))

if __name__ == "__main__":
    sol = Solution()
    print(sol)
