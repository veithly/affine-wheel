# Affine Wheel

Compile periodic slot exclusions into an integer bit mask, without checking
each slot against each rule. Requires Python 3.10 or newer, no dependencies.

A rule `(a,b,m,r)` excludes slot `i` when `a*i+b` equals `r` modulo a
positive integer `m`. Slopes may be negative, zero, or noninvertible. The
group of solutions comes from dividing out the gcd; a geometric series builds
the repeating bits. Bit 0 represents the first slot.

```python
from affine_wheel import allowed, positions

# Every even slot is booked, and slots 1, 4, 7, ... are under maintenance.
mask = allowed(8, [(1, 0, 2, 0), (1, 0, 3, 1)])
assert list(positions(mask)) == [3, 5]
```

`hits(width, a, b, m, r=0)` selects all matching positions rather than
excluding them. Each dense mask uses memory proportional to the slot count.
Use bounded windows for very wide schedules, adding `a*window_start` to the
intercept.

Run `python -m unittest -v` and `python -m doctest affine_wheel.py`.
MIT license.
