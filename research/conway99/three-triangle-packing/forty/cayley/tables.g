for k in [1..NumberSmallGroups(40)] do
 g:=SmallGroup(40,k);; es:=Elements(g);;
 if not IsOne(es[1]) then Error("ordering"); fi;
 s:=OutputTextFile(Concatenation("tables/",String(k),".bin"),false);;
 for a in es do for b in es do WriteByte(s,PositionSorted(es,a*b)-1); od; od;
 CloseStream(s);
od;
QUIT;
