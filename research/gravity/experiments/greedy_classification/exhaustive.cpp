// Independent enumeration of every 8-row subset of the 5-cube containing 0.
// All equivalence classes have a representative containing 0 by column flips.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
using namespace std;
array<int,8> r{};
uint64_t checked=0, candidate=0, strict=0;
ofstream file("independent_witnesses.csv");
int pop(unsigned x){return __builtin_popcount(x);}
bool can_solve(unsigned s,int d,const array<unsigned,5>& q){
    if(pop(s)<=1)return true;
    if(d==0 || pop(s)>(1<<d))return false;
    for(unsigned test:q){
        unsigned a=test&s,b=s^a;
        if(a && b && can_solve(a,d-1,q) && can_solve(b,d-1,q))return true;
    }
    return false;
}
void check(){
    ++checked;
    array<unsigned,5> q{};
    int maxsmall=0;
    for(int j=0;j<5;++j){
        for(int i=0;i<8;++i)if((r[i]>>j)&1)q[j]|=1u<<i;
        int k=pop(q[j]);maxsmall=max(maxsmall,min(k,8-k));
    }
    if(maxsmall!=3)return;
    // For a 3/5 root, a 2/3 split in its 5-side gives depth at most 4.
    for(auto query:q){
        if(pop(query)!=3 && pop(query)!=5)continue;
        unsigned big=pop(query)==5?query:255^query;
        for(auto x:q){
            int k=pop(x&big);
            if(k==2||k==3)return;
        }
    }
    ++candidate;
    // All greedy paths require 5, and no 4/4 root. Strict iff O<=4.
    if(!can_solve(255,4,q))return;
    ++strict;
    for(int i=0;i<8;++i)file<<r[i]<<(i==7?'\n':',');
}
void gen(int k,int start){
    if(k==8){check();return;}
    for(int i=start;i<=32-(8-k);++i){r[k]=i;gen(k+1,i+1);}
}
int main(){
    file<<"r0,r1,r2,r3,r4,r5,r6,r7\n";
    r[0]=0;gen(1,1);
    cout<<"checked "<<checked<<" candidate "<<candidate<<" strict "<<strict<<"\n";
    ofstream s("independent_summary.csv");
    s<<"checked,candidate,strict\n"<<checked<<","<<candidate<<","<<strict<<"\n";
}
