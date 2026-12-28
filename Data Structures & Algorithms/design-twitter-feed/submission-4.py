import heapq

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
        users = (self.following.get(userId, set())) | {userId}
        heap = []
        ans = [] 

        for uid in users:
            if uid in self.tweets:
                tweets = self.tweets[uid]
                index = len(tweets) - 1
                time, tweetId = tweets[index]

                heap.append((-time, tweetId, uid, index))
        
        heapq.heapify(heap)

        while heap and len(ans) < 10:
            neg_time, tweetId, uid, index = heapq.heappop(heap)
            index -= 1
            ans.append(tweetId)

            if index >= 0:
                time, tweetId = self.tweets[uid][index]
                heapq.heappush(heap, (-time, tweetId, uid, index))
        
        
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)

        