"""Exact finite control for the prime-run obstruction."""
from math import isqrt
bound=409600
max_depth=30
limit=(2*max_depth+2)*bound
prime=bytearray(b'\x01')*(limit+1)
prime[:2]=b'\x00\x00'
for p in range(2,isqrt(limit)+1):
    if prime[p]:
        start=p*p
        prime[start::p]=b'\x00'*((limit-start)//p+1)
best=(0,0)
for n in range(400,bound+1):
    k=0
    while k<max_depth and prime[(2*k+2)*n-(k*k+3*k+1)]:
        k+=1
    assert k<max_depth
    if k>best[0]:best=(k,n)
k,n=best
print('max initial prime layers, least horizon:',k,n)
print('inputs incl. first composite:',[(2*i+2)*n-(i*i+3*i+1) for i in range(k+1)])
