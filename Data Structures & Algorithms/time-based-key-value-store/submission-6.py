class TimeMap:

    def __init__(self):
        self.mapi = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.mapi:
            self.mapi[key].append([value,timestamp])
        else:
            self.mapi[key] = [[value,timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        arr = self.mapi.get(key, [])
        l, r = 0, len(arr) - 1
        value = ""

        while l <= r:
            mid = (l + r) // 2
            if arr[mid][1] <= timestamp:
                value = arr[mid][0]   # valid candidate
                l = mid + 1           # look for a later one
            else:
                r = mid - 1

        return value

        
            
