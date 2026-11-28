for k in [1..NumberSmallGroups(40)] do
 g:=SmallGroup(40,k);; es:=Elements(g);;
 for a in GeneratorsOfGroup(AutomorphismGroup(g)) do
  Print(k);for x in es do Print(" ",PositionSorted(es,Image(a,x))-1);od;Print("\n");
 od;
od;
QUIT;
