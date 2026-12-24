class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dup=set(nums)
        length=0
        
        for num in nums:
            if num-1 not in dup:
                longest=0
                while num + longest in dup:
                    longest+=1
                length=max(longest,length)
        return length