from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        
        front = {beginWord}
        back = {endWord}
        
        words.discard(beginWord)
        words.discard(endWord)

        dist = 1

        while front and back:
            if len(front) > len(back):
                front, back = back, front
            
            next_front = set()

            for word in front:
                
                for j in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if word[j] == c:
                            continue

                        neighbor = word[:j] + c + word[j+1:]
                        
                        if neighbor in back:
                            return dist + 1
                        
                        if neighbor in words:
                            next_front.add(neighbor)
                            words.remove(neighbor)
            
            front = next_front
            dist += 1
        
        return 0