class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        dsum = 0
        esum = 0
        for num in nums:
            esum += num
            while num:
                dsum += num%10
                num //= 10
        return abs(dsum-esum)