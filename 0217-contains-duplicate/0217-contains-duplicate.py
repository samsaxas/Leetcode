class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # seen = {}
        # count = 0

        # for i in nums:
        #     if i not in seen:
        #         seen[i] = 1
        #     else:
        #         count += 1
        #         seen[i] = count
        # if any(v > 1 for v in seen.values()):
        #     return True
        # else:
        #     return False

        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False