class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        result = []

        def back(i):
            if i == len(s):
                result.append(path.copy())
                return
            
            for j in range(i, len(s)):
                piece = s[i : j+1]
                if piece == piece[::-1]:
                    path.append(piece)
                    back(j+1)
                    path.pop()
        back(0)
        return result