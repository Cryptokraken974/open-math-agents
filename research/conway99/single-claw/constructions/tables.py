from pathlib import Path
for label,m,h,t in [('cyclic',21,2,1),('D14xC3',21,2,13),('S3xC7',21,2,8),('D42',21,2,20),('F21xC2',7,6,2),('F42',7,6,3)]:
 def mul(x,y):return (x%m+pow(t,x//m,m)*(y%m))%m+m*((x//m+y//m)%h)
 assert all(mul(i,0)==mul(0,i)==i for i in range(42))
 assert all(mul(mul(i,j),k)==mul(i,mul(j,k)) for i in range(42) for j in range(42) for k in range(42))
 Path(label+'.bin').write_bytes(bytes(mul(i,j) for i in range(42) for j in range(42)))
