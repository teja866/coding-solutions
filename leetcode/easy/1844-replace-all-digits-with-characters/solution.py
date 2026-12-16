class Solution:
    def replaceDigits(self, s: str) -> str:
        res=[]
        i=0
        while i<len(s):
            if s[i].isalpha():
                res.append(s[i])
            else:
                new_char=chr(ord(res[-1])+int(s[i]))
                res.append(new_char)
            i+=1
        return "".join(res)