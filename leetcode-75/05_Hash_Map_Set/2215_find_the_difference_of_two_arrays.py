"""
LeetCode 2215: Find the Difference of Two Arrays
Category: 05_Hash_Map_Set
URL: https://leetcode.com/problems/find-the-difference-of-two-arrays/description/

Time Complexity:  O(m + n)
Space Complexity: O(m + n) -> sets y listas de salida
"""

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1, set2 = set(nums1), set(nums2)
        return [list(set1 - set2), list(set2 - set1)]

if __name__ == "__main__":
    sol = Solution()
    print(sol)
