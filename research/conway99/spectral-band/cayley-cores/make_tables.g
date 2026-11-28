# In a directory with a tables/ subdirectory, run gap -A -q make_tables.g.
for n in [90..100] do
    for k in [1..NumberSmallGroups(n)] do
        gp := SmallGroup(n,k);
        elts := Elements(gp);
        name := Concatenation("tables/",String(n),"-",String(k),".bin");
        stream := OutputTextFile(name,false);
        for a in elts do
            for b in elts do
                WriteByte(stream,PositionSorted(elts,a*b)-1);
            od;
        od;
        CloseStream(stream);
    od;
od;
QUIT;
