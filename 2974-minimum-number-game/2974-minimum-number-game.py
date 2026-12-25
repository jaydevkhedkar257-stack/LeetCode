class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        heapq.heapify(nums)
        arr = []
        while nums:
            A = heapq.heappop(nums)
            B = heapq.heappop(nums)
            arr.extend([B,A])
        return arr