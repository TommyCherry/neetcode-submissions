class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        self.data[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        entries = self.data.get(key, [])
        l, r = 0, len(entries) - 1
        ans = ""
        while l <= r:
            mid = (l + r) // 2
            v, t = entries[mid]

            if t > timestamp:
                r = mid - 1
            else:
                ans = v
                l = mid + 1
        
        return ans