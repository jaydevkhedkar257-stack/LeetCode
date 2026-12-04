class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        val = sorted(intervals)
        i = 0

        while i < len(val)-1:
            if val[i][0] <= val[i+1][1] and val[i][1] >= val[i+1][0]:
                max_lim = max(val[i][1],val[i+1][1])
                min_lim = min(val[i][0],val[i+1][0])
                val.pop(i)
                val.pop(i)
                val.insert(i,[min_lim,max_lim])
                i -= 1
            i += 1

        return val