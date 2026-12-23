#include <bits/stdc++.h>
using namespace std;
using u64 = unsigned long long;

struct Block { string id; u64 target=0, limit=1000000000000000000ULL; int c=0; vector<u64> rest; };

static inline void push_if(vector<u64>& v, u64 x, u64 lim){ if(x>0 && x<=lim) v.push_back(x); }
static inline void cands(u64 t, u64 a, u64 lim, vector<u64>& out){
    out.clear();
    push_if(out,(t>a? t-a:0),lim);
    if(t<=lim-a) out.push_back(t+a);
    if(a>t) out.push_back(a-t);
    if(a && t%a==0) out.push_back(t/a);
    if(t && a%t==0) out.push_back(a/t);
    if(a && t<=lim/a) out.push_back(t*a);
    sort(out.begin(),out.end()); out.erase(unique(out.begin(),out.end()),out.end());
}
int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: tail5_22 input [cap]\n");return 2;}
    double cap=argc>2?atof(argv[2]):60.0;
    ifstream fin(argv[1]); int n; fin>>n;
    for(int z=0;z<n;z++){
        Block B; int rs; fin>>B.id>>B.target>>B.limit>>B.c>>rs; B.rest.resize(rs); for(int i=0;i<rs;i++) fin>>B.rest[i];
        auto t0=chrono::steady_clock::now(); auto el=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
        vector<u64> R0=B.rest; sort(R0.begin(),R0.end()); R0.erase(unique(R0.begin(),R0.end()),R0.end());
        vector<u64> R1;
        for(size_t i=0;i<R0.size();i++) for(size_t j=i;j<R0.size();j++){
            u64 a=R0[i], b=R0[j];
            if(a<=B.limit-b) R1.push_back(a+b);
            if(b>a) R1.push_back(b-a);
            if(a==0||b<=B.limit/a) R1.push_back(a*b);
            if(b && a%b==0) R1.push_back(a/b);
            if(a && b%a==0 && a!=b) R1.push_back(b/a);
        }
        sort(R1.begin(),R1.end()); R1.erase(unique(R1.begin(),R1.end()),R1.end());
        vector<u64> R2; R2.reserve(R1.size()+(size_t)min<u64>(30000000ULL,(u64)R0.size()*R1.size()*4));
        R2.insert(R2.end(),R0.begin(),R0.end()); R2.insert(R2.end(),R1.begin(),R1.end());
        for(u64 a:R0) for(u64 b:R1){
            if(a<=B.limit-b) R2.push_back(a+b);
            if(b>a) R2.push_back(b-a);
            if(a==0||b<=B.limit/a) R2.push_back(a*b);
            if(b && a%b==0) R2.push_back(a/b);
            if(a && b%a==0 && a!=b) R2.push_back(b/a);
        }
        sort(R2.begin(),R2.end()); R2.erase(unique(R2.begin(),R2.end()),R2.end());
        string status="NOT_FOUND_22"; bool found=false; u64 fu=0,fv=0;
        vector<u64> cs;
        for(size_t i=0;i<R2.size();i++){
            u64 u=R2[i]; cands(B.target,u,B.limit,cs);
            for(u64 v:cs) if(binary_search(R2.begin(),R2.end(),v)){ found=true; fu=u; fv=v; break; }
            if(found) break;
            if((i&65535)==0 && el()>cap){ status="TIMEOUT_22"; break; }
        }
        if(found) status="FOUND5_22";
        printf("%s c=%d R2=%zu status=%s u=%llu v=%llu sec=%.2f\n",B.id.c_str(),B.c,R2.size(),status.c_str(),fu,fv,el()); fflush(stdout);
    }
    return 0;
}
