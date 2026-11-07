"""
LeetCode 724: Find Pivot Index
Category: 04_Prefix_Sum
URL: https://leetcode.com/problems/find-pivot-index/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        suma_izquierda = 0
        for i, num in enumerate(nums):
            if suma_izquierda == total - suma_izquierda - num:
                return i
            suma_izquierda += num
        return -1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
