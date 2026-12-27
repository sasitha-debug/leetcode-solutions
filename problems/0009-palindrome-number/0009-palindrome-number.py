class Solution(object):
    def isPalindrome(self, x):
        og=x
        rev=0
        while x>0:
            digit = x%10
            rev=rev*10+digit
            x =x//10
        return og==rev