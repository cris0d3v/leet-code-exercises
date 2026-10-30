"""
LeetCode 283: Move Zeroes
Category: 02_Two_Pointers
URL: https://leetcode.com/problems/move-zeroes/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        ult_cero = 0
        for i in range (len(nums)):
            if nums[i] != 0:
                nums[ult_cero], nums[i] = nums[i], nums[ult_cero]
                ult_cero += 1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
