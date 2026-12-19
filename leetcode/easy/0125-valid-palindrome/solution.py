class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.replace(",","").replace(":","").replace(" ","").replace("!","").replace("@","").replace(".","").replace("$","").replace("%","").replace("&","").replace("/","").replace("?","").replace("#","").replace("*","").replace("^","").replace("(","").replace(")","").replace("_","").replace("-","")
        s=s.lower()
        n=len(s)
        left=0
        right=n-1
        while left<right:
            if s[left]!=s[right]:
                return False
            left+=1
            right-=1
        return True