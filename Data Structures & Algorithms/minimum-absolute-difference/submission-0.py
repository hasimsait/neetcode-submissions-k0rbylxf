class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        p=float('-inf')
        m=float('inf')
        arr.sort()
        for n in arr:
            m=min(n-p,m)
            p=n
        c={x for x in arr}
        r=[]
        for n in arr:
            if n-m in c:
                r.append([n-m,n])
        return r

