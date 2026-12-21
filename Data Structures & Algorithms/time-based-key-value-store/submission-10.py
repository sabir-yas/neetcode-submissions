class TimeMap:

    def __init__(self):
        self.store = {} # key= string, value=[list of [value, timestamp]]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        
        res = ""

        if key not in self.store:
            return ""

        key_list = self.store[key]

        l, r = 0, len(key_list)-1

        while l <=r:
            mid = (l+r)//2
            if key_list[mid][1]== timestamp:
                return key_list[mid][0]
            
            elif key_list[mid][1] < timestamp:
                res = key_list[mid][0]
                l = mid + 1
        
            elif key_list[mid][1] > timestamp:
                r = mid-1
        
        return res
            

        
