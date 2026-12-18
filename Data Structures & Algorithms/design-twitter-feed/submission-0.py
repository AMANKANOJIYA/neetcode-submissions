import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.time = 0
        self.follows = defaultdict(set)   # userId -> set of followeeIds
        self.tweets = defaultdict(list)   # userId -> [(time, tweetId), ...]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []
        users = self.follows[userId] | {userId}   # include self, no duplicates

        for u in users:
            if self.tweets[u]:
                idx = len(self.tweets[u]) - 1      # latest tweet of u
                t, tid = self.tweets[u][idx]
                # negate time -> max-heap behavior
                heap.append((-t, tid, u, idx))
        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < 10:
            _, tid, u, idx = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:                            # push u's next older tweet
                t, tid2 = self.tweets[u][idx - 1]
                heapq.heappush(heap, (-t, tid2, u, idx - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)