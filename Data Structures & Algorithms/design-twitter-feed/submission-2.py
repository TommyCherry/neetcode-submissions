from collections import deque

class Twitter:

    def __init__(self):
        self.following = {}
        self.tweets = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1

        if userId not in self.tweets:
            self.tweets[userId] = []
        
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        users = (self.following[userId] if userId in self.following else set()) | {userId}

        queue = deque(self.tweets.get(user, [])[-10::][::-1] for user in users)

        def merge(a1, a2):
            i, j = 0, 0
            temp = []

            while i < len(a1) and j < len(a2) and len(temp) < 10:
                if a1[i] > a2[j] and len(temp) < 10:
                    temp.append(a1[i])
                    i += 1
                elif len(temp) < 10:
                    temp.append(a2[j])
                    j += 1
            while i < len(a1) and len(temp) < 10:
                temp.append(a1[i])
                i += 1
            while j < len(a2) and len(temp) < 10:
                temp.append(a2[j])
                j += 1
            return temp
        
        while len(queue) > 1:
            a1 = queue.popleft()
            a2 = queue.popleft()
            queue.append(merge(a1, a2))
        
        return [tweetId for time, tweetId in queue[0]]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)

        
