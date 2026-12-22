class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.word = word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        ans = []
        visited = set()

        trie = Trie()
        for word in words:
            trie.insert(word)

        def dfs(row, col, node):
            if (
                not (0 <= row < ROWS and 0 <= col < COLS)
                or (row, col) in visited
            ):
                return

            char = board[row][col]

            # TODO: Check whether char exists in the trie.
            if char not in node.children:
                return

            # TODO: Advance to the corresponding child.
            node = node.children[char]

            # TODO: Handle finding a complete word.
            if node.word:
                ans.append(node.word)
                node.word = None

            visited.add((row, col))

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                dfs(row + dr, col + dc, node)

            visited.remove((row, col))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, trie.root)

        return ans