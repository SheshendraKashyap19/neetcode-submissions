class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        rev=s[::-1]
        if s==rev:
            return True
        else:
            return False
        
        