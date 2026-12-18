import math,os
P=37,2,3,5,7,11,13,17,19,23,29,31
def r(n):
 a=math.isqrt(n)
 if a*a==n:return r(a)+r(a)
 d=n-1;e=0
 while d%2<1:d//=2;e+=1
 for p in P:
  a=pow(p,d,n)
  if a-1:
   for _ in range(e):
    if a==n-1:break
    a=a*a%n
   else:break
 else:return[n]
 d=0
 while 1:
  d+=1;p=1;a=1;c=32
  while a==1:
   e=p
   for _ in range(c):p=(p*p+d)%n
   for _ in range(c//32):
    s=p
    for _ in range(32):p=(p*p+d)%n;a*=e-p
    a=math.gcd(a,n)
    if a-1:break
   c+=c
  if a-n:return r(a)+r(n//a)
  a=1
  while a==1:s=(s*s+d)%n;a=math.gcd(e-s,n)
  if a-n:return r(a)+r(n//a)
def s(n):
 e={}
 for p in P:
  while n%p<1:n//=p;e[p]=e.get(p,1)*p+1
 if n>1:
  for p in r(n):e[p]=e.get(p,1)*p+1
 return math.prod(e[p]for p in e)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');n,=os.listdir(I);_,*d=map(int,open(I+'/'+n).read().split());e={p:str(s(p))for p in d};open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write('\n'.join(e[p]for p in d))