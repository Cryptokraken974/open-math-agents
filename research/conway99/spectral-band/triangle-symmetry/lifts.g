SizeScreen([2048,100]);;
out:="lifted_actions.txt";; PrintTo(out,"");
act:=function(p,g) return [p[1]^g,OnSets(p[2],g)];end;;
CountLifts:=function(id)
local G,H,O,b,Horb,ii,bs,B,L,seen,co,A,p,gs,nseen,j;
G:=TransitiveGroup(20,id); if Size(G) mod 60 <> 0 then return 0; fi;
H:=Stabilizer(G,1);
seen:=[];
for O in Orbits(H,[2..20]) do
 if Length(O) mod 3<>0 then continue;fi;
 O:=SortedList(O);
 Horb:=Action(H,O,OnPoints);
 if Length(O)=3 then bs:=[[1]];else
 bs:=Filtered(AllBlocks(Horb),b->Length(b)=Length(O)/3);
 fi;
 for ii in bs do
   B:=Set(List(ii,j->O[j])); L:=Stabilizer(H,B,OnSets);
   if Index(H,L)<>3 then Error("wrong block");fi;
   if ForAny(seen,K->IsConjugate(H,L,K)) then continue;fi;
   Add(seen,L);
   A:=Set(Orbit(G,[1,B],act));
   if Length(A)<>60 then Error("wrong decomposition");fi;
   gs:=GeneratorsOfGroup(G);AppendTo(out,id," ",Length(seen)," ",Length(gs),"\n");
   for p in gs do for j in A do AppendTo(out,PositionSorted(A,act(j,p))-1," ");od; AppendTo(out,"\n");od;
 od;
od;
return Length(seen);
end;;
s:=0;;for i in [1..1117] do s:=s+CountLifts(i); if i mod 50=0 then Print(i," ",s,"\n");fi;od;Print("done ",s,"\n");QUIT;
