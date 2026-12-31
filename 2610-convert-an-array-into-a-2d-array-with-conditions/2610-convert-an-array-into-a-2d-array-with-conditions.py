class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        sample = nums.copy()
        res = []
        while sample:
            new_sample = []
            row = set()
            temp = []
            for num in sample:
                if num in row:
                    new_sample.append(num)
                    continue
                else:
                    row.add(num)
                    temp.append(num)
            res.append(temp)
            sample = new_sample
        return res