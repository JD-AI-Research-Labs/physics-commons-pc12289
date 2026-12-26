# Coexistence with different subsequential limits

Use [the reference, kernel and notation (1)–(5)](model.md). Fix $T=10^{-12}$ and take $\gamma$ sufficiently small. We prove that the chemical potential for two different densities exists, is unique, and equals
$$
                          \lambda_\gamma=-(S+K_3)/2 .               \tag{6}
$$
In particular its subsequential values from (4) are $-7/12,-13/24,-5/8$. Moreover along each type of mesh with limiting $K_0=A$, the densities of the two states obtained from plus and minus on the stars approach
$$
                         b+\frac a2(1\pm m(A)).                     \tag{7}
$$
All three types occur, for instance with $\gamma=3^{-n}\sqrt[4]2$, $3^{-n}$ and $\sqrt2\,3^{-n}$ respectively. We also exclude restoring the requested two limiting densities by choosing different states.

## 1. Why the field must vanish

We include the finite-range Lee–Yang argument to specify its use after the anisotropic lattice reduction. Fix $\gamma$ and work on the lattice of stars with $c_{ij}=J_\gamma(j-i)/(4T)\ge0$. At a nonzero uniform field $h$ there cannot be translation-invariant states with different spin means. Here translations are those of the star lattice.

On a finite free box put a variable $z_i$ at each vertex, charged for a minus spin. The partition polynomial with the all-plus weight removed has no zero for $|z_i|<1$ at every vertex. To see this start with independent variables at edge ends and factors $1+t(z+w)+zw$, $t=e^{-2c_{ij}}\le1$. These do not vanish in the bidisc since $|1+tz|\ge|t+z|$. In a multiaffine zero-free polynomial contract the variables $z,w$ at two copies of a vertex by sending $A+Bz+Cw+Dzw$ to $A+Dv$. With other variables fixed inside their discs, the diagonal quadratic has no roots inside the disc, hence $|D|\le|A|$ and $A\ne0$. Contraction preserves nonvanishing and retains only terms with matching spin choices. Repeat at each vertex, including factors $1+z_i$ for isolated sites. This proves the assertion. Spin reversal places all zeros of the uniform-variable polynomial on the unit circle.

At $h>0$ the uniform variable is $e^{-2h}$. The normalized log of the polynomial has Taylor coefficients of order $k$ bounded in modulus by $1/k$, from its roots and degree equal to volume. The all-plus factor has affine logarithm. Therefore the infinite-volume pressure is analytic at positive real field, by compact convergence of subsequences and uniqueness of the real pressure limit. For fixed interaction range the pressure limit follows by tiling a large box by smaller ones, the omitted interaction divided by volume being $O(1/\text{tile side})$ plus a vanishing boundary fraction. All fixed exterior conditions have the same limit by the same surface estimate. For any translation-invariant Gibbs state, apply the tangent inequality for the log partition function at fixed exterior spins and average over those spins. Dividing by volume and passing to the limit puts the mean spin between the left and right pressure derivatives. Thus it is unique there. Use spin reversal for $h<0$. Equation (5) now implies necessity of (6).

## 2. A large connected fraction at zero field

Take plus boundary conditions on the stars at $h=0$. Recall briefly the cluster coupling. Expand each edge Boltzmann factor as a constant times $(1-p)+p\,\mathbf1_{\sigma_i=\sigma_j}$, where $p=1-e^{-2c_{ij}}$. After summing spins each component avoiding the wired plus boundary receives a factor two. Boundary-connected vertices have plus sign, and all other components receive independent fair signs. Conditional on the other edges the opening probability is at least $p/(2-p)=\tanh c_{ij}$. Sequential conditional sampling thus dominates an independent bond system with those probabilities.

In star coordinates $(i,j)\mapsto(6i,j)$, tile by squares of side $l=\lfloor(100\gamma)^{-1}\rfloor$, with $n=l^2$ vertices per block. Any two distinct vertices in the same or neighboring blocks have physical separation below $1/(2\gamma)$. By (3) the independent bond probabilities between all these pairs are at least
$$
             p_0=\frac{3\gamma^2}{64\pi T}
$$
for small enough $\gamma$, by $\tanh x\ge x/2$ near zero and $\phi_0\ge3/(2\pi)$ on that interval. In particular $n p_0>10^5$ since $l\ge(200\gamma)^{-1}$ for sufficiently small $\gamma$.

With probability at least $1-e^{-c n}$ a block has an internal connected component of more than $(1-\epsilon)n$ vertices, with $\epsilon=10^{-3}$. Otherwise there is a cut of size between $\epsilon n$ and $(1-\epsilon)n$ on the smaller or larger side, with all crossing bonds closed. Indeed use a component of such size or accumulate small components until the lower bound is reached. The union bound costs at most $2^n\exp[-p_0\epsilon(1-\epsilon)n^2]$. Between the selected large components of two neighboring good blocks the probability of missing a link, conditional on their internal edges, is at most $\exp[-p_0(1-\epsilon)^2 n^2]$.

Consequently any specified block has its large component connected to infinity with probability at least $1-C e^{-c' n}$ in the independent system. Here is a justification of the contour estimate. Declare a coarse bond open when both blocks have large components and these are joined. Closed bonds have probability at most $C e^{-c n}$ and bonds with disjoint endpoints are independent. If the origin block is not connected to infinity, a dual circuit of closed bonds surrounds it, by tracing the exterior boundary of its finite cluster on the square grid. Among $k$ distinct bonds at least $k/7$ have pairwise disjoint endpoints, by greedy choice. There are at most $C k^2 4^k$ possible circuits of length $k$ around a specified block. Summation gives the claim.

The infinite connection implies a path to the exterior in every sufficiently large finite box. The finite plus coupling thus gives, in the infinite plus state, probability at least $1-C e^{-c'n}$ that at least $(1-\epsilon)n$ spins in the specified block are plus. Existence and translation invariance of that state follow by the ordered finite-volume heat-bath couplings, using that plus exterior gives an upper bound on every other exterior condition. The minus state is its spin reversal. These two states have opposite nonzero mean, proving coexistence at (6) after the translate average.

## 3. Identification of the two limiting densities

For clarity define the local average on the star lattice by
$$
       M_i=\frac1{K_0}\sum_{j\ne i}J_\gamma(j-i)\sigma_j,\qquad
       t_\gamma=K_0/(4T).
$$
Uniformly in star sites in the plus state, $\Pr(M_i<1/2)\to0$. Indeed the interaction neighborhood meets only a bounded number of blocks since $l$ is of order $1/\gamma$. Together these contain at most $9/\gamma^2$ star sites for small $\gamma$. Use §2 on every such block. Since $\max J_\gamma\le 2\gamma^2$ and $K_0\ge 1/13$ for small $\gamma$, the weighted fraction of minus spins is at most $18\epsilon/K_0<1/4$ on success.

Set $R_j=\sigma_j-\tanh(t_\gamma M_j)$. The one-site conditional law gives $E(R_j\mid\sigma_{j^c})=0$. For distinct $j,k$, the derivative bound on the hyperbolic tangent gives
$$
                  |E R_j R_k|\le C J_\gamma(k-j)/T .
$$
Indeed subtract the version of $R_k$ with $\sigma_j$ set to one from $R_k$ before pairing it with $R_j$. Thus
$$
            M_i-\frac1{K_0}\sum_{j\ne i}J_\gamma(j-i)
                               \tanh(t_\gamma M_j)\to0             \tag{8}
$$
in mean square uniformly in $i$, since the diagonal contribution uses the maximum normalized weight and the off-diagonal contribution is $O(\gamma^2/T)$ at fixed $T$.

Along a sequence in (4), let $t=A/(4T)$. Starting with the interval $[1/2,1]$, apply $x\mapsto\tanh(tx)$ repeatedly to both endpoints. After each fixed number of steps the distance of $M_i$ from that interval tends to zero in mean, uniformly in $i$. This follows inductively from (8), using the convex averaging weights, the Lipschitz bound and $t_\gamma\to t$. The two endpoints tend to the same positive fixed point since $\tanh(t/2)>1/2$ and the map is increasing and strictly concave on the positive half-line. Therefore $M_i$ tends to $m(A)$ in mean. Translation invariance gives $E\sigma_i=E M_i$. This proves (7).

Along $\gamma=3^{-n}$, $A=1/12<a$. Strict monotonicity of the positive root in (2) gives $m(1/12)<m(a)$. Every Gibbs state on the stars at zero field is stochastically between the plus and minus states, by conditioning in finite boxes and taking the limit. The resulting maximal density gap therefore has limit $a m(1/12)$ along this sequence, strictly smaller than $\rho_+^*-\rho_-^*$. Hence no alternative choice of two states can have the proposed limiting pair. The failure of convergence here holds despite coexistence for every sufficiently small range parameter.
