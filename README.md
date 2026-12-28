# Closed factors of morphic words and two questions of Parshina and Postic

By Dylan Ireland, December 2026. Not peer reviewed. Corrections are welcome: please open an issue.

The paper is on Hexagon: [hexagon:2612.10464](https://hexagonmath.org/2612.10464).

Take an endless row of letters and cut out a piece of it. The piece is called closed if it is a single letter,
or if some shorter piece stands at its beginning and at its end and nowhere else inside. O. Parshina and
M. Postic asked two questions about the number of different closed pieces of each length [1]. The paper in this
repository, [paper.tex](paper.tex), answers the first one. It also points out that the answer to the second one
was already contained in a theorem of L. Schaeffer and J. Shallit [2], and proves it in two other ways.

| Piece | Closed? | Why |
| --- | --- | --- |
| abaaaab | yes | ab stands at both ends and nowhere else |
| aabaaa | no | the longest piece at both ends is aa, and it occurs three times |
| aabab | no | there is no shorter piece that stands at both ends |

## The questions

Suppose that the row of letters does not become periodic. Parshina and Postic proved that the number of closed
pieces of length n is then larger than every bound for some n, and that such n are found in every set of lengths
with bounded gaps [1]. Still there can be infinitely many lengths with very few closed pieces.

1. Many rows of letters come from a copying rule: start with one letter, and again and again replace every letter
   by a fixed word. Is there for every number k such a row, not periodic, that has at least k closed pieces of
   every large length and exactly k of them for infinitely many lengths?
2. Does the theorem remain true for sets of lengths that have no long gaps inside of longer and longer intervals,
   but may have long gaps between these intervals?

## The answers

The answer to the first question is yes. For k = 0 and k = 1 examples were known [1, 3]. For every k from 1 on the
paper uses the k+1 letters a, b1, ..., bk and the rule

    a   ->  a b1 a b2 a ... a bk a
    bi  ->  bi bi ... bi          (T times, where T is at least 2k+3)

For k = 1 and T = 5 this is a -> aba, b -> bbbbb. The row begins with

    aba bbbbb aba (25 letters b) aba bbbbb aba (125 letters b) aba bbbbb aba ...

For every length from 470 to 625 it has one closed piece if the length is even, and two if it is odd.

The answer to the second question is no. The rows above have at most 2k closed pieces for all lengths in longer and
longer intervals. The paperfolding word is an example, too. Schaeffer and Shallit published in 2016 an automaton
that decides for which lengths it has a closed piece [2, Figure 1]. It says that there is none if the length n
satisfies 2^j <= n <= 2^j + 2^(j-4) for some j from 5 on. The paper gives a short proof by hand for j from 7 on.

## The ideas

First question: look at a length n that is a little smaller than the length of a long run of the letter b. A piece of
this length that is not itself a run contains only one block like aba bbbbb aba, with many letters b on at least one
side of it. Then the longest word that stands at both ends of the piece can only be a run of letters b. It occurs
nowhere else only if there are equally many letters b on both sides. So for k = 1 there is at most one such piece of
each length, and none if the length has the wrong parity.

Second question: the paperfolding word comes from the row of the four letters A, B, C, D with the rule A -> AB, B -> CB,
C -> AD, D -> CD. In this row the distance from a piece to its next occurrence is exactly twice the distance for a
certain piece of about half the length. After some halvings only a single letter is left, and for a single letter the
distance is 2, 4, 6 or 8. This gives a list of all lengths that closed pieces can have, and the lengths from a power of
2 to 17/16 of it are not in the list.

## Check it

    python3 verify.py

This needs Python 3.8 or later and no other packages, and it takes about half a minute. The last line has to be
CONFIRMED. The program makes a list of all pieces of a given length, tests each of them with the definition, and
compares the numbers with the statements of the paper. It does this for six rules with k up to 4 and lengths up to
125, and for the paperfolding word and the row of four letters up to length 280.

    python3 second_check.py

This takes about a quarter of a minute. It shares no code with the first program, tests the steps of the proofs, and
compares the published automaton with the rule above for all lengths below 65536. Both programs run on GitHub after
every change.

The programs only cover small cases. That the statements hold for all lengths rests on the proofs, which do not use
them.

## Earlier work

- Parshina and Postic [1] proved the theorem and asked the questions. They also state the example for k = 1, the
  Cantor word with the rule a -> aba, b -> bbb.
- Schaeffer and Shallit [2] found the automaton for the paperfolding word with a computer program that proves
  theorems. The negative answer to the second question follows from it.
- Parshina and Zamboni [3] remarked that no piece of the row of four letters is closed if its length is a power of 2.
  This is the example for k = 0.

How the work was made is stated in the Acknowledgments of the paper.

1. O. Parshina and M. Postic, [Open and closed complexity of infinite words](https://arxiv.org/abs/2005.06254v3),
   preprint, version 3, 3 January 2023.
2. L. Schaeffer and J. Shallit, [Closed, palindromic, rich, privileged, trapezoidal, and balanced words in automatic
   sequences](https://doi.org/10.37236/5752), *Electronic Journal of Combinatorics* 23 (2016), no. 1, P1.25.
3. O. Parshina and L. Q. Zamboni, [Open and closed factors in Arnoux-Rauzy words](https://arxiv.org/abs/1810.05472),
   *Advances in Applied Mathematics* 107 (2019), 22-31.

The paper has the full list of references.

## License and citation

Programs: MIT License. Paper and text: CC BY 4.0. See [LICENSE](LICENSE) and
[LICENSE-TEXT.md](LICENSE-TEXT.md). To cite this work, use [CITATION.cff](CITATION.cff) or the "Cite this
repository" button on GitHub.
