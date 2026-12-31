#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

// A shift, together with the four translated-moment conditions.
struct Cell
{
    int x;
    int y;
    std::array<int,4> score;
};

// Enumerate destination multisets, allowing repeated cells and arbitrary bias.
class Audit
{
    std::vector<Cell> cells;
    std::vector<int> choice;
    int packet;

    void visit(int first, std::array<int,4> sums)
    {
        if (static_cast<int>(choice.size()) == packet) {
            ++tested;
            if (sums != std::array<int,4>{}) return;
            ++passed;
            for (int i : choice) std::cout << " (" << cells[i].x << ',' << cells[i].y << ')';
            std::cout << '\n';
            return;
        }
        for (int i=first; i<static_cast<int>(cells.size()); ++i) {
            auto next = sums;
            for (int j=0; j<4; ++j) next[j] += cells[i].score[j];
            choice.push_back(i);
            visit(i,next);
            choice.pop_back();
        }
    }

public:
    std::uint64_t tested = 0;
    std::uint64_t passed = 0;

    Audit(int reach, int count) : packet(count)
    {
        for (int n=1; n<=reach; ++n) {
            for (int x=0; x<=n; ++x) {
                const int d=2*x-n;
                cells.push_back({x,n-x,{d,d*d-n,d*(d*d-3*n),d*d*d*d-6*d*d*n+3*n*n}});
            }
        }
    }

    // Print every match and the size of the unpruned search.
    void run()
    {
        visit(0,{});
        std::cout << "base " << packet << " tested " << tested << " passed " << passed << '\n';
    }
};

int main()
{
    Audit eight(5,8);
    eight.run();
    if (eight.tested != 2220075 || eight.passed != 1) return 1;
    for (int count=7; count<=11; ++count) {
        Audit check(4,count);
        check.run();
    }
}
