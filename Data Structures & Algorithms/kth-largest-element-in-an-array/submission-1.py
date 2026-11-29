import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # naive approach would be to sort first and then take the kth largest
        # duplicates included
        heap = []

        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0] # the root ends up being the smallest of the top k, which is exactly the kth largest



