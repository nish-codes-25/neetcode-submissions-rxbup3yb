class Twitter:

    def __init__(self):
        self.count = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.count, tweetId))
        if len(self.tweetMap[userId]) > 10:
            self.tweetMap[userId].pop(0)
        self.count -= 1 

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        latestTweetHeap = []

        self.followMap[userId].add(userId)
        if len(self.followMap[userId]) >= 10:
            oldestTweetsHeap = []
            for followeeId in self.followMap[userId]:
                if followeeId in self.tweetMap:
                    index = len(self.tweetMap[followeeId]) - 1

                    count, tweetId = self.tweetMap[followeeId][index]
                    heapq.heappush(oldestTweetsHeap, [-count, tweetId, followeeId, index-1])

                    if len(oldestTweetsHeap) > 10:
                        heapq.heappop(oldestTweetsHeap)
                
            while oldestTweetsHeap:
                count, tweetId, followeeId, index = heapq.heappop(oldestTweetsHeap)
                heapq.heappush(latestTweetHeap, [-count, tweetId, followeeId, index])

        else:
            for followeeId in self.followMap[userId]:
                if followeeId in self.tweetMap:
                    index = len(self.tweetMap[followeeId]) - 1
                    count, tweetId = self.tweetMap[followeeId][index]
                    heapq.heappush(latestTweetHeap, [count, tweetId, followeeId, index-1])

        while latestTweetHeap and len(res)<10:
            count, tweetId, followeeId, index = heapq.heappop(latestTweetHeap)

            res.append(tweetId)

            if index >=0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(latestTweetHeap, [count, tweetId, followeeId, index-1])
            
        return res
            

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId) 

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)


