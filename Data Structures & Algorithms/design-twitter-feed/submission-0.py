import heapq
from collections import deque

class Twitter:

    def __init__(self):
        self.tweets = {}
        self.following = {}
        self.tweet_num = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_num += 1

        if userId not in self.tweets:
            self.tweets[userId] = []
        
        self.tweets[userId].append([self.tweet_num, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.following.get(userId, set()) | {userId}
        
        arr = deque(self.tweets.get(uid, [])[-10:][::-1]
        for uid in users)

        def merge(a1, a2):
            temp = []
            i, j = 0, 0
            
            while i < len(a1) and j < len(a2) and len(temp) < 10:
                if a1[i][0] > a2[j][0]:
                    temp.append(a1[i])
                    i += 1
                else:
                    temp.append(a2[j])
                    j += 1
            while i < len(a1) and len(temp) < 10:
                temp.append(a1[i])
                i += 1
            while j < len(a2) and len(temp) < 10:
                temp.append(a2[j])
                j += 1
            
            arr.append(temp)

        while len(arr) > 1:
            a1 = arr.popleft()
            a2 = arr.popleft()
            merge(a1, a2)
                
        return [ID for num, ID in arr[0]]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()

        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)