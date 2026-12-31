"""Independent finite feasibility test. No height path or endpoint generator."""

def feasible(word, gap, depth):
    """Test a signed integer right endpoint and zero left endpoint."""
    return feasible_columns(word, {0: gap}, depth)


def feasible_columns(word, boundary, depth):
    """Solve all interior equations directly through layer depth-1, eliminating X."""
    # Unknowns are coefficients of Y^j at each interior site. Each row is a
    # congruence mod 2^(depth-j), scaled by 2^j to use a common modulus.
    mod = 1 << depth
    system = []
    for i, sign in enumerate(word, 1):
        for j in range(depth):
            row, rhs = {}, 0
            for site, factor in ((i-1, sign == "+"), (i, None), (i+1, sign == "-")):
                # For 2U_i - left - right, the pairs are coefficients of 1, Y.
                pair = (2, 0) if factor is None else ((-2, 1) if factor else (0, -1))
                for offset, c in enumerate(pair):
                    if j < offset or not c or site == 0:
                        continue
                    if site > len(word):
                        rhs -= boundary.get(j-offset, 0) * c * 2**j
                    else:
                        row[site, j-offset] = (c * 2**j) % mod
            system.append((row, rhs % mod))

    # Solve each pivot equation for one variable modulo a possibly smaller
    # power of 2. Reuse its name for the still free high bits.
    while system:
        row, rhs = system.pop()
        if not any(row.values()):
            if rhs:
                return False
            continue
        key = min((k for k in row if row[k]), key=lambda k: row[k] & -row[k])
        pivot = row.pop(key)
        divisor = pivot & -pivot
        if rhs % divisor:
            return False
        scale = pow(pivot // divisor, -1, mod)
        value = (rhs // divisor) * scale
        updates = {k: -(v // divisor) * scale for k, v in row.items() if v}
        updates[key] = mod // divisor
        for i, (other, target) in enumerate(system):
            factor = other.pop(key, 0)
            if factor:
                for k, v in updates.items():
                    new = (other.get(k, 0) + v * factor) % mod
                    if new:
                        other[k] = new
                    else:
                        other.pop(k, None)
                system[i] = other, (target - factor * value) % mod
    return True
