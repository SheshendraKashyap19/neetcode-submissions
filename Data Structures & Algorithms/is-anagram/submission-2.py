class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        rev=s[::-1]
        if len(s)!=len(t):
            return False
        return sorted(s)==sorted(t)
        
        