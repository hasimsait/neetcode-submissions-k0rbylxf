class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        num[:]=num[::-1]
        i=0
        while k:
            d=k%10
            if i<len(num):
                num[i]+=d
            else:
                num.append(d)
            c=num[i]//10
            num[i]%=10
            k//=10
            k+=c
            i+=1
        num[:]=num[::-1]
        return num
