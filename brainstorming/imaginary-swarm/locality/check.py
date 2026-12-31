"""Independent finite check using the linear constraints on the two axes."""
from math import comb

from sympy import Matrix


def dimension(radius, end):
    """Count rational degrees of freedom in the first end+1 images T(X^i)."""
    # A column is the unknown coefficient of X^k in T(X^i).
    columns = [(i, k) for i in range(end + 1)
               for k in range(max(i - radius, 0), i + 2 * radius + 1)]
    # In T(Y^n), every Y^m with m < n-radius must vanish.
    equations = []
    for n in range(radius + 1, end + 1):
        for m in range(n - radius):
            equations.append([
                (-1)**(i + m) * comb(n, i) * comb(k, m) * 2**(n-i+k-m)
                if i <= n and m <= k else 0 for i, k in columns])
    return len(columns) - Matrix(equations).rank()


if __name__ == "__main__":
    dimensions = [dimension(1, n) for n in range(11)]
    print("R=1, axis end 0 through 10:", dimensions)
    assert dimensions == [3, 7, 10, 12] + [13] * 7
    # X^2 + X Y^2 expressed on the Y row by the exact carry relation.
    from sympy import Symbol
    y = Symbol("Y")
    turned = ((2-y)**2 + (2-y)*y**2).expand()
    print("Turn of Y^2:", turned)
    assert turned.coeff(y, 0) == 4
