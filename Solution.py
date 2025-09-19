class Solution:
    def earliestTime(self, tasks):
        """
        :type tasks: List[List[int]]
        :rtype: int
        """
        return min(start + duration for start, duration in tasks)
