class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """

        number = x
        my_string = str(number)
        reversed_string = my_string[::-1]
        if my_string == reversed_string:
            print(True)
        else:
            print(False)

solution = Solution()
solution.isPalindrome()