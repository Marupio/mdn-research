#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <stdexcept>

using Grid = mdn::Mdn2d;
const mdn::Mdn2dConfig binary(2, -1, mdn::SignConvention::Neutral);

// Build a signed pile from unit digits, letting the native grid carry it.
static Grid pile(int x, int y, int count)
{
    Grid result(binary);
    for (int k = 0; k < std::abs(count); ++k)
        result.add(mdn::Coord(x, y), count < 0 ? -1 : 1);
    return result;
}

// Act directly on the native carried display, including both directions.
static Grid derivative(Grid input)
{
    Grid result(binary);
    for (const auto& [position, digit] : input.data_raw()) {
        int x = position.x(), y = position.y();
        if (x) result += pile(x-1, y, x*int(digit));
        if (y) result += pile(x, y-1, -y*int(digit));
    }
    return result;
}

// Check the finite primitive and a false pass in two directions.
int main()
{
    mdn::Logger::instance().setEnabled(false);
    auto primitive = pile(7,0,72) + pile(8,0,-63) + pile(9,0,14);
    auto target = pile(6,2,126);
    if (!(derivative(primitive)-target).data_raw().empty())
        throw std::runtime_error("primitive mismatch");
    auto error = derivative(pile(7,2,1)) - pile(6,2,1);
    auto boundary = pile(6,3,3) + pile(7,2,2) + pile(8,1,-1);
    if (error.data_raw().empty() || !(error-boundary).data_raw().empty())
        throw std::runtime_error("boundary mismatch");
    std::cout << "Native 2D primitive and failed one-copy boundary passed\n";
}
