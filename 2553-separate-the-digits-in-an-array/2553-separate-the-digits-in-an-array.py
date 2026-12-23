class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        res = []
        for num in nums:
            temp = []
            while num:
                temp.append(num%10)
                num //= 10
            for val in temp[::-1]:
                res.append(val)
        return res