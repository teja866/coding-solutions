class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password)<8:
            return False

        lw,up,di,sp=0,0,0,0

        for i in range(len(password)):
            ch=ord(password[i])

            if ch>=97 and ch<=122:
                lw=1
            elif ch>=65 and ch<=90:
                up=1
            elif ch>=48 and ch<=57:
                di=1
            elif password[i] in "!@#$%^&*()-+":
                sp=1
            
            if i>0 and password[i]==password[i-1]:
                return False

        if lw==1 and up==1 and di==1 and sp==1:
            return True
        return False