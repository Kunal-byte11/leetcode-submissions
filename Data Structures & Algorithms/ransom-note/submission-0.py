class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        need = {}

        have = {}

        for char in ransomNote:

            need[char] = need.get(char,0) + 1

        for char in magazine :
            have[char] = have.get(char,0) + 1

        for char , count in need.items():

            if  have.get(char,0) < count:
                return False

        return True





            