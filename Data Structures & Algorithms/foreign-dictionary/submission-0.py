class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        # a: b means a < b

        letters = {char for word in words for char in word}
        adj = {char: set() for char in letters}

        for i in range(len(words) - 1):
            word1, word2 = words[i], words[i + 1]
            for j in range(min(len(word1), len(word2))):
                if word1[j] != word2[j]:
                    char1 = word1[j]
                    char2 = word2[j]
                    adj[char1].add(char2)
                    break
            else:
                if len(word1) > len(word2):
                    return ""

        visiting = set()
        visited = set()
        order = []

        def dfs(char):
            # TODO: Detect a cycle
            if char in visiting:
                return False
            # TODO: Check if already fully explored
            if char in visited:
                return True
            # TODO: Mark char as visiting
            visiting.add(char)

            for neighbor in adj[char]:
                # TODO: Recursively explore neighbor
                if not dfs(neighbor):
                    return False

            # TODO: Update visiting and visited
            visited.add(char)
            visiting.remove(char)

            # TODO: Append char to order
            order.append(char)

            return True
        
        for char in letters:
            if not dfs(char):
                return ""
        
        return "".join(order[::-1])

                            