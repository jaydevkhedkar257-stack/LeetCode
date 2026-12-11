class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        res = []
        i = 0

        def isThere(indx, limit):
            for k in range(len(s)-1,limit,-1):
                if s[k] == s[indx]:
                    return k
            return indx
        
        # seen = set()
        while i < len(s):
            start = i
            end = isThere(i, start)
            # seen.add(i)
            j = i+1
            while j < end:
                # if s[j] in seen:
                #     j += 1
                #     continue
                # seen.add(j)
                new_end = isThere(j, end)
                if new_end != j:
                    end = new_end
                j += 1
            res.append(end-start+1)
            i = end + 1
        
        return res