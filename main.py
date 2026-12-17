import math
A=[]
for i in range(2,99):
 if all(i%j for j in A):A+=[i]
def F(n):
 if n<2:return[]
 for p in A:
  if n%p<1:return[p]+F(n//p)
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 for a in A[:12]:
  x=pow(a,d,n)
  if x-1:
   for r in range(s):
    if x==n-1:break
    x=x*x%n
   else:break
 else:return[n]
 for c in range(99):
  y=r=g=1
  while g<2:
   x=y
   for i in range(r):y=(y*y+c)%n
   for i in range(r):
    y=(y*y+c)%n;g=math.gcd(x-y,n)
    if g-1:break
   r*=2
  if g<n:break
 return F(g)+F(n//g)
def S(n):
 d={}
 for p in F(n):d[p]=d.get(p,0)+1
 s=1
 for p in d:s*=(p**-~d[p]-1)//(p-1)
 return s
O=open
from os import*
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
f,=listdir()
O(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write('\n'.join(map(str,map(S,map(int,[*O(f)][1:])))))