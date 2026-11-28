"""Generate certified integer approximations to the character sums."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
scale=10**8
# A rational bracket for pi via Machin's formula and alternating series.
def atan_inv(d):
 u=sum(((-1)**k)*Q(1,(2*k+1)*d**(2*k+1)) for k in range(25))
 return u-Q(1,51*d**51),u
a,b=atan_inv(5);c,d=atan_inv(239);lo,hi=16*a-4*d,16*b-4*c
def twocos(h):
 h=min(h,84-h)
 if h==0:return 2*scale
 if h==42:return -2*scale
 # cos is decreasing on [0,pi]. Taylor error on this range is <= pi^40/40!.
 x,y=2*h*lo/84,2*h*hi/84
 def approx(z):return sum((-1)**k*z**(2*k)/factorial(2*k) for k in range(20))
 err=Q(22,7)**40/factorial(40)
 lower,upper=2*scale*(approx(y)-err),2*scale*(approx(x)+err)
 val=round((lower+upper)/2)
 assert lower>=val-1 and upper<=val+1
 return val
values=[twocos(i) for i in range(84)]
Path(__file__).with_name('characters.txt').write_text(' '.join(map(str,values)))
