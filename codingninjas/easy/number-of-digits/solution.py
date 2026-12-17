def LCM(x: int, y: int) -> int:
   # Write your code here.
   a=x
   b=y
   while a>0 and b>0:
      if a>b:
         a=a%b
      else:
         b=b%a 
   if a==0:
      gcd=b
   else:
      gcd=a 
   return (x*y)//gcd
   pass