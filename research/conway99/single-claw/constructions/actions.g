WriteAction:=function(file, desc, k)
  local perms,p;
  perms:=GeneratorsOfGroup(k);
  AppendTo(file,desc," ",Length(perms),"\n");
  for p in perms do AppendTo(file, JoinStringsWithSeparator(List([1..84],i->String(i^p-1))," "),"\n");od;
end;;
fname:="actions.txt";;
SizeScreen([65535,200]);; PrintTo(fname,"");
for g in AllPrimitiveGroups(DegreeOperation,84) do WriteAction(fname,Concatenation("primitive.",String(PrimitiveIdentification(g))),g);od;
for n in [168,252,336,420,588,672] do
 for j in [1..NumberSmallGroups(n)] do
  g:=SmallGroup(n,j);
  if n/84 in [2,3,5,7] then
    p:=n/84;
    reps:=Filtered(List(ConjugacyClasses(g),Representative),x->Order(x)=p);
    ss:=[];for x in reps do h:=Group([x]);if ForAll(ss,y->not IsConjugate(g,y,h)) then Add(ss,h);fi;od;
  else
    pp:=SylowSubgroup(g,2);
    ss:=[];for cl in ConjugacyClassesSubgroups(pp) do h:=Representative(cl);
      if Size(h)=n/84 and ForAll(ss,y->not IsConjugate(g,y,h)) then Add(ss,h);fi;
    od;
  fi;
  for idx in [1..Length(ss)] do h:=ss[idx];if Size(Core(g,h))=1 then
    a:=Action(g,RightCosets(g,h),OnRight);WriteAction(fname,Concatenation(String(n),".",String(j),".",String(idx)),a);
  fi;od;
 od;
 Print("Done ",n,"\n");
od;
QUIT;
