class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        cs= set()
        r=[]
        for i,row in enumerate(matrix):
            cs.add((i,min(enumerate(row), key=lambda x: x[1])[0]))
        for j in range(len(matrix[0])):
            cmax = float('-inf')
            crow = -1
            for i in range(len(matrix)):
                if matrix[i][j]>cmax:
                    crow = i
                    cmax = matrix[i][j]
            if (crow,j) in cs:
                r.append(cmax)
        return r