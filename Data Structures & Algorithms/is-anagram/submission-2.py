class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dupS, dupT = {}, {}

        if len(s) != len(t):
            return False

        for a in s:
            dupS[a] = 1 + dupS.get(a, 0)

        for a in t:
            dupT[a] = 1 + dupT.get(a, 0)

        return dupS == dupT