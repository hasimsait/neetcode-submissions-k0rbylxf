class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        hasOpened=False
        b=[]
        bc=0
        r=[]
        for c in s:
            if bc>0:
                if bc==1 and c==')':
                    r.append("".join(b))
                    bc=0
                    b=[]
                elif c=="(":
                    b.append(c)
                    bc+=1
                elif c==")":
                    b.append(c)
                    bc-=1
            else:
                bc+=1
        return "".join(r)
