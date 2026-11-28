WriteAction:=function(file, desc, k)
  local perms,p;
  perms:=GeneratorsOfGroup(k);
  AppendTo(file,desc," ",Length(perms),"\n");
  for p in perms do AppendTo(file, JoinStringsWithSeparator(List([1..84],i->String(i^p-1))," "),"\n");od;
end;;
fname:="actions504.txt";;
SizeScreen([65535,200]);; PrintTo(fname,"");

for n in [504] do
 for j in [1..NumberSmallGroups(n)] do
  g:=SmallGroup(n,j);
  ss:=[]; r3:=[];for cl in ConjugacyClasses(g) do x:=Representative(cl);
   if Order(x)=3 then h:=Group(x);if ForAll(r3,y->not IsConjugate(g,y,h)) then Add(r3,h);fi;fi;
  od;
  for z in r3 do u:=Normalizer(g,z);for v in ConjugacyClasses(u) do x:=Representative(v);
   if Order(x)=2 then h:=ClosureGroup(z,x);if Size(h)=6 and ForAll(ss,y->not IsConjugate(g,y,h)) then Add(ss,h);fi;fi;
  od;od;
  for idx in [1..Length(ss)] do h:=ss[idx];if Size(Core(g,h))=1 then
    a:=Action(g,RightCosets(g,h),OnRight);WriteAction(fname,Concatenation(String(n),".",String(j),".",String(idx)),a);
  fi;od;
 od;
 Print("Done ",n,"\n");
od;
QUIT;
