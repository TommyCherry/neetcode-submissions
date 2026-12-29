class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        letters = {char for word in words for char in word}

        adj = {char: set() for char in letters}

        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            for j in range(min(len(word1), len(word2))):
                if word1[j] != word2[j]:
                    adj[word1[j]].add(word2[j])
                    break
            else:
                if len(word1) > len(word2):
                    return ""
        
        visiting = set()
        visited = set()
        ans = []
            # adj:
        # n: f
        # h: e
        # r: n
        # e: r
        

        def dfs(char):
            if char in visited:
                return True
            if char in visiting:
                return False
            
            visiting.add(char)

            for child in adj[char]:
                if not dfs(child):
                    return False
            
            visiting.remove(char)
            visited.add(char)
            ans.append(char)
            return True

            
        for char in adj:
            if not dfs(char):
                return ""
        return "".join(reversed(ans))
            
            