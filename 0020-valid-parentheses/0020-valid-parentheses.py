class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if len(s)%2==1:
            return False
        st=[]
        for i in range(0,len(s)):
            if s[i] in {"[","{","("}:
                st.append(s[i])
            elif len(st)==0:
                return False
            elif s[i]== "]" and st[-1]!="[":
                return False
            elif s[i]== "}" and st[-1]!="{":
                return False
            elif s[i]== ")" and st[-1]!="(":
                return False
            else:
                st.pop()
        if len(st)==0:
            return True
        return False