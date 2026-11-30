"""Validate the predicted family by direct integer polynomial arithmetic."""
def multiply_geometric(p, n):
    out=[];s=0
    for j in range(len(p)+n-1):
        if j<len(p):s+=p[j]
        if j>=n:s-=p[j-n]
        out.append(s)
    return out
for length in range(1,81):
    p=[1];law=[]
    for m in range(19):
        k=(length-1)*m
        v=p[k]
        law.append((v&-v).bit_length()-1==k.bit_count())
        p=multiply_geometric(multiply_geometric(p,length),length)
    assert all(law)==(length.bit_count()==1)
    assert law[1]==(length.bit_count()==1)
print('Direct convolution passed: 80 lengths, exponents 0,2,...,36 (1520 central coefficients).')
