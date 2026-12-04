import math
class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        if n==1:
            return 0
        for i in range(0,int(math.floor(n/2))):
            if s[i]==s[n-i-1]:
                return i
        if n%2==1:
            return n/2
        return -1      