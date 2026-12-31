#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <stdexcept>

using Grid = mdn::Mdn2d;
const mdn::Mdn2dConfig binary(2, -1, mdn::SignConvention::Neutral);

// Expand each signed cell into its mirror and the correction on the next layer.
static Grid turn(Grid input)
{
    Grid output(binary);
    for (const auto& [position, digit] : input.data_raw()) {
        int x = position.x(), y = position.y();
        if (x == y) {
            output.add(mdn::Coord(x,y), -int(digit));
            output.add(mdn::Coord(x+1,y), int(digit));
        } else {
            int sign = x > y ? -1 : 1;
            output.add(mdn::Coord(y,x), sign*int(digit));
            for (int k = 1; k < std::abs(x-y); ++k) {
                int i = x > y ? x+1-k : x+k;
                output.add(mdn::Coord(i,x+y+1-i), sign*int(digit));
            }
        }
    }
    return output;
}

// Check actual signed library addition, multiplication and cancellation.
int main()
{
    mdn::Logger::instance().setEnabled(false);
    Grid one(binary), X(binary), Y(binary);
    one.add(mdn::Coord(0,0), 1);
    X.add(mdn::Coord(1,0), 1);
    Y.add(mdn::Coord(0,1), 1);
    if (!(turn(Y*Y) == X*X + X*Y*Y)) throw std::runtime_error("Y squared");
    int count = 0;
    for (int layer = 0; layer <= 15; ++layer) {
        for (int i = 0; i <= layer; ++i) {
            Grid input(binary);
            input.add(mdn::Coord(i,layer-i), 1);
            if (!(turn(turn(input)) + input).data_raw().empty())
                throw std::runtime_error("two turns");
            if (!(turn((X+Y)*input) - (one+one)*turn(input)).data_raw().empty())
                throw std::runtime_error("carry");
            ++count;
        }
    }
    std::cout << count << " binary cells, two turns and carry checks passed\n";
}
