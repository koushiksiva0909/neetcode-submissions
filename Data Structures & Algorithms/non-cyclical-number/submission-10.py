class Solution:
    def isHappy(self, n: int) -> bool:
            
            seen=set()
            while(n!=1):
                if n in seen:
                    return False
                else:
                    seen.add(n)
                z=n
                tot=0
                while(z>0):
                    x=z%10
                    tot = tot + (x*x)
                    z=z//10
                n=tot
            if n == 1:
                return True
            else :
                return False
        