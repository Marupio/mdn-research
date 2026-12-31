#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <stdexcept>
#include <vector>

// Read a finite representative of one visible stream.
static mdn::Mdn2d readStream(const mdn::Mdn2dConfig& config)
{
    mdn::Mdn2d grid(config);
    int count;
    if (!(std::cin >> count) || count < 0) throw std::runtime_error("bad count");
    for (int k = 0; k < count; ++k) {
        int i, j;
        if (!(std::cin >> i >> j) || i < 0 || j < 0)
            throw std::runtime_error("bad cell");
        grid.add(mdn::Coord(i, j), 1);
    }
    return grid;
}

// Truncate only after arithmetic on positive finite grids is complete.
static std::vector<int> window(mdn::Mdn2d grid, int depth)
{
    std::vector<int> digits(depth * depth);
    for (const auto& [p, digit] : grid.data_raw()) {
        if (p.x() + p.y() < depth) digits[p.x() * depth + p.y()] = int(digit);
    }
    return digits;
}

// Verify both flux balances, moving negative terms to the opposite side.
int main()
{
    mdn::Logger::instance().setEnabled(false);
    const mdn::Mdn2dConfig config(2, -1, mdn::SignConvention::Positive);
    mdn::Mdn2d x(config), y(config);
    x.add(mdn::Coord(1, 0), 1);
    y.add(mdn::Coord(0, 1), 1);
    int depth, count = 0;
    while (std::cin >> depth) {
        if (depth < 1 || depth > 64) return 2;
        auto r = readStream(config);
        auto l = readStream(config);
        auto right = readStream(config);
        auto left = readStream(config);
        if (window(right + x*r, depth) != window(r + y*l, depth)
            || window(left + y*l, depth) != window(l + x*r, depth)) return 1;
        ++count;
    }
    std::cout << count << '\n';
}
