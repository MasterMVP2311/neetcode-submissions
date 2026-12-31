class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sm = 0
        nums.sort()
        lens = []
        if len(nums) != 0:
            prev = nums[0]
            sm += 1
        for i in nums:
            if i == prev+1:
                prev = i
                sm += 1
            elif i != prev+1 and i != prev:
                prev = i
                lens.append(sm)
                sm = 1
        lens.append(sm)
        return max(lens)