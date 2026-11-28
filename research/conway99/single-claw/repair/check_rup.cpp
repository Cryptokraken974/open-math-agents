// Validate an ordered LRAT proof consisting entirely of reverse-unit-propagation steps.
// The proof produced by the included regression case is of this form.
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
struct Clause { vector<int> lits; bool live=false; };
int main(int argc,char**argv){
 if(argc!=3) return 2;
 ifstream cnf(argv[1]),proof(argv[2]);
 string p,fmt;int n,m;
 if(!(cnf>>p>>fmt>>n>>m)||p!="p"||fmt!="cnf"||n<1||m<1) return 3;
 vector<Clause> clauses(1);
 auto valid=[n](int x){return x!=0&& x>=-n && x<=n;};
 for(int i=1;i<=m;i++){
  Clause c;c.live=true;int x;
  while(cnf>>x && x){if(!valid(x))return 4;c.lits.push_back(x);}
  if(!cnf)return 5;clauses.push_back(c);
 }
 string line;int steps=0;bool empty=false;
 vector<int> values(n+1),timestamps(n+1);
 while(getline(proof,line)){
  istringstream ss(line);int id;if(!(ss>>id))return 6;
  ss>>ws;
  if(ss.peek()=='d'){
   char op;ss>>op;int h;
   while(ss>>h && h){if(h<=0||h>=int(clauses.size()))return 7;clauses[h].live=false;}
   if(!ss)return 8; continue;
  }
  if(id!=int(clauses.size()))return 9;
  ++steps;Clause c;c.live=true;bool conflict=false;int l;
  auto val=[&](int v){return timestamps[v]==steps?values[v]:0;};
  auto assign=[&](int lit){
   int v=abs(lit),sgn=lit>0?1:-1;
   if(val(v)==-sgn){conflict=true;return;}
   timestamps[v]=steps;values[v]=sgn;
  };
  while(ss>>l && l){if(!valid(l))return 10;c.lits.push_back(l);assign(-l);}
  if(!ss)return 11;
  int hint;
  while(ss>>hint && hint){
   if(hint<1||hint>=id||!clauses[hint].live)return 12;
   if(conflict)continue;
   int unset=0,unit=0;bool satisfied=false;
   for(int x:clauses[hint].lits){
    int s=val(abs(x));
    if(s==(x>0?1:-1)){satisfied=true;break;}
    if(!s){++unset;unit=x;}
   }
   if(satisfied||unset>1)return 13;
   if(!unset)conflict=true;else assign(unit);
  }
  if(!ss||!conflict)return 14;
  if(c.lits.empty())empty=true;
  clauses.push_back(std::move(c));
 }
 if(!empty)return 15;
 cout<<"Verified empty clause by ordered unit propagation in "<<steps<<" steps.\n";
}
