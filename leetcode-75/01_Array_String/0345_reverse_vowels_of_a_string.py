"""
LeetCode 345: Reverse Vowels of a String
Category: 01_Array_String
URL: https://leetcode.com/problems/reverse-vowels-of-a-string/description/

Time Complexity:  O(n)
Space Complexity: O(n) -> se copia la cadena a una lista
"""

class Solution:
    def reverseVowels(self, s: str) -> str:

        vocales = set('aeiouAEIOU')
        caracteres = list(s)
        iz,de = 0, len(caracteres)-1

        while iz < de:
            if caracteres[iz] not in vocales:
                iz += 1
            elif caracteres[de] not in vocales:
                de -= 1

if __name__ == "__main__":
    sol = Solution()
    print(sol)
