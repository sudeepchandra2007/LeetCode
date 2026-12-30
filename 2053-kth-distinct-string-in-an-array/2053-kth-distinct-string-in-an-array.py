class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        ex=[]
        bx=[]
        for i in range(len(arr)):
            t=arr[i]
            if t in ex:
                ex.remove(t)
                bx.append(t)
            elif t not in bx:
                ex.append(t)
        if len(ex)<k:
            return ""
        return ex[k-1]
        