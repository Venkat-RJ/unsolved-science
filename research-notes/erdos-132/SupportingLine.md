# Rare distances in a planar set with a rich line

Let P be a set of n points in the plane. Let D(P) count distinct positive distances, and let R(P) count the distinct positive distances realized by at least one and at most n unordered pairs. Fix δ>0. The error terms below tend to zero as n grows, uniformly under the stated size conditions.

1. **Arbitrary point sets, linear bound.** If a line contains m ≥ n^(43/52+δ) points, then D(P) ≥ (4/7−o(1))n and R(P) ≥ (1/14−o(1))n, regardless of the other points.
2. **Arbitrary point sets, stronger coefficient for a very rich line.** If a line contains m ≥ n^(142/151+δ) points, then R(P) ≥ (1/2−o(1))m. There are no restrictions on the positions or arithmetic structure of the points.
3. **A rich line with separated heights.** Use this line as the x-axis. Suppose each positive h has points on at most one of y=h and y=−h. This holds if the line supports P. If all horizontal rows contain at most Cm points, for fixed C≥1, then m ≥ n^(43/52+δ) gives R(P) ≥ (1/(2C)−o(1))n. When C=1, P determines at least (1−o(1))n distinct positive distances and at least (1/2−o(1))n rare distances.
4. **Separated heights with arbitrary row sizes.** At m ≥ n^(76/85+δ), R(P) ≥ (1/2−o(1))m, even when another parallel row contains many more points than the chosen one.

## Count distinct radii within each horizontal row

Let A contain all m abscissas on the chosen line. Let S be the s abscissas of another horizontal row, which can also be the anchor row. For u real let r(u) count ordered pairs (a,x)∈A×S with x−a=u. For integers 1≤t≤min(m,s),

    ∑_u min(r(u),t) ≥ t(m+s−t).

Indeed, sort −A and S in increasing order. The resulting m by s addition table strictly increases along each row and each column. For j=0,...,t−1, take the cells of row j from column 0 through column s−1−j, then continue down that column through row m−1 (zero-based indices). The t disjoint increasing chains have lengths m+s−1−2j. No fixed sum occurs more than t times on their union. Summing their lengths proves the bound.

Let w_S(d) count ordered anchor-to-row pairs at distance d≥0. Equality of distances to the same row is equality of absolute horizontal offsets. Fix integer 1≤t≤m/2 and write

    u_S(d) = min(w_S(d),2t)/(2t).

For each pair of offsets ±u, min(r(u)+r(−u),2t) is at least min(r(u),t)+min(r(−u),t). The offset zero occurs only once and min(r(0),2t) ≥ min(r(0),t). Thus the sum of u_S over distances is at least (m+s−t)/2 if s≥t. If s<t, all signed multiplicities are at most s, so the sum is at least ms/(2t). These statements include the m anchor self-pairs at zero in their row.

For any collection of rows at mutually different absolute heights, write Q_diff for the collision count of ordered pairs of ordered anchor-to-cloud pairs whose cloud endpoints have different squared heights. Using the full cloud gives an upper bound also for any retained subset of rows. The elementary two-term inclusion-exclusion inequality for 0≤u≤1 gives

    ∑_S u_S(d) ≤ 1 + ∑_{S<T} u_S(d)u_T(d)

for each observed distance. For example, realize these numbers as probabilities of independent Bernoulli events and apply Bonferroni's inequality. Distances d=0 are included. Since u_S≤w_S/(2t), the sum of all cross terms over d is at most Q_diff/(8t²). Each unordered row pair contributes twice to the ordered collision count. If D(P) counts positive distances, it follows that

    D(P)+1 ≥ ∑_S ∑_d u_S(d) − Q_diff/(8t²).                     (1)

The count of distances with multiplicity greater than n is at most n(n−1)/(2(n+1)), so R(P) ≥ D(P)−n/2.

## The unequal-height estimate and its assumptions

Let D(P) count all positive distances. If D(P)>n, deleting the at most n(n−1)/(2(n+1)) distances of multiplicity greater than n already gives more than n/2 rare distances. Hence assume D(P)≤n.

Use the unequal-height incidence estimate of Raz, Roche‐Newton and Sharir, from the *proof* of their Theorem 1. Their Theorem 1 as stated assumes D(P)≤n/5. That coefficient supplies the lower bound in their equation (3). We use their upper bound (6) and multiplicity argument, with a different estimate for the degenerate quadruples. The essential hypotheses and calculations follow. [Primary source, equations (1), (2), (5), (6), pages 3 through 6](https://arxiv.org/pdf/1410.1654)

For an ordered pair of cloud points p,q with p_y²≠q_y², the locus of anchor abscissas (a,b) satisfying |(a,0)−p|=|(b,0)−q| has equation

    (a−p_x)²−(b−q_x)² = q_y²−p_y².

This is nondegenerate. There are at most n² curves with multiplicity and m² anchor pairs. Their equation (6), from the weighted pseudo-parabola incidence theorem, bounds their incidence count by

    Q_diff ≪* k^(1/3) m^(4/3) n^(4/3)
             + k^(2/11) m^(12/11) n^(18/11) + k m² + n²,

where k is the maximum multiplicity of one curve and the star suppresses powers of log n. When there are no such curves Q_diff is zero. Otherwise a coincident collection of k has identical p_x, q_x, and q_y²−p_y². Each prescribed q allows at most two choices of p. Therefore a vertical line contains at least k/2 points. Translate that vertical line to x=0, preserving the anchor axis. For its set of ordinates B we have |B²|≥|B|/2, where B² comprises squared values. The squared distances from B to the anchors give |A²+B²| ≤ D(P)+1 and |A−A| ≤ 2D(P)+1. Applying their Theorem 4 to U=A, f(x)=x², V=B² yields

    |A−A|⁵ |A²+B²|⁶ ≫ m¹¹ |B²|³ / log² m.

Since D(P)≤n, this proves k ≪* (n/m)^(11/3). No maximum-line occupancy hypothesis is used in this calculation. Substitution gives

    Q_diff ≪* m^(1/9)n^(23/9) + m^(14/33)n^(76/33)
             + n^(11/3)m^(−5/3) + n².

The four terms are o(m²n) when m≥n^(43/52+δ). Their individual exponent thresholds are 14/17, 43/52, 8/11 and 1/2. They are o(m³) when m≥n^(76/85+δ), with thresholds 23/26, 76/85, 11/14 and 2/3. They are o(m⁵/n²) when m≥n^(142/151+δ), with individual thresholds 41/44, 142/151, 17/20 and 4/5. Fixed positive δ absorbs any fixed power of log n in all three comparisons.


## Apply the bound

**Arbitrary point sets, using two horizontal anchors.** In the direction of the given line take a fullest horizontal row of size M≥m. Call a row large if it has at least M/3 points. Let H denote the total number of points in large rows. All uses of Q_diff in this argument refer to the full point set. For either anchor chosen below, its size is at least M/3, so the first threshold gives Q_diff=o(M² n/log² n), absorbing the fixed factor and logarithm in the power slack. Set t=floor(M/log n). For sufficiently large n this qualifies in (1) for both anchors.

First anchor on the fullest row of size M. At each absolute height including zero, retain the more populated row, writing s for its size and b≤s for the other size (zero when no other row exists). Let l be the total number of points on small rows in that group, including a retained small row. For every group b+l ≤ M. In a group consisting only of small rows, b+l=s+2b<M. In a group with exactly one large row, b+l=2b<2M/3, and in a group of large rows b+l=b≤M. The convention b=0 works also at the anchor.

For s≥M/6, the mass on the retained row is at least (M+s−t)/2 ≥ (s+b+l)/2−t/2. There are at most 6n/M such groups. For t≤s<M/6, the whole group is small and b+l≤3s<M/2, so (M+s−t)/2 ≥ (s+b+l)/2. For s<t, the mass is at least Ms/(2t)≥2s≥(s+b+l)/2. Summation gives mass at least

    [n+(n−H)]/2 − 3nt/M = n−H/2−o(n).

All retained rows have different absolute heights. Equation (1) and Q_diff/t²=o(n) therefore give D(P)≥n−H/2−o(n).

Second, anchor on the highest large row, whose size M' is at least M/3. Retain only large rows. They are all on the same side of this anchor, including the anchor itself, so their absolute heights are distinct. For every such row s≥M/3≥t and M'≥s/3, giving mass at least (M'+s−t)/2 ≥ (2/3)s−t/2. There are at most 3n/M large rows. Equation (1) now gives D(P)≥2H/3−o(n). The maximum of n−H/2 and 2H/3 over these two lower bounds is always at least 4n/7. The expressions coincide when H=6n/7. Subtract at most n/2 heavy distances. This proves the first claim.

**Arbitrary point sets.** Replace the initial line by a fullest line, with M≥m points. Work with it as the anchor and use M for m in (1) and in the unequal-height estimate. Each parallel row has size at most M. Retain the anchor row and, independently at each positive absolute height, retain the more populous of the two rows. If both have the same size, retain either. The number of retained points N is at least M+(n−M)/2=(n+M)/2.

For s≥t and s≤M, (M+s−t)/2≥(1−t/(2M))s, since their difference is (M−s)(1−t/M)/2. For s<t, Ms/(2t)≥s. Hence ∑u on the retained rows is at least N−tn/(2M). Take t=floor(M²/(n log n)), which tends to infinity and is at most M/2 for all sufficiently large n. The cost tn/(2M) is o(M). At the assumed size Q_diff/t²=o(M) by the third comparison in the preceding section (the extra log² n is absorbed by the fixed δ). Thus (1) gives D(P)+1 ≥ n/2+(1/2−o(1))M. After removal of the heavy distances and the possible zero, this yields the claimed lower bound also for m.

**Separated heights, bounded row sizes.** Use every row. Take t=floor(m/log n), so t→∞, t/m→0 and Q_diff/t²=o(n) at the first threshold. For s≥t, (m+s−t)/2 ≥ [1+(1−t/m)/C]s/2. For s<t the bound ms/(2t)≥s suffices because C≥1. Summing (1) gives D(P)≥(1/2+1/(2C)−o(1))n. Subtracting the at most n/2 heavy distances proves the result.

**Separated heights, unrestricted row sizes.** Again use every row and t=floor(m/log n). For s≥t, the mass bound is s/2+(m−t)/2. For s<t, the mass is at least s/2. The anchor row itself has s=m≥t, so the total mass is at least n/2+(m−t)/2. At the second threshold Q_diff/t²=o(m). Substitution into (1) gives R(P) ≥ (1/2−o(1))m.

## Scope and numerical checks

For example, suppose one point in ten lies on a single line. As the point set grows, the first bound gives at least (1/14−o(1))n distances of multiplicity at most n, regardless of the spacing on the line or where the other nine tenths lie. The unrestricted question of Erdős and Pach includes sets with no three collinear points and remains open. The exponent 43/52 and the estimate for unequal-height coincidences come from Raz, Roche-Newton and Sharir. The counting argument above treats coincidences at equal heights. [Erdős problem 132](https://www.erdosproblems.com/132) · [Raz, Roche-Newton and Sharir](https://arxiv.org/abs/1410.1654) · [Related multiplicity results](https://arxiv.org/abs/2505.04283)

Run `python3 check_rows.py` using Python's standard library. The script checks the finite counting inequalities over 8,190 subsets of two small grids, with 12,828 anchor and cap choices. It also tests 887 two-anchor choices on 300 larger seeded configurations. These checks exercise the counting argument on finite examples. This note uses the published incidence estimate and a written proof for the asymptotic result. The separate Lean file verifies the integer conic lemma in the [arithmetic-row proof](Proof.md). Both notes were developed with AI assistance and are submitted for mathematical review.
