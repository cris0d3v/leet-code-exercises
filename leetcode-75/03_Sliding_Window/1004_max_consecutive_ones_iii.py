"""
LeetCode 1004: Max Consecutive Ones III
Category: 03_Sliding_Window
URL: https://leetcode.com/problems/max-consecutive-ones-iii/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        zero_count = 0
        max_length = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            max_length = max(max_length, right - left + 1)
        return max_length

if __name__ == "__main__":
    sol = Solution()
    print(sol)
