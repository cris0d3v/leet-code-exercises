"""
LeetCode 11: Container With Most Water
Category: 02_Two_Pointers
URL: https://leetcode.com/problems/container-with-most-water/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0 
        r = len(height) - 1
        m_w = 0
        while l < r:
            c_h = min(height[l],height[r])
            width = r - l
            c_a = c_h * width
            m_w = max(m_w,c_a)
            if height[l] < height[r]:
                l += 1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
