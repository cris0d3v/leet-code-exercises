"""
LeetCode 605: Can Place Flowers
Category: 01_Array_String
URL: https://leetcode.com/problems/can-place-flowers/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""


class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        for i, val in enumerate(flowerbed):
            if val == 0 and (i == 0 or flowerbed[i-1] == 0) and (i == len(flowerbed)-1 or flowerbed[i+1] == 0):
                flowerbed[i] = 1
                n -= 1
            if n <= 0:
                return True

if __name__ == "__main__":
    sol = Solution()
    print(sol)
