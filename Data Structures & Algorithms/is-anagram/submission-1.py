class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        al="abcdefghijklmnopqrstuvwxyz"
        for l in al:
            if s.count(l)!=t.count(l):
                return False
        return True
