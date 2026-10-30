"""
LeetCode 238: Product of Array Except Self
Category: 01_Array_String
URL: https://leetcode.com/problems/product-of-array-except-self/description/

Time Complexity:  O(n)
Space Complexity: O(1) -> sin contar el arreglo de salida
"""


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n
        i = 1
        while i < n:
            answer[i] = answer[i - 1] * nums[i - 1]
            i += 1
        right_product = 1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
