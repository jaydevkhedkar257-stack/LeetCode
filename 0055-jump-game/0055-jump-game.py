class Solution:
    def canJump(self, nums: list[int]) -> bool:
        if len(nums) < 2:
            return True

        def isReachable(indx):
            if indx == 0:
                return 0
            reach = -1
            for i in range(indx-1, -1, -1):
                pathSum = indx - i
                if nums[i] >= pathSum:
                    reach = i
            return reach
        
        q = isReachable(len(nums)-1)
        
        while q != -1:
            q = isReachable(q)
            if q == 0:
                return True
        return False
            


        