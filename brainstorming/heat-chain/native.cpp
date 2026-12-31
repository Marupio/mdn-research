#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <string>
#include <vector>

// Read a sign word and one occupied-position list per site.
// Emit the three full finite grids 2*centre, weighted left, weighted right.
// Avoid signed native subtraction so infinite negative tails stay explicit.
static void emit(mdn::Mdn2d grid)
{
    for (const auto& [pos, digit] : grid.data_raw()) {
        std::cout << pos.x() << ' ' << pos.y() << ' ' << int(digit) << ' ';
    }
    std::cout << '\n';
}

int main()
{
    mdn::Logger::instance().setEnabled(false);
    const mdn::Mdn2dConfig config(2, -1, mdn::SignConvention::Positive);
    mdn::Mdn2d x(config), y(config);
    x.add(mdn::Coord(1, 0), 1);
    y.add(mdn::Coord(0, 1), 1);
    std::string signs;
    while (std::cin >> signs) {
        std::vector<mdn::Mdn2d> sites;
        sites.reserve(signs.size()+2);
        for (std::size_t i=0; i<signs.size()+2; ++i) {
            sites.emplace_back(config);
            int count;
            if (!(std::cin >> count) || count < 0) return 2;
            for (int j=0; j<count; ++j) {
                int a, b;
                if (!(std::cin >> a >> b) || a < 0 || b < 0) return 2;
                sites.back().add(mdn::Coord(a,b), 1);
            }
        }
        for (std::size_t i=1; i<=signs.size(); ++i) {
            const bool plus = signs[i-1] == '+';
            emit(sites[i] + sites[i]);
            emit((plus ? x : y) * sites[i-1]);
            emit((plus ? y : x) * sites[i+1]);
        }
    }
}
