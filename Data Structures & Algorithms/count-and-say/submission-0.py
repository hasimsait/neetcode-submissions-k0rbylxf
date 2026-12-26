class Solution:
    def countAndSay(self, n: int) -> str:
        k="1"
        for i in range(1,n):
            r=[0," "]
            for c in k:
                if c==r[-1]:
                    r[-2] +=1
                else:
                    r.append(1)
                    r.append(c)
            for j in range(2,len(r),2):
                r[j]=str(r[j])
            k="".join(r[2:])
        return k