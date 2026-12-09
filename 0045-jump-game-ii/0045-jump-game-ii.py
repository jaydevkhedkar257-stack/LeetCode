class Solution:
    def jump(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        
        def isReachable(indx):
            for i in range(0, indx):
                path = indx - i
                if nums[i] >= path:
                    return i
            return -1
        
        q = isReachable(len(nums)-1)
        jumps = 1
        while q != 0:
            q = isReachable(q)
            jumps += 1
        
        return jumps
