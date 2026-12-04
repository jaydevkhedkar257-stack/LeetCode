class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        val = sorted(intervals)
        i = 0
        # print(val)
        res = []
        while i < len(val):
            if not res:
                res.append(val[i])
            elif res[-1][0] <= val[i][1] and res[-1][1] >= val[i][0]:
                # print(res,"\t", res[-1], val[i])
                min_lim = min(res[-1][0], val[i][0])
                max_lim = max(res[-1][1], val[i][1])
                res[-1][0] = min_lim
                res[-1][1] = max_lim
            else:
                res.append(val[i])
            i += 1
        
        return res