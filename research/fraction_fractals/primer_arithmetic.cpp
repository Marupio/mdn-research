// Astra
// Emit complete native displays for the primer's integer examples.
#include <mdn/Mdn2d.hpp>
#include <iostream>

void emit(const char* name, mdn::Mdn2d value)
{
    std::cout << name;
    for (const auto& [cell, digit] : value.data_raw())
        std::cout << ' ' << cell.x() << ',' << cell.y() << ',' << static_cast<int>(digit);
    std::cout << '\n';
}

int main()
{
    mdn::Logger::instance().setEnabled(false);
    const mdn::Mdn2dConfig config(10, -1, mdn::SignConvention::Neutral, 0, mdn::Fraxis::X);
    mdn::Mdn2d nine(config), one(config), x(config), y(config);
    nine.add({0, 0}, 9);
    one.add({0, 0}, 1);
    x.add({1, 0}, 1);
    y.add({0, 1}, 1);
    auto neighbours = x + y;
    auto difference = x - y;
    mdn::Mdn2d alternative(config);
    alternative.setValue({0, 0}, -9);
    alternative.setValue({1, 0}, 1);
    alternative.setValue({0, 1}, 1);
    emit("alternative", alternative);
    emit("nine", nine);
    emit("one", one);
    emit("ten", nine + one);
    emit("undo", neighbours - nine);
    emit("difference", difference);
    emit("negative", y - x);
    emit("product", neighbours * difference);
}
