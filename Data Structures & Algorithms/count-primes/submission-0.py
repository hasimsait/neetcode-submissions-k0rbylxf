class Solution:
    def countPrimes(self, n: int) -> int:
        a=[False]*n
        r=0
        for i in range(2,n):
            if not a[i]:
                r+=1
                for j in range(i*i,n,i):
                    a[j]=True
        return r