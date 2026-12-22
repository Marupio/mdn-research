#include <mdn/Mdn2d.hpp>
#include <iostream>

// Read nonnegative x, y, count triples and emit the complete binary grid.
int main()
{
    mdn::Logger::instance().setEnabled(false);
    mdn::Mdn2d grid(mdn::Mdn2dConfig(2, -1, mdn::SignConvention::Positive));
    int x, y, count;
    while (std::cin >> x >> y >> count) {
        if (x < 0 || y < 0 || count < 0) return 2;
        for (int i = 0; i < count; ++i) grid.add(mdn::Coord(x, y), 1);
    }
    for (const auto& [pos, digit] : grid.data_raw()) {
        std::cout << pos.x() << ' ' << pos.y() << ' ' << int(digit) << '\n';
    }
}
