# Finite penalties still obstruct convergence

Here we keep the **irregular** radial kernel (3) from [the two-dimensional example](model.md), but make **every reference coupling finite** on the binary lattice gas. In particular every configuration including the empty gas is allowed. This argument concerns convergence, without assuming existence of a first-order transition for the modified models.

At each site check the three rules of §1 of [model.md](model.md), using that site as the beginning of the six-position window in the first, the comparison to the row above in the second, and the potential mark in the third. Charge $W$ once if any of the three tests fail. This is a finite-range many-body interaction. Both constant configurations cost $W$ per site. Thus a symmetry up to an affine change in density would have to preserve energy. But the periodic legal row with all stars occupied has zero energy and its complement does not.

**Claim.** For some fixed finite $W>0$, $T>0$ and $\alpha>0$ there is a supporting tangent with exactly two contacts. Nevertheless, even a **single** invariant Gibbs state with chemical potential and density both approaching the mean-field vapor target is impossible along $\gamma=\sqrt2\,3^{-n}$.

## 1. Choosing ordinary reference parameters

Take $W_j=j$, $T_j=1/j$ and $\alpha_j\to1$ positive, with an arbitrarily small generic adjustment of $\alpha_j$ specified below. Write $f_j$ for the reference canonical free energy. Put $c=b+a=2/3$. For all densities,
$$
 f_j\ge -T_j\log2,\qquad f_j(b),f_j(c)\le0.
$$
The second bound uses the two periodic configurations. Moreover if $\rho_j\to\rho\notin[b,c]$ then $f_j(\rho_j)\to+\infty$. Otherwise there would be arbitrarily large squares with density approaching $\rho$, violation fraction approaching zero and boundary fraction approaching zero, using the entropy bound by $\log2$. A subsequence of their uniform spatial translates converges locally to an invariant law supported on the hard constraints, contrary to its density.

For clarity these canonical estimates may use density windows shrinking after volume goes to infinity. For a fixed $j$, the limiting free energy with that convention is lower semicontinuous by inclusion of windows. Its existence follows by periodically repeating independent choices in a large square, allowing a slightly enlarged window and losing at most order $W_j$ times the boundary fraction in the energy per site. Leftover strips in larger squares have vanishing relative area. Thus an upper limit at a wider window is at most the lower limit at a narrower one after passing to arbitrarily large tile sizes. The same argument with two tile populations gives convexity.

At $\lambda$ near $\lambda_*=-7/12$ minimize
$$
             f_j(\rho)-\alpha_j\rho^2/2-\lambda\rho
$$
separately on either side of $(b+c)/2$, including the midpoint. For sufficiently small fixed neighborhood, as $j\to\infty$ the minimizers converge uniformly to $b$ and $c$ respectively. Indeed along a subsequence take limiting $\lambda$ and densities. The previous bounds restrict the latter to $[b,c]$. On each half the corresponding outer endpoint strictly minimizes $-\rho^2/2-\lambda\rho$ by strict concavity and the strict gap at the midpoint. The minimum values thus converge to the endpoint values. The difference of minima changes sign across this neighborhood and is continuous. Hence there are chemical potentials $\lambda_j^*\to-7/12$ with both sides minimizing, for large $j$.

One can ensure exactly two contacts. For fixed $j$ the convex function
$$
  (\lambda,\alpha)\longmapsto
           \max_\rho \{\lambda\rho+\alpha\rho^2/2-f_j(\rho)\}
$$
has in its subgradient every $(\rho,\rho^2/2)$ from a maximizing density. Three distinct ones give a triangle of positive area. The interiors of such subgradients at different parameters are disjoint, since common subgradients lie on an affine line by the two supporting inequalities. Thus at most countably many parameter pairs give triple contacts. Choose $\alpha_j$ within $1/j$ of one avoiding their second coordinates. This proves the double tangent assertion with $\rho_{-,j}^*\to b$ and $\rho_{+,j}^*\to c$.

The supporting line is also a tangent in the derivative sense. At fixed finite couplings and positive temperature the reference pressure is strictly convex in its chemical potential on every compact interval. In finite volume its second derivative is the variance of the total particle count divided by $T_j$ times volume. Condition on all but a fixed positive fraction of sites spaced beyond the interaction range. Their conditional bits are independent with variances uniformly bounded below on this interval. This gives uniform strict convexity, inherited by the limit. The pressure is the supremum of chemical potential times density minus $f_j$, by partitioning the sum into finitely many density windows and then shrinking them. By convexity of $f_j$ any corner at an interior density would give a linear segment of pressure. Both contacts are interior for large $j$.

## 2. A uniform pressure gap

Suppose such convergence of a vapor branch were possible for infinitely many of these fixed models. Diagonalize along $\gamma_j=\sqrt2\,3^{-n_j}\to0$ to obtain translation-invariant Gibbs states with $\lambda_j\to-7/12$ and densities $\rho_j\to b$. In this section abbreviate $J=J_{\gamma_j}$, setting $J(0)=0$, and write $\nu_j$ for the one-site probability of a rule violation. Let $p_j$ be pressure in energy units at these parameters. Then
$$
 p_j\le T_j\log2-W_j\nu_j+\lambda_j\rho_j+
                  \frac{\alpha_j}2 E[\eta_0(J*\eta)_0].            \tag{9}
$$
Indeed average the finite-volume identity for log partition function, expected energy and conditional entropy over the exteriors of the Gibbs state. For each fixed $j$ the finite range and finite couplings make boundary contributions negligible in the thermodynamic limit. The limit exists by the same tiling estimate with no density restriction. A lower bound follows from any deterministic periodic configuration. In particular using the legal all-stars-occupied pattern gives a bounded lower bound, so $\nu_j=O(1/W_j)$ by (9).

Define $F_x$ to equal $\eta_x$ if there is a mark at $x,x+e_1$ or $x+2e_1$, and zero otherwise. On every legal configuration this is the indicator of the three fixed ones. Then $0\le F\le\eta$, and $E F_0\to b$ since every local subsequential limit satisfies all the rules. We need the stronger statement
$$
                         E\,|(J*F)_0-b|\to0.                        \tag{10}
$$
Fix $m\ge1$. Discard the points with $v\in3^m\mathbb Z^2$, which cost limsup mass at most $(7/4)9^{-m}$ as in (4). On the remaining points the multiplier in (3) is periodic in the first coordinate with period $3^m$ (the discarded set has the same periodicity). Indeed the common power of three dividing both coordinates has exponent below $m$, and the two residual coordinates modulo three are determined. Group each row into consecutive intervals of length $2\cdot3^m$. Replace $\phi_0(\gamma_j |v|)$ on each interval by its value at the first point. The summed absolute weight error tends to zero at fixed $m$ by the Lipschitz bound and compact support.

On a legal interval with enough fixed padding for the local rules, $F$ has pattern $111000$ up to translation. Points with the same multiplier paired at horizontal distance $3^m$ thus have $F$ values summing to one. The probability of failure of this local pattern is $O_m(\nu_j)$ by the union bound on the padded interval. Hence the expected absolute discrepancy from half the retained mass tends to zero, since the total absolute weight is bounded. Let $m\to\infty$ and use $S\to1$. This proves (10).

Now $E(\eta_0-F_0)\to0$ and $J$ is nonnegative of bounded mass. By (10), (9) yields
$$
                     \limsup p_j\le \lambda_* b+b^2/2 .
$$
But (10) holds also for the uniform translate of the periodic configuration with **every star occupied**. Here $Z=\eta-F$ is the star indicator, $E Z_0=a$ and $E[Z_0(J*Z)_0]=aK_0$. Using this pattern in the partition function and (4) gives
$$
 \liminf p_j\ge \lambda_* b+b^2/2
                  +a(\lambda_*+b+1/8)
             =\lambda_* b+b^2/2+a/24 .
$$
This contradiction proves the claim. In fact all sufficiently large $j$ in the chosen sequence have the obstruction. The argument takes thermodynamic limits first. It does not choose a reference interaction depending on the range when testing the convergence assertion.
