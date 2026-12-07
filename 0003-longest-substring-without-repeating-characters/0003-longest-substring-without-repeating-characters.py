class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a=[]
        st,end,out=0,0,0
        for i in s:

            while i in a:
               a.pop(0)
            a.append(i)
            out=max(out,len(a))
        return out