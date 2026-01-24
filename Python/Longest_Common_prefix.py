class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefix = ""
        for char in zip(*strs):
            if len(set(char)) == 1:
                prefix += char[0]
            else:
                break
        print(prefix)


strs = ["dog","racecar","car"]

solution = Solution()

solution.longestCommonPrefix(strs)