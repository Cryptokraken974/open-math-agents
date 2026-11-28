SizeScreen([8192,100]);
nm:=NrTransitiveGroups(22); Print("groups ",nm,"\n");
PrintTo("generators.txt","");
for i in [1..nm] do
 g:=TransitiveGroup(22,i);
 AppendTo("generators.txt",i," ",Size(g)," ",Length(GeneratorsOfGroup(g)),"\n");
 for s in GeneratorsOfGroup(g) do AppendTo("generators.txt",JoinStringsWithSeparator(List([1..22],x->String(x^s-1))," "),"\n");od;
od;
QUIT;
