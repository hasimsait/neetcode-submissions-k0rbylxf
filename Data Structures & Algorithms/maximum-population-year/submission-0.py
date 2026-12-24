class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        #having a tough week, will keep solving easy to keep the streak
        a=[0]*101
        for l in logs:
            a[l[0]-1950]+=1
            a[l[1]-1950]-=1
        c=0
        ma=0
        for i,y in enumerate(a):
            c+=y
            if c>a[ma]:
                ma=i
                a[ma]=c
        return ma+1950
