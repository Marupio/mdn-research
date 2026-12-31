#include <mdn/Mdn2d.hpp>

#include <iostream>
#include <stdexcept>

// Read one forward binary grid as a count followed by its occupied positions.
static void readGrid(mdn::Mdn2d& grid)
{
    int count;
    if (!(std::cin >> count) || count < 0) {
        throw std::runtime_error("expected cell count");
    }
    for (int index = 0; index < count; ++index) {
        int x, y;
        if (!(std::cin >> x >> y) || x < 0 || y < 0) {
            throw std::runtime_error("expected a forward position");
        }
        grid.add(mdn::Coord(x, y), 1);
    }
}

// Emit the entire finite squared radius. No cutoff or scalar conversion.
int main()
{
    try {
        mdn::Logger::instance().setEnabled(false);
        const mdn::Mdn2dConfig config(2, -1, mdn::SignConvention::Positive);
        mdn::Mdn2d a(config), b(config);
        readGrid(a);
        readGrid(b);
        auto radiusSquared = a*a + b*b;
        for (const auto& [position, digit] : radiusSquared.data_raw()) {
            std::cout << position.x() << ' ' << position.y() << ' '
                      << static_cast<int>(digit) << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
