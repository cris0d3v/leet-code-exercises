"""
LeetCode 1431: Kids With the Greatest Number of Candies
Category: 01_Array_String
URL: https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/description/

Time Complexity:  O(n)
Space Complexity: O(n) -> lista de resultado
"""

class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        max_candies = max(candies)
        return [c + extraCandies >= max_candies for c in candies]

if __name__ == "__main__":
    sol = Solution()
    print(sol)
