"""
LeetCode 1493: Longest Subarray of 1's After Deleting One Element
Category: 03_Sliding_Window
URL: https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        zero = 0
        left = 0
        ans = 0
        for right in range(n):
            if nums[right] == 0:
                zero += 1
            while zero > 1:
                if nums[left] == 0:
                    zero -= 1
                left += 1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
