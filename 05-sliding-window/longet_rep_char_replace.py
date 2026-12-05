'''
Problem: Longest Repeating Character Replacement
LeetCode: #424
Difficulty: Medium
Pattern: Sliding Window
Status: Solution
Date: 2026-12-05
'''

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d={}
        left=0
        right=0
        win_len=right-left+1
        ans=-1
        while right<len(s):
            d[s[right]]=d.get(s[right],0)+1
            win_len=right-left+1
            mxf=max(d.values())
            rep=win_len-mxf
            if rep>k:
                d[s[left]]-=1
                left+=1
                win_len=right-left+1
                rep=win_len-mxf

            ans=max(ans,win_len)
            right+=1
        return ans