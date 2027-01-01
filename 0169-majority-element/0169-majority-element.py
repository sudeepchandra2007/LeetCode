class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s= sorted(nums)
        return s[len(s)/2]
        