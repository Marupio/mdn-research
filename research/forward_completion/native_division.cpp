#include <mdn/Mdn2d.hpp>

#include <iostream>
#include <string>

static void printGrid(mdn::Mdn2d& grid)
{
    std::cout << '[';
    bool separator = false;
    for (const auto& [position, digit] : grid.data_raw()) {
        if (separator) std::cout << ',';
        separator = true;
        std::cout << '[' << position.x() << ',' << position.y()
                  << ',' << static_cast<int>(digit) << ']';
    }
    std::cout << ']';
}

int main(int argc, char** argv)
{
    if (argc != 5) return 2;
    mdn::Logger::instance().setEnabled(false);
    const auto direction = std::string(argv[3]) == "X" ? mdn::Fraxis::X : mdn::Fraxis::Y;
    const mdn::Mdn2dConfig config(10, -1, static_cast<mdn::SignConvention>(2), 5, direction);
    const mdn::Coord origin(0, 0);
    mdn::Mdn2d numerator(config), denominator(config), quotient(config);
    numerator.add(origin, std::stoi(argv[1]));
    denominator.add(origin, std::stoi(argv[2]));
    if (std::string(argv[4]) == "automatic") {
        numerator.divide(denominator, quotient, direction);
        printGrid(quotient);
        std::cout << '\n';
        return 0;
    }
    const int iterations = std::stoi(argv[4]);
    mdn::Mdn2d remainder(numerator);
    long double metric = 0;
    numerator.divideIterate(iterations, denominator, quotient, remainder, metric, direction);
    std::cout << "{\"quotient\":";
    printGrid(quotient);
    std::cout << ",\"remainder\":";
    printGrid(remainder);
    std::cout << ",\"metric\":" << metric << "}\n";
}
