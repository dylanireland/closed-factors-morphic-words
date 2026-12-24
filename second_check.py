#!/usr/bin/env python3
"""Tests the steps of the proofs in "Closed factors of morphic words and two questions of Parshina and Postic".
It shares no code with verify.py. Python 3.8 or later, no packages, less than a minute.
The last line is CONFIRMED, or the program stops with an error."""


def check(condition, *where):
    if not condition:
        raise SystemExit("ERROR " + repr(where))


# ---- Section 2: the closed factors with lengths in I_m, as an explicit list ----

def prefix_function(w):
    """pi[i] is the length of the longest border of w[0..i]."""
    pi = [0]
    for c in w[1:]:
        j = pi[-1]
        while j and w[j] != c:
            j = pi[j - 1]
        pi.append(j + (w[j] == c))
    return pi


def closed(w):
    pi = prefix_function(w)
    return len(w) == 1 or pi[-1] > max(pi[:-1])


def section_2(k, T, m, how_many):
    b = [chr(ord("b") + i) for i in range(k)]
    xm = ["a"]
    for e in range(m):                                  # equation (2)
        power = T ** e
        xm = [xm[0] + "".join(c * power + xm[0] for c in b)]
    xm = xm[0]
    L = 1
    for e in range(m):                                  # the recursion for L_m
        L = (k + 1) * L + k * T ** e
    check(len(xm) == L, k, T, m)
    runs = [r for r in xm.split("a") if r]
    check("aa" not in xm and all(r == r[0] * len(r) and len(r) <= T ** (m - 1) for r in runs), k, T, m)
    # The pairs of letters around the letters a of x: those in f(a), and those at its two ends, next to a power of a letter c.
    around = {(b[i], b[i + 1]) for i in range(k - 1)} | {(b[-1], c) for c in b} | {(c, b[0]) for c in b}
    lengths = list(range(L + 2 * T ** (m - 1) + 1, T ** m + 1))
    if len(lengths) > how_many:
        lengths = lengths[:how_many // 2] + lengths[-(how_many // 2):]
    for n in lengths:
        found = set()
        for left, right in around:
            window = left * n + xm + right * n          # by equation (3) every factor of length n <= T^m is in such a word
            found.update(w for w in {window[i:i + n] for i in range(len(window) - n + 1)} if closed(w))
        expected = {c * n for c in b}
        if (n - L) % 2 == 0:
            s = (n - L) // 2
            expected |= {b[0] * s + xm + b[0] * s, b[-1] * s + xm + b[-1] * s}
        check(found == expected, k, T, m, n)
    return len(lengths)


total = 0
for k, T, m, how_many in ((1, 5, 2, 99), (1, 5, 3, 99), (1, 5, 4, 8), (1, 6, 3, 20), (1, 9, 2, 60), (2, 7, 2, 99), (2, 7, 3, 6),
                          (2, 8, 1, 9), (2, 8, 2, 99), (3, 9, 2, 99), (3, 10, 2, 99), (4, 11, 2, 10), (5, 13, 2, 6), (6, 15, 2, 4)):
    total += section_2(k, T, m, how_many)
print("Section 2: the closed factors are the listed ones for", total, "lengths n in intervals I_m, 14 choices of (k, T, m)")

for k in range(1, 30):
    for T in range(2 * k + 2, 2 * k + 40):
        L, P = 2 * k + 1, 1                             # L_1 and T^0
        for m in range(2, 15):
            L, P = (k + 1) * L + k * P * T, P * T       # L_m and T^(m-1)
            size = P * T - L - 2 * P
            check(size < 0 if T == 2 * k + 2 else size >= 2 * (k + 1) * P // T, k, T, m)
print("Theorem 1(c) for k < 30, T < 2k + 40, m < 15; the intervals are empty for T = 2k + 2")

# ---- Section 3: distances to the next occurrence ----

N = 1 << 15
p = bytearray(N)
for i in range(N):                                      # i + 1 = 2^e c with c odd: the letter is 1 if c = 1 modulo 4
    c = i + 1
    while c % 2 == 0:
        c //= 2
    p[i] = 1 if c % 4 == 1 else 0
q = bytes(4 * (i % 2) + p[i] for i in range(N))         # 1 = A, 5 = B, 0 = C, 4 = D: the parity of the place and the letter of p
p = bytes(p)
f = {1: (1, 5), 5: (0, 5), 0: (1, 4), 4: (0, 4)}        # A -> AB, B -> CB, C -> AD, D -> CD
check(all((q[2 * i], q[2 * i + 1]) == f[q[i]] for i in range(N // 2)), "q is not the fixed point")


def distance(z, i, length):
    return z.index(z[i:i + length], i + 1) - i


check({distance(q, i, 1) for i in range(4000) if i % 2 == 0} == {4}, "letters A and C")
check({distance(q, i, 1) for i in range(4000) if i % 2 == 1} == {2, 4, 6, 8}, "letters B and D")
check([distance(q, 2 * r + 1, 1) for r in (0, 1, 2, 6)] == [2, 4, 6, 8], "examples for the four gaps")
seen = 0
for i in range(600):
    for length in range(2, 120):
        d = distance(q, i, length)
        check(d % 4 == 0, "Lemma 5, divisible by 4", i, length)
        first, last = i // 2, (i + length) // 2 - 1     # all r with i <= 2r + 1 <= i + length - 1
        check(d == 2 * distance(q, first, last - first + 1), "Lemma 5", i, length)
        s, place, l = 0, i, length
        while l > 1:
            place, l, s = place // 2, (place + l) // 2 - place // 2, s + 1
        check(2 ** s < 2 * length < 2 ** (s + 2), "equation (7)", i, length)
        check(d == 2 ** s * distance(q, place, 1), "steps", i, length)
        seen += 1
print("Section 3: Lemma 5 and equation (7) for", seen, "factors of q at places below 600")

classes = {}
for l in (6, 7):
    parity = {}
    for i in range(4000):
        parity.setdefault(p[i:i + l], set()).add(i % 2)
    classes[l] = sum(len(v) == 2 for v in parity.values())
check(classes[7] == 0 and classes[6] > 0, "parity of places in p", classes)
check(max(l + distance(z, i, l) for z in (p, q) for l in range(1, 7) for i in range(1000)) <= 70, "short borders")
print("Section 3: factors of p of length 7 occur only at places of one parity,", classes[6], "factor of length 6 does not")


def lengths_of_closed_factors(z, largest, places):
    """All numbers |u| + d(u, i) up to the bound (Lemma 4). For growing d the common prefix of z[i..] and z[i+d..] gives
    the words u for which d is the distance: those longer than every common prefix before."""
    found = {1}
    for i in range(places):
        longest = 0
        for d in range(1, largest):
            if longest + 1 + d > largest:
                break
            if z[i:i + longest + 1] == z[i + d:i + d + longest + 1]:
                new = longest + 1
                while new + d < largest and z[i + new] == z[i + d + new]:
                    new += 1
                found.update(range(longest + 1 + d, new + d + 1))
                longest = new
    return found


def rejected_by_rule(n):
    return n > 1 and 16 * n <= 17 << (n.bit_length() - 1)


M = 512
for name, z in (("q", q), ("p", p)):
    missing = set(range(1, M + 1)) - lengths_of_closed_factors(z, M, 13 * M)
    rule = {n for n in range(1, M + 1) if rejected_by_rule(n)}
    check(missing == (rule if name == "q" else rule - {2, 4, 8, 16, 17} | {18}), name, sorted(missing ^ rule))
print("Section 3: lengths of closed factors of p and q up to", M, "from distances of occurrences")

# The automaton in Figure 1 of Schaeffer and Shallit (2016). It reads the binary expansion of n from the left.
# States 9 and 10 reject. State 7 has no outgoing edges, so longer expansions that reach it are rejected.
edges = {0: (0, 1), 1: (2, 3), 2: (4, 3), 3: (3, 3), 4: (5, 6), 5: (7, 8), 6: (9, 3), 7: (None, None), 8: (10, 3), 9: (3, 3), 10: (10, 3)}
for n in range(1, 1 << 16):
    state = 0
    for digit in bin(n)[2:]:
        state = edges[state][int(digit)]
        if state is None:
            break
    accepted = state is not None and state < 9
    check(accepted == (n != 18 and not (n >= 32 and rejected_by_rule(n))), "automaton", n)
print("The published automaton rejects exactly 18 and the n with 2^j <= n <= 2^j + 2^(j-4), j >= 5 (n < 65536)")
print("CONFIRMED")
