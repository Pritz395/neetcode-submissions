class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        length=0
        dup=set(nums)

        for num in nums:
            if num-1 not in dup:
                longest=0
                while longest+num in dup:
                    longest+=1
                length=max(length,longest)
        return length