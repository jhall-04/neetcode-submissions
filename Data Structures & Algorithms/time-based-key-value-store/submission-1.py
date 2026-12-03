from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.key_ts = defaultdict(list)
        self.ts_value = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_ts[key].append(timestamp)
        self.ts_value[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        best_ts = float('-inf')
        ts = self.key_ts[key]
        l, r = 0, len(ts) - 1
        while l <= r:
            mid = l + (r - l) // 2
            if ts[mid] <= timestamp:
                best_ts = max(best_ts, ts[mid])
                l = mid + 1
            else:
                r = mid - 1
        return self.ts_value[key].get(best_ts, '')
        
