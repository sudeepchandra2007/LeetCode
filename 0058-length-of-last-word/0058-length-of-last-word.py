class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        w=s.split()
        return len(w[len(w)-1])
        