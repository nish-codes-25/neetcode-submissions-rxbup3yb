class TimeMap:

    def __init__(self):
        self.timeStampMap = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeStampMap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timeStampMap:
            return ""

        timestamps = self.timeStampMap[key]
        l, r = 0, len(timestamps)-1
        res = ""
        while l <= r:
            mid = (l+r)//2
            if timestamps[mid][0] > timestamp:
                r = mid - 1
            else:
                res = timestamps[mid][1]
                l = mid + 1
        return res