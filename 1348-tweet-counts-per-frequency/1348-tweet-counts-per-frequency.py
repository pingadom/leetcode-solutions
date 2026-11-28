from bisect import bisect_left, bisect_right, insort
from collections import defaultdict

class TweetCounts:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.f = {"minute": 60, "hour": 3600, "day": 86400}

    def recordTweet(self, tweetName: str, time: int) -> None:
        insort(self.tweets[tweetName], time)

    def getTweetCountsPerFrequency(self, freq: str, tweetName: str,
                                   startTime: int, endTime: int) -> list[int]:
        res = []
        gap = self.f[freq]
        search = self.tweets[tweetName]

        for start in range(startTime, endTime + 1, gap):
            end = min(start + gap - 1, endTime)

            res.append(
                bisect_right(search, end) - bisect_left(search, start)
            )

        return res