class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        rev=s[::-1]
        if s==rev and len(s)==len(rev):
            return True
        else:
            return False
        
        