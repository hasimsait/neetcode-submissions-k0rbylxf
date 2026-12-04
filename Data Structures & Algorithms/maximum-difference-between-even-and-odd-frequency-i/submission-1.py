class Solution:
    def maxDifference(self, s: str) -> int:
        #maxodd mineven
        ct=defaultdict(int)
        for c in s:
            ct[c]+=1
        mo,me=0,len(s)
        for c in ct:
            if ct[c]%2==0:
                me=min(me,ct[c])
            else:
                mo=max(mo,ct[c])
        return mo-me