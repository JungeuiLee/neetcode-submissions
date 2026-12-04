class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def back(open_c, close_c):
            if open_c == n and close_c == n:
                result.append("".join(path))
                return

            if open_c < n:
                path.append("(")
                back(open_c+1, close_c)
                path.pop()

            if close_c < open_c :
                path.append(")")
                back(open_c, close_c+1)
                path.pop()

        back(0,0)
        return result
