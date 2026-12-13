class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res =list(s)
        for i in range(1,len(s),2):
            shift=int(s[i])
            res[i]=chr(ord(s[i-1])+shift)

        return "".join(res)