"""
LeetCode 334: Increasing Triplet Subsequence
Category: 01_Array_String
URL: https://leetcode.com/problems/increasing-triplet-subsequence/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""


f = float('inf')
        s = float('inf')

        for n in nums:
            if n <= f:
                f = n
            elif n <= s:
                s = n
            else: 
                return True
        return False
if __name__ == "__main__":
    sol = Solution()
    print(sol)
