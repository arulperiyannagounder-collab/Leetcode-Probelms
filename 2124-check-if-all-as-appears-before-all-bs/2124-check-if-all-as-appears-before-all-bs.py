class Solution:
    def checkString(self, s: str) -> bool:
        b=0
        for i in s:
            if i=='b':
                b=1
            if i=='a' and b:
                return False
        return True