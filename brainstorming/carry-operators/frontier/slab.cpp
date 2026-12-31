#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

// At fixed t=x+y+z, one row in each z-plane, indexed by d=x-y.
// Two zero guards at each end allow one-step expansion and contraction.
constexpr int radius=4096;
struct Row
{
    std::array<std::uint64_t,2*radius+1> a{};
    int width=-1;
    std::uint64_t* data() {return a.data()+radius;}
};

struct Totals
{
    std::uint64_t input=0, kept=0, sent=0, layerIn=0, layerKept=0;
    int last=-1, width=-1;
};

// One layer of one plane. The central sum comes directly from below.
// Every transmitted amount at the ceiling is included in the output total.
void next(Row& here, Row& below, Row& out, Totals& total, int t)
{
    int w=std::max(here.width<0 ? -1 : here.width+1,below.width);
    if (w<0) {
        out.width=-1;
        return;
    }
    if (w+2>radius) throw std::runtime_error("width limit");
    std::uint64_t *a=here.data(), *b=below.data(), *c=out.data();
    const int h=here.width, l=below.width;
    if (h>=0 && (w-h)%2!=1) throw std::runtime_error("misaligned parents");
    if (l>=0 && (l-w)%2!=0) throw std::runtime_error("misaligned planes");
    if (h+1==w) a[-w-1]=a[w+1]=0;
    else {
        for (int i=h+1; i<=w+1; ++i) a[-i]=a[i]=0;
    }
    std::uint64_t in=0, kept=0, sent=0;
    for (int d=-w; d<=w; d+=2) {
        const std::uint64_t upward=(d>=-l && d<=l) ? b[d]/2 : 0;
        const std::uint64_t count=a[d-1]/2+a[d+1]/2+upward;
        c[d]=count;
        in+=upward;
        kept+=count%2;
        sent+=count/2;
    }
    while (w>=0 && !c[w]) w-=2;
    out.width=std::max(-1,w);
    if (out.width>=0) {
        total.width=std::max(total.width,out.width);
        total.last=t;
    }
    total.input+=in;
    total.kept+=kept;
    total.sent+=sent;
    total.layerIn+=t*in;
    total.layerKept+=t*kept;
}

int main(int argc, char** argv)
{
    int limit=argc>1?std::stoi(argv[1]):5;
    constexpr int seed=12;
    if (limit<0 || limit>6 || argc>2) return 2;
    std::vector<Row> a(limit+1),b(limit+1);
    Row empty;
    std::vector<Totals> totals(limit+1);
    a[0].width=0;
    a[0].data()[0]=seed;
    totals[0]={std::uint64_t(seed),std::uint64_t(seed%2),std::uint64_t(seed/2),0,0,0,0};
    int bottom=0;
    for (int t=1; bottom<=limit; ++t) {
        if (t>10000000) throw std::runtime_error("layer limit");
        for (int z=bottom; z<=limit; ++z) {
            next(a[z],z==bottom?empty:a[z-1],b[z],totals[z],t);
        }
        std::swap(a,b);
        while (bottom<=limit && a[bottom].width<0) {
            const Totals& row=totals[bottom];
            if (row.kept!=row.input || row.layerKept!=row.layerIn+2*row.sent ||
                (bottom && row.input!=totals[bottom-1].sent))
                throw std::runtime_error("conservation failed");
            std::cout<<seed<<' '<<bottom<<' '<<row.input<<' '<<row.last<<' '
                     <<row.width<<' '<<row.sent<<std::endl;
            ++bottom;
        }
    }
}
