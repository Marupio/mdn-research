#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

// Advance by n layers and d sideways steps. Land w counters per group.
struct Shift { int n, d, w; };

struct Rule
{
    int base, order, defect;
    std::vector<Shift> shifts;
};

using Wide = __int128_t;
constexpr int side = 2000;

// Rolling storage. Every unprocessed counter is retained until its landing layer.
struct Band
{
    std::array<int, 2*side+1> counts{};
    int low = side+1, high = -side-1;
    void add(int d, int w)
    {
        if (std::abs(d) > side) throw std::runtime_error("grid limit");
        low = std::min(low, d);
        high = std::max(high, d);
        counts[d+side] += w;
    }
};

// Return the integer heat polynomial through order eight.
Wide score(int n, int d, int order)
{
    Wide a=1, b=d;
    for (int j=1; j<order; ++j) {
        const Wide next=d*b-j*n*a;
        a=b;
        b=next;
    }
    return b;
}

// Emit a signed integer without rounding through a floating-point type.
std::string decimal(Wide value)
{
    if (value<0) return "-"+decimal(-value);
    if (value<10) return std::to_string(int(value));
    return decimal(value/10)+std::to_string(int(value%10));
}

// Explicit one-origin initial condition. Verify every settled score through
// the first non-preserved even degree against the individual move count.
void run(const Rule& rule, int input)
{
    std::array<Band,7> bands{};
    bands[0].add(0,input);
    int last=0, width=0, mass=0, cells=0, firing=0, advance=0;
    std::int64_t moves=0, totalLayers=0;
    std::array<Wide,9> moments{};
    for (const auto& s : rule.shifts) advance+=s.n*s.w;
    for (int n=0; n<=last; ++n) {
        if (n>100000) throw std::runtime_error("layer limit");
        Band& band=bands[n%7];
        for (int d=band.low; d<=band.high; d+=2) {
            const int count=band.counts[d+side];
            if (!count) continue;
            band.counts[d+side]=0;
            const int q=count/rule.base, digit=count%rule.base;
            if (digit) {
                ++cells;
                mass+=digit;
                width=std::max(width,std::abs(d));
                totalLayers+=digit*n;
                for (int k=2; k<=8; k+=2) moments[k]+=digit*score(n,d,k);
            }
            if (q) {
                ++firing;
                moves+=q;
                for (const auto& s : rule.shifts) {
                    last=std::max(last,n+s.n);
                    bands[(n+s.n)%7].add(d+s.d,q*s.w);
                }
            }
        }
        band.low=side+1;
        band.high=-side-1;
    }
    if (mass!=input || totalLayers!=moves*advance) throw std::runtime_error("lost mass or layer");
    for (int k=2; k<=rule.order; k+=2) {
        if (moments[k] != (k==rule.order ? Wide(rule.defect)*moves : 0))
            throw std::runtime_error("score");
    }
    std::cout<<rule.base<<' '<<input<<' '<<last<<' '<<width<<' '<<moves<<' '
             <<cells<<' '<<firing<<' '<<totalLayers<<' '<<rule.order<<' '
             <<rule.defect<<' '<<decimal(moments[4])<<' '<<decimal(moments[6])<<' '<<decimal(moments[8])<<'\n';
}

int main(int argc,char** argv)
{
    const bool matched=argc==2 && std::string(argv[1])=="--matched";
    const bool oneRow=argc==2 && std::string(argv[1])=="--one-row";
    const int stop=argc>1 && !matched && !oneRow ? std::stoi(argv[1]) : 21;
    if (stop<6 || stop>21) return 2;
    std::vector<Rule> rules{
        {2,4,-4,{{1,1,1},{1,-1,1}}},
        {7,6,-528,{{1,1,2},{1,-1,2},{2,2,1},{2,-2,1},{4,0,1}}},
        {8,6,-1056,{{1,1,1},{1,-1,1},{3,1,1},{3,-1,1},{3,3,1},{3,-3,1},
                    {5,1,1},{5,-1,1}}},
        {24,8,-369312,{{1,1,1},{1,-1,1},{3,1,1},{3,-1,1},{3,3,1},{3,-3,1},
                       {5,5,1},{5,-5,1},{6,0,4},{6,2,6},{6,-2,6}}}
    };
    if (matched) {
        const Rule high=rules.back();
        rules={
            {24,4,384,{{1,1,1},{1,-1,1},{3,1,2},{3,-1,2},{5,5,1},{5,-5,1},
                       {6,0,12},{6,4,2},{6,-4,2}}},
            {24,6,-7200,{{1,1,1},{1,-1,1},{3,1,2},{3,-1,2},{5,5,1},{5,-5,1},
                         {6,0,6},{6,2,4},{6,-2,4},{6,4,1},{6,-4,1}}},
            high
        };
    }
    if (oneRow) {
        // Keep the first five diagonals fixed, vary only the last seven cells.
        rules.clear();
        const std::array<int,7> last{2,0,24,12,24,0,2};
        const std::array<int,7> d4{0,1,-4,6,-4,1,0}, d6{-1,6,-15,20,-15,6,-1};
        for (int order : {4,6,8}) {
            Rule rule{90,order,order==4 ? 384 : order==6 ? -46080 : -2039712,
                      {{1,1,1},{1,-1,1},{3,1,1},{3,-1,1},{3,3,1},{3,-3,1},
                       {4,2,9},{4,-2,9},{5,5,1},{5,-5,1}}};
            for (int i=0; i<=6; ++i) {
                const int amount=last[i]+(order==4 ? d4[i] : order==6 ? d6[i] : 0);
                if (amount) rule.shifts.push_back({6,2*i-6,amount});
            }
            rules.push_back(rule);
        }
    }
    std::cout<<"base input depth width moves cells firing_cells sum_layers defect_degree defect_per_group H4 H6 H8\n";
    for (const auto& rule : rules) {
        for (int k=6; k<=stop; ++k) run(rule,1<<k);
    }
}
