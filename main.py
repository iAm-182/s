import math,os
P=[]
for i in range(2,99):
 if all(i%p for p in P):P+=i,
def m(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P[:12]:
  x=pow(a,d,n)
  if x!=1:
   for _ in range(s):
    if x==n-1:break
    x=x*x%n
   else:return 0
 return 1
def t(n):
 c=0
 while 1:
  c+=1;y=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for k in range(0,r,64):
    s=y
    for _ in range(min(64,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g>1:break
   r+=r
  if g==n:
   g=1
   while g<2:s=(s*s+c)%n;g=math.gcd(x-s,n)
  if g<n:return g
def f(n,l):
 r=math.isqrt(n)
 if r*r==n:
  f(r,l);f(r,l)
 elif m(n):l+=n,
 else:d=t(n);f(d,l);f(n//d,l)
def s(n):
 l=[]
 for p in P:
  while n%p<1:n//=p;l+=p,
 if n>1:f(n,l)
 s=1
 for p in set(l):s*=sum(p**i for i in range(l.count(p)+1))
 return s
e=os.environ.get;a=e('MAKEFUN_INPUT_DIR','/input');b=e('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(a)[0]
d=[*map(int,open(a+'/'+n).read().split()[1:])]
u={x:s(x)for x in set(d)}
open(b+'/'+n[:-2]+'out','w').write('\n'.join(str(u[x])for x in d))
