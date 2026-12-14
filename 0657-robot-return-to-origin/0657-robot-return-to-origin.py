class Solution:
    def judgeCircle(self, moves: str) -> bool:
        LR=0
        UD=0
        for i in moves:
            if i =="L":
                LR+=1
            elif i=="R":
                LR-=1
            elif i=="U":
                UD+=1
            elif i=="D":
                UD-=1
        return LR==0 and UD==0