"""Exact arithmetic on finite partitions of labelled binary addresses, with SymPy charts."""

from itertools import product

from sympy import cancel, symbols, sympify


def addresses(depth):
    """Return all addresses with the requested prefix length; depth zero has the root."""
    return tuple(''.join(bits) for bits in product('01', repeat=depth))


def steps(depth):
    """Name the forward cells in a complete level of the binary tree."""
    return {prefix: symbols('s_' + prefix) for prefix in addresses(depth)}


def promote(value, depth, target_depth):
    """Express each old step as a sum of its children at the requested common depth."""
    if depth > target_depth:
        raise ValueError("promotion requires a finer or equal partition")
    later = steps(target_depth)
    changes = {old: sum(later[prefix + suffix] for suffix in addresses(target_depth-depth))
               for prefix, old in steps(depth).items()}
    return sympify(value).xreplace(changes)


def carry_class(value, depth, base=10):
    """Eliminate one cell, using the carry, to compare rational expressions exactly."""
    axes = list(steps(depth).values())
    return cancel(sympify(value).subs(axes[-1], base - sum(axes[:-1])))


def block_swap(value, width):
    """Move a value on the first block of bits to an independent second block."""
    finer = steps(2*width)
    images = {old: sum(finer[left+right] for left in addresses(width))
              for right, old in steps(width).items()}
    return sympify(value).xreplace(images)
