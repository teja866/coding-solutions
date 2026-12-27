class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        for i in range(t):
            if x==100:
                break
            if x<70:
                if t>=fastRate:
                    x+=1
                    t-=fastRate
            if x>=70:
                if t>=slowRate:
                    x+=1
                    t-=slowRate

        return x
            
            