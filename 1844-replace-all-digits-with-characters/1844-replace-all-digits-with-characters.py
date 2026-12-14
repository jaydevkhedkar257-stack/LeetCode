class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            if i % 2 != 0:
                shift_count = int(s[i])
                shift_chr = s[i-1]
                res += chr(ord(shift_chr)+shift_count)
            else:
                res += s[i]
        
        return res
