#include <mdn/Mdn2d.hpp>
#include <iostream>
#include <string>

// Read batches of nonnegative triples and return settled ordinary grids at the tested bases.
int main(int argc, char** argv)
{
    mdn::Logger::instance().setEnabled(false);
    if (argc!=2) return 2;
    const int base=std::stoi(argv[1]);
    if (base!=7 && base!=8 && base!=10) return 2;
    const mdn::Mdn2dConfig config(base, -1, mdn::SignConvention::Positive);
    int size;
    while (std::cin >> size) {
        if (size < 0) return 2;
        mdn::Mdn2d grid(config);
        for (int j=0; j<size; ++j) {
            int x, y, count;
            if (!(std::cin >> x >> y >> count) || x < 0 || y < 0 || count < 0) return 2;
            for (int i=0; i<count; ++i) grid.add(mdn::Coord(x,y), 1);
        }
        for (const auto& [pos, digit] : grid.data_raw()) {
            std::cout << pos.x() << ' ' << pos.y() << ' ' << int(digit) << ' ';
        }
        std::cout << '\n';
    }
}
