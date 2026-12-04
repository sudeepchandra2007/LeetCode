class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        for i in range(0,len(haystack)-len(needle)+1):
            if haystack[i]==needle[0]:
                y=1
                for j in range(0,len(needle)):
                    if haystack[i+j]!=needle[j]:
                        y=0
                        break
                if y==1:
                    return i
        return -1