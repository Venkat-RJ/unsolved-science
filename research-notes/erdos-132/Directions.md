# Many rare distances in polynomial-size integer grids

Let $P$ be a set of $n\ge2$ distinct points in the Euclidean plane. Call a positive distance **rare** if it occurs between at least one and at most $n$ unordered pairs of points in $P$. Write $R(P)$ for the number of rare distances.

**Theorem.** Fix $C>0$. For every $\varepsilon>0$ and all sufficiently large $n$, every $n$-point subset of $[0,n^C]^2\cap\mathbb Z^2$ determines at least $n^{1-\varepsilon}$ rare distances. The same conclusion holds for any point set taken into such a grid by a similarity.

Erdős and Pach asked whether the number of rare distances tends to infinity for every planar point set. Their question remains open in that generality. Clemen, Dumitrescu and Liu prove a second rare distance under convexity and other hypotheses. They also find many distances of high multiplicity in the full square grid. The theorem here bounds how many distances have low multiplicity in every subset of a grid of polynomial side length. [Problem 132 and original references](https://www.erdosproblems.com/132) · [Clemen, Dumitrescu and Liu](https://arxiv.org/abs/2505.04283)

## A bound in terms of directions

For each realized length $d$, count the different **unoriented** directions of the segments of length $d$ in $P$. Let $h$ be the maximum of these counts over all realized lengths. Call a realized length heavy if its multiplicity exceeds $n$.

If $d$ is the largest heavy length and its multiplicity is $m$, then at least

$$
\left\lceil\frac{\lceil m/h\rceil-1}{h}\right\rceil
$$

distinct lengths are greater than $d$, and every one of them is rare. In particular the same lower bound holds for $R(P)$ with $m$ replaced by $n+1$. If there is no heavy length, then $R(P)\ge\lceil(n-1)/h\rceil$.

**Proof.** Some direction of the $m$ segments of length $d$ occurs at least $\lceil m/h\rceil$ times. Orient all those segments by the same displacement vector $v$. Their starts form a set $S$ of that size or larger. Choose $x\in S$ minimizing $v\cdot x$. For any other $y\in S$, the point $y+v$ belongs to $P$, and

$$
|(y+v)-x|^2=d^2+2v\cdot(y-x)+|y-x|^2>d^2.
$$

These endpoints $y+v$ are distinct and lie in the open half-plane $v\cdot(z-x)>0$. For a fixed distance from $x$, a line through $x$ meets the corresponding circle in two antipodal points. At most one is in this open half-plane. Thus any one distance accounts for at most $h$ endpoints. The bound follows by counting the $|S|-1$ endpoints, and maximality of $d$ gives their lengths' rarity in the full point set.

If there is no heavy length, choose a linear functional taking distinct values on $P$ and let $x$ minimize it. The other $n-1$ points lie in one open half-plane through $x$. The same count from $x$ yields at least $\lceil(n-1)/h\rceil$ distinct lengths. All are rare.

## The lattice estimate

For $P\subseteq[0,L]^2\cap\mathbb Z^2$, every squared length $k$ is an integer between 1 and $2L^2$. The number of unoriented directions at that length is at most $r_2(k)/2$, where $r_2(k)$ counts ordered signed integer solutions of $a^2+b^2=k$. The factor of two identifies $(a,b)$ with $(-a,-b)$.

Write $\tau(k)$ for the number of positive divisors of $k$. Unique factorization in the Gaussian integers gives $r_2(k)\le4\tau(k)$. Indeed, in $z\bar z=k$ a rational prime $p\equiv1\pmod4$ splits, so its exponent $e$ in $k$ permits $e+1$ choices for the exponents of the two Gaussian primes in $z$. A prime $p\equiv3\pmod4$ requires even $e$ and then gives one choice. The ramified prime 2 also gives one choice. The four units contribute a factor of four.

For each $t>0$, $\tau(k)\le A_t k^t$ uniformly in $k$. For primes $p\ge 2^{1/t}$ use $e+1\le2^e\le p^{te}$. For each of the finitely many smaller primes, $\sup_{e\ge0}(e+1)/p^{te}$ is finite. Their product gives $A_t$.

Thus $h\le2\max_{1\le k\le2L^2}\tau(k)=n^{o(1)}$ uniformly for $L\le n^C$, with $C$ fixed. In the heavy case the direction bound gives $R(P)\ge(n+1-h)/h^2$, and in the other case it gives $R(P)\ge(n-1)/h$. Both imply the theorem.

## Finite check and scope

The companion script enumerates every subset of size at least two of the $1\times12$, $2\times6$ and $3\times4$ grids and counts exact unordered pairs. Of the 12,249 subsets, 412 contain a heavy length. Each of these passes the bound for the number of lengths above its largest heavy length. The other 11,837 pass the no-heavy bound. Run the script with Python 3.

This note was developed with OpenAI Codex assistance. It gives a written proof for a restricted family. The finite check illustrates the counting inequality. No claim of priority or prize award is made.
