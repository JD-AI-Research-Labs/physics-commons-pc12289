# A reference with a periodic set of variable sites

In the two-dimensional question take binary occupation, $\alpha=1$ and Boltzmann's constant one. A chemical potential contributes $-\lambda\sum_x\eta_x$. The attraction is summed once per unordered pair of distinct sites.

## 1. The finite-range reference

Use the following hard local rules. In every row mark a position $j$ if its bit and the next bit are $10$.

1. In every six consecutive positions in a row there is exactly one mark.
2. Marks agree vertically between neighboring rows.
3. At a mark $j$ the five bits from $j-2$ through $j+2$ read $11100$.

These rules charge zero when satisfied and infinite energy for a violation. They are translation invariant with finite range, and stable since the energy is nonnegative. They are a general hard many-body interaction. In particular removing a particle can be forbidden. We do not assume that the empty gas must be admissible. Complementation is not a symmetry: a row with four ones in each six-site period has a complement with two, which is forbidden.

The configurations are precisely the six translates of the following pattern. Use residues $0,\ldots,5$ of the horizontal coordinate.
$$
                  1\quad1\quad1\quad0\quad0\quad * .
$$
Each star is an arbitrary independent **choice** of bit in specifying an allowed configuration. Indeed the required mark is at residue two, and either star value creates no further mark. The rules force the entire mark pattern from any one mark. In particular a finite modification cannot change the translate. In each sector all Gibbs specifications therefore reduce exactly to specifications on the stars. A translation-invariant law gives each sector probability $1/6$, and the conditional law in one sector is invariant under the subgroup preserving the stars. Conversely an invariant star Gibbs state gives a translation-invariant Gibbs state by averaging over the six translates. These statements follow by conditioning on the exterior, which determines the sector even outside an arbitrary finite region.

Write $a=1/6$, $b=1/2$ and $\rho=b+a x$. At reference density $\rho$, the fraction of occupied stars is $x$. The canonical free energy per lattice site is
$$
 f_0(T,b+a x)=a T[x\log x+(1-x)\log(1-x)]\qquad (0\le x\le1),       \tag{1}
$$
with $0\log0=0$ and infinite free energy outside the interval. This follows by the binomial count in compatible periodic boxes (sides divisible by six) with only six choices of sector. For open squares the interior is constrained in the same way up to a strip of fixed width on the boundary, of entropy and occupation $O(L)$ for side $L$. Use limiting densities, or shrinking density windows after the thermodynamic limit. Restricting globally allowed words gives the matching lower count. The same formula follows from the reference pressure by a Legendre transform.

For $4T<a$ the function $f_0-\rho^2/2$ has exactly two contacts with its common supporting tangent, at
$$
   \lambda_*=-b-a/2=-7/12,\qquad
   \rho_\pm^*=b+\frac a2(1\pm m(a)),\qquad
                    m(A)=\tanh\!\left(\frac{A m(A)}{4T}\right).     \tag{2}
$$
Here $m(A)$ denotes the strictly positive solution when $A>4T$. Indeed subtracting $\lambda_*\rho$ makes the function symmetric in $x$ about $1/2$, and the derivative vanishes exactly at the solutions with $2x-1$ satisfying the displayed equation. Strict concavity of the positive branch of the hyperbolic tangent gives the unique positive root. The middle critical point is a maximum, the other two are the minima, and the endpoints are excluded by the infinite one-sided slopes.

## 2. A fixed radial kernel

Take
$$
           \phi_0(r)=3(1-r)_+/\pi,\qquad \phi(r)=\phi_0(r) w(r),
               \quad r\ge0 .
$$
The radial function $\phi_0$ integrates to one on the plane. To specify $w$ use a number $z>0$ only when it is rational. Write it uniquely as $3^k A/B$ with integral $k$ and coprime positive integers $A,B$ both prime to three. Define $u(z)\in\{1,2\}$ by reduction of $A/B$ modulo three. This is multiplicative modulo three, and $u(9z)=u(z)$. Set
$$
 w(r)=\begin{cases}
 1/4 & r^2\in\mathbb Q_{>0},\quad u(r^2)=1,\\
 7/4 & r^2\in\mathbb Q_{>0},\quad u(r^2)=2,\\
 1 &\text{otherwise}.
 \end{cases}                                                       \tag{3}
$$
This bounded Borel profile is fixed once and for all, nonnegative, compactly supported, and agrees with $\phi_0$ almost everywhere. It is not Riemann integrable on the support. We check the required **lattice** normalization for every real sequence $\gamma\downarrow0$.

For $v\in\mathbb Z^2\setminus\{0\}$ put $J_\gamma(v)=\gamma^2\phi(\gamma |v|)$ with Euclidean length. Write
$$
  K_j=\sum_{v\ne0:\,v_1\equiv j\bmod 6} J_\gamma(v),\qquad
                      S=\sum_{j=0}^5 K_j .
$$
For each of three types of $\gamma$ we have
$$
\begin{array}{c|ccc}
& S & K_0 & K_3\\ \hline
 \gamma^2\text{ irrational}&1&1/6&1/6\\
 u(\gamma^2)=1&1&1/12&1/12\\
 u(\gamma^2)=2&1&1/4&1/4
\end{array}                                                        \tag{4}
$$
where entries are limits along the respective type, with the last two rows for rational squares.

To verify this let $v=3^j y$ with $y$ nonzero modulo three. Then $|y|^2$ is one modulo three for the four residue pairs with a single nonzero coordinate and two for the other four. At each fixed $j$, the sums of $\gamma^2\phi_0(\gamma|v|)$ on these eight residue classes converge to the same value $9^{-j-1}$ by ordinary Riemann sums. Either horizontal parity bisects each class by the Chinese remainder theorem. The part divisible by $3^m$ in both coordinates has limsup mass at most $(7/4)9^{-m}$, by comparison with $\phi_0$. This permits summing over $j$. For rational squares the two multipliers average to one, proving $S\to1$; for irrational squares all are one. Including $v=0$ changes the normalization by $O(\gamma^2)$.

When $v_1$ is divisible by three, the part with $j\ge1$ has limiting mass $1/9$. The other two residues with $v_1=0$ modulo three and $v_2\ne0$ modulo three have total mass $(2/9)$ times the multiplier for $u(\gamma^2)$. Halving the total by parity gives $K_0$ and $K_3$ as in (4). In particular the normalization in the question does not ensure the normalized masses of individual sublattices.

## 3. Exact reduction at fixed range

The star sites form a translate of $6\mathbb Z\times\mathbb Z$. The attraction to fixed occupied columns at a star is $K_1+K_2+K_3$. The attraction to other stars has row sum $K_0$. In variables $\sigma=2\eta-1$ on the stars the Gibbs weight is ferromagnetic Ising with dimensionless pair couplings $J_\gamma(v)/(4T)$ and uniform dimensionless field
$$
       h=\frac{\lambda+K_1+K_2+K_3+K_0/2}{2T}
        =\frac{\lambda+(S+K_3)/2}{2T},                            \tag{5}
$$
using $K_j=K_{6-j}$ with residues modulo six. This calculation is within each sector, with exactly the same field in all sectors.

**First counterexample.** Fix $T=1/32$. The tangent in (2) exists, but for $\gamma=3^{-n}$ with $n$ sufficiently large, $K_0/(4T)<1$ by (4). There is a unique star state for **every** field. Indeed the change of a single neighbor changes the one-site conditional probability by at most $J_\gamma(v)/(4T)$ by the Lipschitz bound for the hyperbolic tangent. In a finite box update the two extreme boundary samples by common random numbers at a uniformly selected site and use a stationary coupling. At each interior site the discrepancy probability is at most the sum of those neighbor bounds times their discrepancy probabilities. Iterate up to the number of interaction steps to the exterior. The result is bounded by the corresponding power of $K_0/(4T)$, tending to zero at every fixed site. All boundary conditions lie between the extremes by the same ordered updates. This proves uniqueness. Consequently there is only one translation-invariant Gibbs state in the original model and no density coexistence at any chemical potential along this sequence.

For a second, lower temperature, [the phase argument](phases.md) proves coexistence for every sufficiently small $\gamma$ and shows that the requested convergence still fails.
