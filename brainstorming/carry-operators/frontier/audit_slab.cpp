#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

// Process one whole vertical column at a time, indexed by m=x+y and x.
// The outgoing quotients, rather than the arrivals, form the previous row.
struct Slice
{
    std::vector<std::uint64_t> q;
    int lo=0;
    std::uint64_t get(int x) const
    {
        const int i=x-lo;
        return i>=0 && i<int(q.size()) ? q[i] : 0;
    }
};

// Complete vertical recurrence. The next, unprocessed plane receives 'sent'.
int main()
{
    constexpr int ceiling=6;
    using Count=std::uint64_t;
    std::vector<Slice> old(ceiling+1);
    Count received[ceiling+1]={},settled[ceiling+1]={},sent[ceiling+1]={};
    int last[ceiling+1]={},widest[ceiling+1]={},finalX[ceiling+1]={};
    for (int m=0; m<3000000; ++m) {
        int left=0,right=0;
        bool done=true;
        for (int z=0; z<=ceiling; ++z) {
            const Slice& before=old[z];
            if (m>0) {
                left=m+1;
                right=-1;
                if (!before.q.empty()) {
                    left=before.lo;
                    right=before.lo+int(before.q.size());
                }
                if (z && !old[z-1].q.empty()) {
                    left=std::min(left,old[z-1].lo);
                    right=std::max(right,old[z-1].lo+int(old[z-1].q.size())-1);
                }
            }
            Slice next;
            int end=-1;
            for (int x=left; x<=right; ++x) {
                const Count up=z ? old[z-1].get(x) : (m==0?12:0);
                const Count in=up+before.get(x-1)+before.get(x);
                received[z]+=up;
                settled[z]+=in%2;
                sent[z]+=in/2;
                if (in) {
                    last[z]=m+z;
                    finalX[z]=x;
                    widest[z]=std::max(widest[z],std::abs(2*x-m));
                }
                if (in<2 && next.q.empty()) continue;
                if (next.q.empty()) {
                    next.lo=x;
                    next.q.reserve(right-x+1);
                }
                next.q.push_back(in/2);
                if (in>=2) end=x;
            }
            if (!next.q.empty()) {
                next.q.resize(end-next.lo+1);
                done=false;
            }
            old[z]=std::move(next);
        }
        if (done) {
            for (int z=0; z<=ceiling; ++z) {
                if (received[z]!=settled[z] || (z && received[z]!=sent[z-1])) return 1;
                std::cout<<"12 "<<z<<' '<<received[z]<<' '<<last[z]<<' '
                         <<widest[z]<<' '<<sent[z]<<'\n';
                std::cerr<<"z="<<z<<" rightmost final x="<<finalX[z]<<'\n';
            }
            return 0;
        }
    }
    return 2;
}
