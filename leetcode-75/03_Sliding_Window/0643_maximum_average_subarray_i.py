"""
LeetCode 643: Maximum Average Subarray I
Category: 03_Sliding_Window
URL: https://leetcode.com/problems/maximum-average-subarray-i/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        current_sum = sum(nums[:k])
        max_sum = current_sum
        for i in range(k, len(nums)):
            current_sum += nums[i] - nums[i - k]
            if current_sum > max_sum:
                max_sum = current_sum
        return max_sum / k
        
if __name__ == "__main__":
    sol = Solution()
    print(sol)
