class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        
        ctr = 0
        hashset = set()
        for i in range(len(nums)):
            for j in range(len(nums)):
                if abs(nums[i]-nums[j]) == k and (i, j) not in hashset:
                    hashset.add((j, i))
                    ctr += 1
        return ctr