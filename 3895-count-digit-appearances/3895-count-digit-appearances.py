class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        
        def isDigit(num):
            count_digit = 0
            while num:
                if digit == num%10:
                    count_digit += 1 
                num //= 10
            return count_digit
        
        total_count = 0
        for num in nums:
            total_count += isDigit(num)
        
        return total_count
