class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        number_conversion = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000
        }
        
        total = 0
        prev_value = 0

        for char in reversed(s):
            value = number_conversion[char]

            if value < prev_value:
                total -= value
            else:
                total += value

            prev_value = value

        print(total)


solution = Solution()
solution.romanToInt('MIV')