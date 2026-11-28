for n in [84] do
 for k in [1..NumberSmallGroups(n)] do
  g:=SmallGroup(n,k);; elts:=Elements(g);; s:=OutputTextFile(Concatenation("tables/",String(n),"-",String(k),".bin"),false);;
  for a in elts do for b in elts do WriteByte(s,PositionSorted(elts,a*b)-1); od;od; CloseStream(s);
 od; 
od;
QUIT;
