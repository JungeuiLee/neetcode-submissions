class Tree:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = Tree()

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = Tree()
            cur = cur.children[w]
        cur.end=True

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if i == len(word):
                return node.end
            
            c = word[i]
            if c == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            else:
                if c not in node.children:
                    return False
                return dfs(i + 1, node.children[c])
        return dfs(0, self.root)

        # if word[0] == ".":
        #     cur = self.root
        #     cur = cur.children

        #     for w in word:
        #         if w not in cur.children:
        #             return False
        #         cur = cur.children[w]
        # else:
        #     cur = self.root
        #     for w in word:
        #         if w not in cur.children:
        #             return False
        #         cur = cur.children[w]