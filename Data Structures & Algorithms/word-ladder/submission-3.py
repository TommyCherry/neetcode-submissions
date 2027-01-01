from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        queue = deque([beginWord])
        words = set(wordList)
        dist = 1

        while queue:
            for i in range(len(queue)):

                word = queue.popleft()
                if word == endWord:
                    return dist

                for j in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if word[j] == c:
                            continue
                        
                        neighbor = word[:j] + c + word[j+1:]

                        if neighbor in words:
                            queue.append(neighbor)
                            words.remove(neighbor)
            dist += 1
        
        return 0