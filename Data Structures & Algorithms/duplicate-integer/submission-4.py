class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = False
        count = set()
        for num in nums:
            if num in count:
                result = True
            count.add(num)
        return result

