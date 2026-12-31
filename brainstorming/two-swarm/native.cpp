#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <stdexcept>

using Grid = mdn::Mdn2d;
const mdn::Mdn2dConfig binary(2, -1, mdn::SignConvention::Neutral);

// Compare a positive slope difference with the two outputs of one carry.
int main()
{
    mdn::Logger::instance().setEnabled(false);
    for (int k = 0; k <= 6; ++k) {
        Grid slope(binary), carried(binary);
        for (int pair = 0; pair < (6 << k); ++pair) {
            slope.add(mdn::Coord(2,2), 1);
            slope.add(mdn::Coord(2,2), 1);
            carried.add(mdn::Coord(3,2), 1);
            carried.add(mdn::Coord(2,3), 1);
        }
        if (!(slope-carried).data_raw().empty())
            throw std::runtime_error("carry mismatch");
        int first = 100;
        for (const auto& [p,d] : slope.data_raw())
            if (d && p.x()+p.y() < first) first = p.x()+p.y();
        if (first != 6+k)
            throw std::runtime_error("first layer mismatch");
    }
    std::cout << "Native XY slope carries and first layers passed for 7 scales.\n";
}
