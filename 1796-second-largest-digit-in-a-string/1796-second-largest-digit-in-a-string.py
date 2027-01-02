class Solution:
    def secondHighest(self, s: str) -> int:
        arr = set()
        for i in s:
            if ord(i) >= ord("a") and ord(i) <= ord("z"):
                continue
            else:
                arr.add(int(i))
        if arr:
            arr.remove(max(arr))
        return max(arr) if arr else -1
