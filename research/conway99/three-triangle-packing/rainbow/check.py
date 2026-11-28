from itertools import product
cases=0
for t in product(range(3),repeat=3):
    for mono in (range(3) if len(set(t))==1 else (None,)):
        edge=lambda i,j: mono if mono is not None else t[3-i-j]
        mat=lambda c:[[int((t[i]==c) if i==j else (edge(i,j)==c)) for j in range(3)] for i in range(3)]
        a,b=mat(0),mat(1)
        K=[[sum(a[i][k]*b[k][j]-b[i][k]*a[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        orientation=K[0][1]
        assert abs(orientation)==int(len(set(t))==3)
        assert K[1][2]==K[2][0]==orientation
        assert all(K[i][j]==-K[j][i] for i in range(3) for j in range(3))
        cases+=1
print('Checked all',cases,'local triangle types and cyclic commutator orientations.')
