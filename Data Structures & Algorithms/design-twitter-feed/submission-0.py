class Twitter:

    def __init__(self):
        self.time = 0
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.time, tweetId))
        self.time += 1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        users = self.followMap[userId] | {userId}

        for uid in users:
            tweets = self.tweetMap[uid]

            if tweets:
                index = len(tweets) - 1
                time, tweetId = tweets[index]

                heapq.heappush(
                    maxHeap,
                    (-time, tweetId, uid, index)
                )
        
        while maxHeap and len(res) < 10:
            negTime, tweetId, uid, index = heapq.heappop(maxHeap)
            res.append(tweetId)

            if index > 0:
                index -= 1
                time, tweetId = self.tweetMap[uid][index]

                heapq.heappush(
                    maxHeap,
                    (-time, tweetId, uid, index)
                )
        
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:

        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:

        self.followMap[followerId].discard(followeeId)
