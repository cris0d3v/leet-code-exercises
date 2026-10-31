"""
LeetCode 1679: Max Number of K-Sum Pairs
Category: 02_Two_Pointers
URL: https://leetcode.com/problems/max-number-of-k-sum-pairs/description/

Time Complexity:  O(n log n)
Space Complexity: O(n) -> temporal usado por sort() en Python
"""

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        right = len(nums)-1
        operations = 0
        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == k:
                operations += 1 
                left += 1
                right -=1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
