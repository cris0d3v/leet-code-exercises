"""
LeetCode 1732: Find the Highest Altitude
Category: 04_Prefix_Sum
URL: https://leetcode.com/problems/find-the-highest-altitude/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max_a = 0
        a = 0
        for i in gain:
            a += i
            max_a = max(max_a, a)
        return max_a

if __name__ == "__main__":
    sol = Solution()
    print(sol)
