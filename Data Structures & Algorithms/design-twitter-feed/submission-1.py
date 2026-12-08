class Twitter:

    def __init__(self):
        self.time = 0
        self.tweetMap = defaultdict(list)
        # 2: [(0, 101), (2, 103)]
        self.followMap = defaultdict(set)
        # 1: {2, 3}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.time, tweetId))
        self.time += 1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        users = self.followMap[userId] | {userId}
        # 建立一個新的set, 找出我追蹤的所有人，再加上我自己。

        # Step 1: 每個人先提供最新的一篇
        for uid in users:
            tweets = self.tweetMap[uid]

            if tweets:
                index = len(tweets) - 1
                time, tweetId = tweets[index]

                heapq.heappush(
                    maxHeap,
                    (-time, tweetId, uid, index)
                )
        
        # Step 2: 取出所有候選中最新的 Tweet
        while maxHeap and len(res) < 10:
            negTime, tweetId, uid, index = heapq.heappop(maxHeap)

            # Step 3: 加入 News Feed
            res.append(tweetId)

            # Step 4: 補上同一個人的上一篇(因為有可能同一個人的上一篇比其他人的時間還要新)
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
