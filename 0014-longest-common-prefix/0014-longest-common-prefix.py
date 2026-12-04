class Solution(object):
    def longestCommonPrefix(self, strs):
        if len(strs) == 0:
            return ""

        j = 0

        while j < len(strs[0]):
            cha = strs[0][j]

            for i in range(1, len(strs)):
                if j >= len(strs[i]):
                    return strs[0][:j]

                ch = strs[i][j]

                if cha != ch:
                    return strs[0][:j]

            j += 1

        return strs[0]