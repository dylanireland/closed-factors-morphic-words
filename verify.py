#!/usr/bin/env python3
"""Counts closed factors straight from the definition and compares the numbers with the statements of the paper
"Closed factors of morphic words and two questions of Parshina and Postic".
Python 3.8 or later, no packages, less than a minute. The last line is CONFIRMED, or the program stops with an error."""


def is_closed(w):
    """Length 1, or some border of w occurs in w exactly twice (so its second occurrence is the one at the end)."""
    n = len(w)
    return n == 1 or any(w.endswith(w[:b]) and w.find(w[:b], 1) == n - b for b in range(1, n))


def closed_factors(prefix, n):
    """The closed words among the factors of length n of a finite word."""
    return [w for w in {prefix[i:i + n] for i in range(len(prefix) - n + 1)} if is_closed(w)]


def image(f, w):
    return "".join(f[c] for c in w)


def test_examples():
    assert is_closed("abaaaab") and not is_closed("aabab") and not is_closed("aabaaa")
    print("the three examples of Section 1 are right")


def fixed_point(k, T, m):
    """The prefixes f^0(a), ..., f^(m+2)(a) of the word x. The last one contains every factor of x of length at most T^m:
    such a factor meets only one of the blocks f^m(a), and all pairs of neighbors of a letter a occur in f^2(a)."""
    letters = "bcdefg"[:k]
    f = {b: b * T for b in letters}
    f["a"] = "a" + "".join(b + "a" for b in letters)
    words = ["a"]
    for _ in range(m + 2):
        words.append(image(f, words[-1]))
    return words


def test_theorem_1(k, T, m):
    words = fixed_point(k, T, m)
    value = {}
    for e in range(1, m + 1):
        L = len(words[e])
        interval = range(L + 2 * T ** (e - 1) + 1, T ** e + 1)
        assert e == 1 or len(interval) >= 2 * (k + 1) * T ** (e - 2)
        for n in interval:
            value[n] = k if (n - L) % 2 else k + min(k, 2)      # part (b); k + min(k, 2) is at most 2k
    for n in range(1, T ** m + 1):
        count = len(closed_factors(words[-1], n))
        assert count >= k
        assert n not in value or count == value[n]
    print("Theorem 1, k = %d, T = %d: Cl(n) >= %d for n <= %d, and the value of part (b) for %d lengths n"
          % (k, T, k, T ** m, len(value)))


def test_cantor_word():
    x = fixed_point(1, 3, 5)[-1]
    lengths = [n for n in range(2, 3 ** 5 + 1) if len(closed_factors(x, n)) == 1]
    assert lengths == [2, 8, 22, 64, 190]
    print("Cantor word: exactly one closed factor for these n <= 243, n > 1:", lengths)


def test_theorem_3(largest):
    f = {"A": "AB", "B": "CB", "C": "AD", "D": "CD"}
    q = "A"
    while len(q) < 13 * 2 * largest:
        q = image(f, q)
    p = "".join("1" if c in "AB" else "0" for c in q)
    for i in range(len(p)):
        assert p[i] == (p[i // 2] if i % 2 else "01"[i % 4 == 0])       # the definition of the paperfolding word
    missing_p, missing_q = [], []
    block = 1
    for n in range(1, largest + 1):
        while block < n:
            block *= 2
        # A factor of length n <= 2^r lies in two neighboring blocks f^r(c), and all pairs of neighbors in q occur
        # among its first 13 letters.
        in_q = closed_factors(q[:13 * block], n)
        in_p = closed_factors(p[:13 * block], n)
        if not in_q:
            missing_q.append(n)
        if not in_p:
            missing_p.append(n)
        assert n < 71 or len(in_p) == len(in_q)
    rule = []
    for n in range(2, largest + 1):
        power = 1
        while 2 * power <= n:
            power *= 2
        if 16 * n <= 17 * power:
            rule.append(n)
    assert missing_q == rule
    assert missing_p == [18] + [n for n in rule if n >= 32]
    pairs = {q[i:i + 2] for i in range(12)}
    assert len(pairs) == 8 and pairs == {q[i:i + 2] for i in range(len(q) - 1)}
    print("Theorem 3: lengths n <= %d without a closed factor of q:" % largest, missing_q)
    print("Theorem 3: the same for the paperfolding word p:", missing_p)


test_examples()
test_cantor_word()
for parameters in ((1, 5, 3), (1, 6, 2), (2, 7, 2), (2, 8, 2), (3, 9, 2), (4, 11, 2)):
    test_theorem_1(*parameters)
test_theorem_3(280)
print("CONFIRMED")
