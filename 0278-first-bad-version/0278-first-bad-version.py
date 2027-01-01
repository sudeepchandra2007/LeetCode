# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        def binary_search(left, right):

            if left == right:
                return left

            mid = (left + right) // 2

            if isBadVersion(mid):
                return binary_search(left, mid)
            else:
                return binary_search(mid + 1, right)

        return binary_search(1, n)