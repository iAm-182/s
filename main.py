import math,os;P=37,2,3,5,7,11,13,17,19,23,29,31
def r(n):
 a=math.isqrt(n)
 if a*a==n:return r(a)+r(a)
 d=n-1;e=(d&-d).bit_length()-1;d>>=e
 for p in P:
  a=pow(p,d,n)
  if a-1:
   for _ in range(e):
    if a==n-1:break
    a=a*a%n
   else:break
 else:return [n]
 d=1
 while 1:
  c=32;p=a=1
  while a==1:
   e=p
   for _ in range(c):p=(p*p+d)%n
   for _ in range(c>>5):
    s=p
    for _ in range(32):p=(p*p+d)%n;a=a*(e-p)%n
    a=math.gcd(a,n)
    if a-1:break
   c+=c
  if a==n:a=1
  while a==1:s=(s*s+d)%n;a=math.gcd(e-s,n)
  if a-n:break
  d+=1
 return r(a)+r(n//a)
def s(n):
 d=[]
 for p in P:
  while not n%p:d+=p,;n//=p
 if n-1:d+=r(n)
 return math.prod(sum(p**e for e in range(1+d.count(p)))for p in set(d))
a=os.environ.get('MAKEFUN_INPUT_DIR','/input');p=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');n,=os.listdir(a);_,*d=map(int,open(a+'/'+n));e={p:str(s(p))for p in set(d)};open(p+'/'+n[:-2]+'out','w').write('\n'.join(map(e.get,d)))