class Solution:
    def makeGood(self, s: str) -> str:
        r=['.']
        for c in s:
            if abs(ord(r[-1])-ord(c))==ord('a')-ord('A'):
                r.pop()
            else:
                r.append(c)
        return "".join(r[1:])
