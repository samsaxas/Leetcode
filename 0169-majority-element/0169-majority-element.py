class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        n = len(nums)

        # for i in nums:
        #     if i not in freq:
        #         freq[i] = 1
        #     else:
        #         freq[i] += 1
        # for k, v in freq.items():
        #     if v > n//2:
        #         return k
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for num in freq:
            if freq[num] > len(nums) // 2:
                return num