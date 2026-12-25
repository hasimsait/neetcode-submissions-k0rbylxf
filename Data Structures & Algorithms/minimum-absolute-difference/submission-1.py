class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        p=float('-inf')
        m=float('inf')
        arr.sort()
        for n in arr:
            m=min(n-p,m)
            p=n
        r=[]
        for i in range(1,len(arr)):
            if arr[i]-arr[i-1]==m:
                r.append([arr[i]-m,arr[i]])
        return r

