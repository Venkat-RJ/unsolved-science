# Many distances of multiplicity at most n from an integer row

For a finite set P of n points in the Euclidean plane, write R(P) for the number of positive distances determined by at least one and at most n unordered pairs of distinct points. Erdős and Pach asked whether R(P) tends to infinity for arbitrary P as n grows. [Erdős problem 132](https://www.erdosproblems.com/132)

**Theorem.** Suppose a similarity takes m ≥ 2 points of P to distinct positions in {0,1,…,L} on the horizontal axis, with L ≥ 1. The other n−m points are unrestricted. For every ε > 0 there is an absolute constant depending only on ε such that

    R(P) ≥ m − Oε( (n/m)² (L+1)^ε ).

In particular, if P contains an arithmetic progression of m points, take L=m−1. For every fixed δ>0 and m≥n^(2/3+δ), this gives R(P)≥(1−o(1))m as n tends to infinity. It also holds for m integer slots spread over an interval of polynomial length in n, with fixed polynomial exponent and fixed δ. For example, if one tenth of all points are evenly spaced on a line, R(P) is at least (1−o(1))n/10, regardless of where the other nine tenths lie. The leading coefficient one is attained asymptotically when P itself is an arithmetic progression, with exactly n−1 such distances.

The conclusion counts distances anywhere in P. The proof does not require the distances to belong to the progression in both cases of the argument.

The [companion proof for arbitrary collinear points](SupportingLine.md) removes the spacing assumption at a different size threshold and uses a published incidence bound. Both notes were developed with AI assistance.

## A count independent of the location of the centers

Consider any real conic

    X² − Y² + aX + bY + c = 0,     a² − b² − 4c ≠ 0.

It contains Oε((M+1)^ε) integer points in the square |X|, |Y| ≤ M for M ≥ 1. There is no bound on the real coefficients in this statement.

If there are at most two integer points, we are done. Otherwise choose three. No three are collinear. The restriction of the quadratic to a line has at most two zeros unless the whole line is a component, which the nonzero discriminant above rules out by completing the squares. Thus the matrix with rows (Xᵢ,Yᵢ,1) has a nonzero determinant D. Solving for the three coefficients using right sides Yᵢ²−Xᵢ² gives a=A/D, b=B/D, c=C/D with integer numerators. By the determinant expansion,

    |D| ≤ 6M²,   |A|, |B| ≤ 6M³,   |C| ≤ 6M⁴.

For every integer solution the ordered factors

    (2DX+A−2DY+B, 2DX+A+2DY−B)

have product F=A²−B²−4DC, a nonzero integer with |F| ≤ 216M⁶. The ordered factors recover X,Y by addition and subtraction because D is nonzero. There are at most 2τ(|F|) possible signed first factors, and each determines the second. For completeness, for each η>0 the elementary divisor estimate is τ(k)≤Cη k^η. In the prime factorization of k, for primes p≥2^(1/η), use r+1≤2^r≤p^(ηr). For each of the finitely many smaller primes the supremum of (r+1)/p^(ηr) is finite. Multiplication gives the bound. Choosing η=ε/6 proves the conic estimate. The supplementary Lean file checks the integer factor identity, injectivity and signed-divisor bound; the reduction from geometry to these integer equations and the asymptotic argument are given here.

## Distances from the row to a center

Let S be the m selected integer coordinates. For p=(a,b) let T(p) be the set of *positive* distances from p to points of S. Each distance has at most two preimages, so |T(p)|≥m/2−1, including when p belongs to S.

Put two centers (a,b) and (c,d) in the same class when |b|=|d| and either a−c or a+c is an integer. This equivalence relation identifies, on the horizontal coordinate, a residue modulo one with its negative.

For centers in different classes, |T(p)∩T(p')|=Oε((L+1)^ε). Indeed, a shared radius yields an integer pair i,j in S with

    (i−a)² − (j−c)² = d²−b².

Distinct radii require distinct pairs. If |b| differs from |d| this is a nondegenerate conic of the required form in the square [0,L]². If |b|=|d|, the two possible linear equalities force a−c or a+c to be an integer, contrary to the choice of classes.

## Two cases

Let K=ceil(4n/m). If at least K classes occur, choose a representative of each of K classes. The first two terms of inclusion-exclusion give at least

    K(m/2−1) − Oε(K² (L+1)^ε)

distinct positive distances in P. At most binom(n,2)/(n+1) < n/2 distances have multiplicity greater than n. Subtracting these and using Km/2 ≥ 2n, m ≤ n, and K = O(n/m) proves the claimed bound. The subtracted term K is absorbed in the displayed error.

If fewer than K classes occur, all points lie on fewer than 4K horizontal lattice translates. Each class supplies at most two heights and at most two residue classes for the horizontal coordinate. Take two such translates at different heights. Their horizontal displacements belong to α+ℤ for some |α|≤1, and their vertical displacement is a fixed h ≠ 0. A positive integer length j≤L across the two translates requires

    (z+α)² − j² = −h²,     z ∈ ℤ, |z| ≤ L+1.

The conic estimate permits only Oε((L+1)^ε) integer pairs for these two translates. Over all pairs of translates, at most Oε(K²(L+1)^ε) integer lengths up to L occur between different heights.

In the anchor row, the m−1 distances from its leftmost selected point to the other anchors are distinct positive integers ≤L. Discard the exceptional lengths just counted. Every occurrence of any remaining length is horizontal. Orient each such pair towards the right. At each point at most one outgoing edge has that length, so there are at most n pairs. Thus each retained distance counts toward R(P), completing the proof.

## Scope and previous work

The points outside the integer row may be nonlattice, may lie on or off that line, and may have arbitrarily large coordinates. The result does not prove the unrestricted conjecture. The elementary divisor bound gives an asymptotic result; for modest n its error bound can exceed m.

Clemen, Dumitrescu and Liu prove the existence of a second distance of low multiplicity under convexity and convex-layer hypotheses. In a separate public manuscript, Wingate Jones reports a linear count for certain convex, almost cocircular sets. These geometric hypotheses differ from the collinear row considered here. [Clemen, Dumitrescu and Liu](https://arxiv.org/abs/2505.04283) · [Jones manuscript](https://github.com/g8r-b8/erdos132-lean/blob/main/paper/paper.tex)

Sheffer, Zahl and de Zeeuw and, subsequently, Raz, Roche-Newton and Sharir bound the number of collinear points in sets with few distinct distances. The quantity here counts distance values with bounded multiplicity. [Sheffer, Zahl and de Zeeuw](https://arxiv.org/abs/1308.5620) · [Raz, Roche-Newton and Sharir](https://arxiv.org/abs/1410.1654)

There is close prior work on the arithmetic count. Proposition 1.4 and Section 5.1 of Greenfeld, Iliopoulou and Peluse give a subpolynomial bound for collinear subsets of bounded, noncollinear integral-distance sets, drawing on Kurz and Wassermann. In that setting a point off a row of integer coordinates has integer distances to the row. The overlap estimate in this note allows two different centers, real shared radii, and centers arbitrarily far outside the interval. [Greenfeld, Iliopoulou and Peluse](https://arxiv.org/html/2401.10821v2) · [Kurz and Wassermann](https://arxiv.org/abs/0804.1307)

The problem index attributes a historical offer for nontrivial progress to P. Erdős, “Some of my favourite unsolved problems,” Math. Japon. 46 (1997), 527–537, MR1487304. Priority and eligibility for that offer require independent assessment. [Problem and award wording](https://www.erdosproblems.com/132) · [Bibliographic record](https://www.erdosproblems.com/bibs/Er97e)

## Checking the arithmetic in Lean

[Conic.lean](Conic.lean) contains the three integer-arithmetic results used above. The file was checked with Lean 4.33.1 using the formal-conjectures environment at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. From that environment, run `lake env lean -DwarningAsError=true /absolute/path/to/Conic.lean`. The file prints the axiom dependencies of all three theorems. The geometric argument and the final asymptotic estimate require mathematical review.
