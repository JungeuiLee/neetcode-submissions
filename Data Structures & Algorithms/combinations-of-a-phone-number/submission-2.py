class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dic = {2: ["a", "b", "c"],
               3: ["d", "e", "f"],
               4: ["g", "h", "i"],
               5: ["j", "k", "l"],
               6: ["m", "n", "o"],
               7: ["p", "q", "r", "s"],
               8: ["t", "u", "v"],
               9: ["w", "x", "y", "z"],
               }

        path = []
        result = []

        if digits == "":
            return []

        def back(i):
            if i == len(digits):
                result.append("".join(path))
                return 
            
            for ch in dic[int(digits[i])]:
                path.append(ch)
                back(i+1)
                path.pop()

        
        back(0)
        return result