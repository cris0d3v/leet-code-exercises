"""
LeetCode 443: String Compression
Category: 01_Array_String
URL: https://leetcode.com/problems/string-compression/description/

Time Complexity:  O(n)
Space Complexity: O(1)
"""

class Solution:
    def compress(self, chars: List[str]) -> int:
        i = 0          
        j = 0        
        while j < len(chars):
            letra = chars[j]
            count = 0
            while j < len(chars) and chars[j] == letra:
                j += 1
                count += 1
            chars[i] = letra
            i += 1
            if count > 1:
                for d in str(count):
                    chars[i] = d
                    i += 1
        return i

if __name__ == "__main__":
    sol = Solution()
    print(sol)
