class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        if digits[len(digits)-1]!=9:
            digits[len(digits)-1]+=1
            return digits
        for i in range(0,len(digits)):
            if digits[len(digits)-i-1]==9:
                digits[len(digits)-i-1]=0
            else:
                digits[len(digits)-i-1]+=1
                return digits
        digits.insert(0, 1)
        return digits