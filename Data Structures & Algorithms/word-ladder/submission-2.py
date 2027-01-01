from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        
        adj = [set() for _ in range(len(wordList))]
        end_idx = wordList.index(endWord)

        def is_adjacent(word1, word2):
            diff = 0
            
            for k in range(len(word1)):
                if word1[k] != word2[k]:
                    diff += 1
                if diff > 1:
                    return False
                
            return diff == 1

        for i in range(len(wordList)):
            for j in range(i + 1, len(wordList)):
                word1, word2 = wordList[i], wordList[j]
                if is_adjacent(word1, word2):
                    adj[i].add(j)
                    adj[j].add(i)
        
        queue = deque(
            i for i in range(len(wordList))
            if is_adjacent(beginWord, wordList[i])
        )
        visited = set(queue)
        dist = 2

        while queue:

            for i in range(len(queue)):
                node = queue.popleft()
                
                if node == end_idx:
                    return dist
                
                visited.add(node)

                for neighbor in adj[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
            
            dist += 1
        
        return 0