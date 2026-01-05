class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        number_conversion = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000
        }
        s_numbers = str(s).upper()
        digit_holder = []
        for char in s_numbers:
            digit_holder.extend([char])

        digits = [number_conversion[key] for key in digit_holder]
        print(sum(digits))
        


solution = Solution()
solution.romanToInt('mciii')