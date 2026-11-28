"""Arithmetic necessary conditions for four nonzero classes in a triangle-sum labeling mod 5."""
from collections import Counter
from itertools import combinations

def psd2(a,b,c):
 return a>=0 and c>=0 and a*c>=b*b
def bounds(s):
 z=99-s;surv=[]
 for a in range(0,s//2+1):
  b=s-a
  if (a-b)%5:continue   # modulo-five self-orthogonality
  for t in range((3*s+4)//5,s*(s-36)//27+1):
   for u in range(t+1):
    v=t-u
    if (7*a-2*u-v)%2 or (7*b-2*v-u)%2:continue
    e=(7*a-2*u-v)//2;o=(7*b-2*v-u)//2
    if min(e,o)<0 or e+o>7*z or (7*z-e-o)%3:continue
    # Odd Fourier modes: do F+3A variational projection; sacrifice any nonzero mean to relax.
    if not psd2(4*a+2*u-2*e,2*(u-v),4*b+2*v-2*o):continue
    # Compress lower and upper semidefinite matrices to the two nonzero orbit indicators;
    # both send the all-ones vector to zero after centering.
    aa,bb,ab=2*u+2*e,2*v+2*o,2*t
    if not psd2(11*(4*a+aa)-2*a*a,11*ab-2*a*b,11*(4*b+bb)-2*b*b):continue
    if not psd2(9*(3*a-aa)+a*a,a*b-9*ab,9*(3*b-bb)+b*b):continue
    surv.append((a,b,u,v,e,o))
 return surv
def psd(M):
 m=[r[:] for r in M];prev=1
 for i in range(len(m)):
  p=m[i][i]
  if p<0:return False
  if not p:
   if any(m[i][i+1:]):return False
   continue
  for j in range(i+1,len(m)):
   for k in range(j,len(m)):
    v=m[j][k]*p-m[i][j]*m[i][k]
    assert v%prev==0
    m[j][k]=m[k][j]=v//prev
  prev=p
 return True

def full(s):
 for a,b,u,v,e,o in bounds(s):
  for x in range(u+1):
   for y in range(v+1):
    t=[x,y,u-x,v-y]
    if x<u-x or x==u-x and y<v-y:continue
    q=[e,o,e,o]; nn=[2*t[i]+t[(i-1)%4]+q[i] for i in range(4)]
    if any(n%7 for n in nn):continue
    ns=[n//7 for n in nn]+[99-s]
    if a==b and tuple(t)!=max(tuple(t[i:]+t[:i]) for i in range(4)):continue
    Q=[[0]*5 for _ in range(5)]
    for i in range(4):
     Q[i][i]=2*t[i];Q[i][(i+1)%4]=Q[(i+1)%4][i]=2*t[i];Q[i][(i+2)%4]=q[i];Q[4][i]=Q[i][4]=q[i]
    Q[4][4]=14*(99-s)-2*(e+o)
    if not psd([[11*(4*(i==j)*ns[i]+Q[i][j])-2*ns[i]*ns[j] for j in range(4)]for i in range(4)]):continue
    if not psd([[9*(3*(i==j)*ns[i]-Q[i][j])+ns[i]*ns[j] for j in range(4)]for i in range(4)]):continue
    yield ns,t,q,Q
