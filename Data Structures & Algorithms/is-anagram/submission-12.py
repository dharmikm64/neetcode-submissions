class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sortedString = sorted(s)
        sortedStringg = sorted(t)

        if sortedString == sortedStringg :
            return True 
        else: 
            return False 

        return False