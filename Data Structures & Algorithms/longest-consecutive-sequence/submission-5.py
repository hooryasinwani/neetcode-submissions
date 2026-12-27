class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)
        for num in nums:
            if num-1 not in nums:
                length =1 
                current = num
                while current+1 in nums:
                    length +=1
                    current +=1
                longest = max(longest, length)
        return longest