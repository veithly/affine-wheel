"""Compile signed affine congruence rules to finite bit masks.
    
>>> bin(hits(10, 2, 1, 6, 3))
'0b10010010'
>>> list(positions(allowed(8, [(1, 0, 2, 0), (1, 0, 3, 1)])))
[3, 5]
"""
from math import gcd
from operator import index


def _natural(x):
    x = index(x)
    if x < 0:
        raise ValueError("a nonnegative integer is required")
    return x


def hits(width, slope, intercept, modulus, residue=0):
    """Return the indices 0 <= i < width where slope*i+intercept == residue mod modulus.

    The least-significant bit corresponds to index zero. Modulus is positive,
    but slope, intercept and residue can be any integers, including zero.
    """
    width = _natural(width)
    slope, intercept, modulus, residue = map(index, (slope, intercept, modulus, residue))
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if width == 0:
        return 0
    delta = residue - intercept
    factor = gcd(slope, modulus)
    if delta % factor:
        return 0
    period = modulus // factor
    if period == 1:
        return (1 << width) - 1
    start = (delta // factor) * pow(slope // factor, -1, period) % period
    if start >= width:
        return 0
    if start + period >= width:
        return 1 << start
    count = (width - 1 - start) // period + 1
    return (((1 << (count * period)) - 1) // ((1 << period) - 1)) << start


def allowed(width, exclusions):
    """Return the mask avoiding all (slope, intercept, modulus, residue) rules."""
    width = _natural(width)
    mask = (1 << width) - 1
    for slope, intercept, modulus, residue in exclusions:
        mask &= ~hits(width, slope, intercept, modulus, residue)
    return mask


def positions(mask):
    """Iterate over positions of set bits in ascending order."""
    mask = _natural(mask)
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit
