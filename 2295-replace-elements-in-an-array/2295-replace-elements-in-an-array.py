class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i

        return nums