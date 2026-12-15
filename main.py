import os,math
P=[]
for i in range(2,1000):
 if all(i%p for p in P):P+=i,
def M(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P[:12]:
  x=pow(a,d,n)
  if x!=1:
   for _ in range(s):
    if x==n-1:break
    x=x*x%n
   else:return 0
 return 1
def R(n):
 c=0
 while 1:
  c+=1;y=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for k in range(0,r,128):
    s=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g>1:break
   r+=r
  if g==n:
   g=1
   while g<2:s=(s*s+c)%n;g=math.gcd(x-s,n)
  if g<n:return g
def F(n,L):
 r=math.isqrt(n)
 if r*r==n:
  k=len(L);F(r,L);L+=L[k:]
 elif M(n):L+=n,
 else:d=R(n);F(d,L);F(n//d,L)
def S(n):
 L=[]
 for p in P:
  while n%p<1:n//=p;L+=p,
 if n>1:F(n,L)
 s=1
 for p in set(L):s*=(p**(L.count(p)+1)-1)//(p-1)
 return s
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
d=[*map(int,open(I+'/'+n).read().split()[1:])]
u={x:S(x)for x in set(d)}
open(O+'/'+n[:-2]+'out','w').write('\n'.join(str(u[x])for x in d))
