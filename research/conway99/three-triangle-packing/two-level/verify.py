"""Integer checks accompanying the proof about square-opposition classes, stdlib only."""
from itertools import combinations_with_replacement
from math import comb

def possible_low_edges(maximum, size):
    output=[]
    h=99-size
    for f in range(comb(size,2)+1):
        if 2*f*9>size*(27+size): continue
        if (99*maximum-size)%14: continue
        if (maximum*h-14*size+2*f)%6:continue
        if ((maximum*maximum*h+(maximum-1)**2*size)+(99*maximum-size)//2-7*size+f)%7:continue
        par_high=maximum%2
        par_low=1-par_high
        # k_i^2=1 (mod 8) for odd degrees, k_i^2=2k_i (mod 8) for even degrees.
        # Sum low + outside degrees and their squares matches the first two SRG moments.
        expected=(size if par_low else 4*f)+(h if par_high else 2*(14*size-2*f))
        if (12*size-2*f+2*size**2-expected)%8:continue
        if 2*f<par_low*size or 14*size-2*f>h*maximum or 14*size-2*f<h*par_high:continue
        output.append(f)
    return output

def bounds(m):
    w=min(99,9*m)
    q=min(w,(6*w)//(98-w))
    return w,q

def compute():
    assert all(x*x%8==(1 if x%2 else 2*x%8) for x in range(15))
    for m in (3,4,5,6,7):
        for size in range(1,9*m+1):
            if (99*m-size)%14:continue
            print('m,w,permitted internal e',m,size,possible_low_edges(m,size))
    triples=[]
    for ms in combinations_with_replacement(range(4,11),3):
        total=sum(ms)
        if not 15<=total<=20:continue
        if 99*(total-14)>sum(sum(bounds(m)) for m in ms):continue
        triples.append(ms)
    print('surviving triples',triples)
    assert triples==[(4,4,7),(4,5,6),(5,5,5)]
    assert possible_low_edges(3,17)==[]
    assert [(w,x) for w in range(1,37) for x in possible_low_edges(4,w)]==[(18,33),(32,96)]
if __name__=='__main__':compute()

def enumerate_three_classes():
    profiles=[]
    for ms in combinations_with_replacement(range(4,8),3):
        if sum(ms)!=15:continue
        rows=[[ (w,f) for w in range(1,9*m+1) for f in possible_low_edges(m,w) if 2*f>=(m-1)*w ] for m in ms]
        from itertools import product
        for parts in product(*rows):
            if sum(x[0] for x in parts)!=99:continue
            if any(ms[i]==ms[i+1] and parts[i]>parts[i+1] for i in [0,1]):continue
            profiles.append((ms,parts))
    assert profiles==[
        ((4,4,7),((18,33),(18,33),(63,315))),
        ((4,4,7),((32,96),(32,96),(35,105))),
        ((5,5,5),((33,90),(33,90),(33,90))),
    ]
    print('part-size and internal-edge profiles',profiles)
    allmark=[]
    for m in range(4,8):
        for w in range(1,9*m+1):
            for f in possible_low_edges(m,w):
                if 693-14*w+f in possible_low_edges(15-m,99-w):
                    allmark.append((99*m-w)//2)
    assert sorted(allmark)==[182,189,231,238,315,329]
    print('Proper edge counts up to complement (using universal two-level theorem)',sorted(allmark))

if __name__=='__main__':enumerate_three_classes()
