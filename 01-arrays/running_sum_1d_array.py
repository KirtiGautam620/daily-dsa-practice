'''
# Problem: Running Sum of 1d Array
# LeetCode: #1480
# Difficulty: Easy
# Pattern: Array
# Status: Independent
# Date: 2026-12-29
# '''

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        pref=[0]*len(nums)
        pref[0]=nums[0]
        for i in range(1,len(nums)):
            pref[i]=pref[i-1]+nums[i]
        return pref