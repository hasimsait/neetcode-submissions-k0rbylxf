class Solution:
    def frequencySort(self, s: str) -> str:
        ctr=defaultdict(int)
        for c in s:
            ctr[c]+=1
        a=[(ctr[x],x) for x in ctr]
        a.sort(reverse=True)
        r=[]
        for c in a:
            for _ in range(c[0]):
                r.append(c[1])
        return "".join(r)