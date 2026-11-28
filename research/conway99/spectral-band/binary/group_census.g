SizeScreen([160,100]);;
base:=Group((1,2),(1,3,5,7,9,11,13)(2,4,6,8,10,12,14),(1,3)(2,4));;
edges:=Filtered(Combinations([1..14],2), e->QuoInt(e[1]-1,2)<>QuoInt(e[2]-1,2));;
set:=[];;todo:=[base];; small:=[];;
while Length(todo)>0 do
 g:=Remove(todo);;
 if not ForAny(set,h->Size(h)=Size(g) and IsConjugate(base,g,h)) then
  Add(set,g);Print("node ",Length(set)," ",Size(g)," totalQueued ",Length(todo),"\n");
  ms:=Filtered(MaximalSubgroupClassReps(g),h->Size(h) mod 84=0 and Length(Orbit(h,edges[1],OnSets))=84);
  if IsEmpty(ms) then Add(small,g);fi; Append(todo,ms);
 fi;
od;
PrintTo("minimal-groups.txt",List(small,g->List(GeneratorsOfGroup(g),s->List([1..14],x->x^s))),"\n");
Print("minimal ",List(small,Size),"\n");
QUIT;
