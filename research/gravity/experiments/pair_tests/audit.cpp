// Independent exhaustive check of all two-input Boolean combinations.
#include <cstdint>
#include <iostream>
#include <algorithm>
using U = std::uint64_t;
U tests[11];
int size_of(U s){return __builtin_popcountll(s);}
bool fits(U s,int h){
    int n=size_of(s);
    if(n<2)return true;
    if(n>(1<<h))return false;
    U options[11];
    int best=0,count=0;
    for(U t:tests){
        U a=s&t;
        if(size_of(a)*2<n)a=s^a;
        int score=n-size_of(a);
        if(score>best){best=score;count=0;}
        if(score==best)options[count++]=a;
    }
    if(!best)return false;
    for(int i=0;i<count;i++){
        U a=options[i];
        if(!fits(a,h-1)||!fits(s^a,h-1))return false;
    }
    return true;
}
int main(){
    int rows[2][8]={{0,1,2,4,8,17,18,20},{0,1,2,4,8,17,18,28}};
    for(int x=0;x<2;x++)for(int y=0;y<2;y++){
        std::fill(tests,tests+11,0);
        for(int i=0;i<64;i++)for(int k=0;k<5;k++){
            if(rows[x][i/8]&(1<<k))tests[k]|=U(1)<<i;
            if(rows[y][i%8]&(1<<k))tests[k+5]|=U(1)<<i;
        }
        tests[10]=0x6f23236fdc6f2323ULL;
        if(!fits(~U(0),7)||fits(~U(0),6))return 1;
        int hits2=0;
        for(int g=1;g<128;g++)for(int a=0;a<128;a++)for(int b=0;b<256;b++)if(a!=b){
            U q=0;
            for(int i=0;i<8;i++)q=(q<<8)|((g>>i&1)?a:b);
            tests[10]=q;
            if(fits(~U(0),7))hits2++;
        }
        std::cout<<char(65+x)<<char(65+y)<<" two rows "<<hits2<<std::endl;
        for(int parity=0;parity<=1;parity++){
            int hits=0,total=0;
            int end=parity?128:255;
            for(int a=1;a<end;a++)for(int b=1;b<end;b++){
                U r=0,c=0;
                for(int i=0;i<8;i++){
                    r=(r<<8)|((a>>i&1)?255:0);
                    c=(c<<8)|b;
                }
                tests[10]=parity?(r^c):(r&c);
                total++;
                if(fits(~U(0),7)){
                    if(!hits)std::cout<<"First "<<std::hex<<tests[10]<<std::dec<<"\n";
                    hits++;
                }
            }
            std::cout<<char('A'+x)<<char('A'+y)<<(parity?" XOR ":" AND ")<<hits<<"/"<<total<<std::endl;
        }
    }
}
