"""Finite checks for the binary reference and radial weights. Python 3.9+."""
from itertools import product
from fractions import Fraction
from math import hypot, pi


def legal(row):
    r = row * 3
    L = len(row)
    marks = [i for i in range(L, 2 * L) if r[i:i+2] == (1, 0)]
    if not marks or any(r[i-2:i+3] != (1, 1, 1, 0, 0) for i in marks):
        return False
    return all(sum((i-j) % L < 6 for i in marks) == 1
               for j in range(L, 2 * L))


def rows(L):
    found = {r for r in product(range(2), repeat=L) if legal(r)}
    target = set()
    if L % 6 == 0:
        for stars in product(range(2), repeat=L // 6):
            row = tuple(x for s in stars for x in (1, 1, 1, 0, 0, s))
            for shift in range(6):
                target.add(row[shift:] + row[:shift])
    assert found == target
    assert all((tuple(1-x for x in r) in found) == (sum(r)*2 == L)
               for r in found)
    return len(found)


def unit(x):
    assert x > 0
    while x % 3 == 0:
        x //= 3
    return x % 3


def residue(m, kind):
    """Truncate when both coordinates are divisible by 3**m."""
    h = 3**m
    totals = [0] * 6
    for i in range(2*h):
        for j in range(h):
            if i % h == j == 0:
                continue
            q = unit(i*i+j*j) * kind % 3
            totals[i % 6] += [4, 1, 7][q]
    scale = 8*h*h
    w = Fraction([4, 1, 7][kind], 4)
    exact = (Fraction(1, 9) + 2*w/9) / 2
    tail = Fraction(1, 2*h*h)
    assert Fraction(sum(totals), scale) == 1-2*tail
    assert Fraction(totals[0], scale) == Fraction(totals[3], scale) == exact-tail
    assert totals[1] == totals[2] == totals[4] == totals[5]
    return exact


def sample(radius, kind):
    # gamma = sqrt(kind)/radius with radius a power of three for kind 1,2.
    # For kind 0 use 2**(1/4)/radius and the ordinary profile.
    gamma = (kind**0.5 if kind else 2**0.25) / radius
    K = [0.0] * 6
    for i in range(-radius, radius+1):
        for j in range(-radius, radius+1):
            t = gamma * hypot(i, j)
            if t >= 1 or t == 0:
                continue
            q = unit(i*i+j*j) * kind % 3
            K[i % 6] += 3*gamma**2 * (1-t) * [4, 1, 7][q] / (4*pi)
    S = sum(K)
    assert abs(K[1]+K[2]+K[3]+K[0]/2 - (S+K[3])/2) < 1e-10
    print(f"{kind:4d} {radius:6d} {S:.6f} {K[0]:.6f} {K[3]:.6f} {-(S+K[3])/2:.6f}")


if __name__ == "__main__":
    print("Cyclic row counts for lengths 6 through 18")
    print([rows(L) for L in range(6, 19)])
    for m in range(1, 6):
        assert [residue(m, k) for k in range(3)] == [
            Fraction(1, 6), Fraction(1, 12), Fraction(1, 4)]
    print("All 15 exact residue checks passed")
    print("type radius S        K0       K3       lambda")
    for kind in range(3):
        for radius in (27, 81, 243):
            sample(radius, kind)
