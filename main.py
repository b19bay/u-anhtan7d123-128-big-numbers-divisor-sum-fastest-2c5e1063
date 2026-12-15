import os
from math import gcd,isqrt
B=[2,3,5,7,11,13,17,19,23,29,31,37]
def P(n):
 for p in B:
  if n%p<1:return n==p
 d=n-1;s=0
 while d%2<1:d//=2;s+=1
 for a in B:
  x=pow(a,d,n)
  if x>1 and x<n-1:
   for _ in range(s-1):
    x=x*x%n
    if x==n-1:break
   else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  y=x=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g<2:
    z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=1
def S(n):
 t=[n];f=[]
 while t:
  m=t.pop()
  if m>1:
   if P(m):f.append(m)
   elif (r:=isqrt(m))*r==m:t+=r,r
   else:d=R(m);t+=d,m//d
 f.sort();r=1;i=0
 while i<len(f):
  j=i
  while j<len(f) and f[j]==f[i]:j+=1
  p=f[i];r*=(p**(j-i+1)-1)//(p-1);i=j
 return r
E=os.getenv;i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(i) if x.endswith('.in')][0]
a=open(i+'/'+f).read().split()
c={};w=[]
for x in map(int,a[1:1+int(a[0])]):
 if x not in c:c[x]=S(x)
 w.append(str(c[x]))
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(w)+'\n')
