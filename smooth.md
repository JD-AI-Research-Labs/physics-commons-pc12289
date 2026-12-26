# A smooth kernel and a hard reference with narrow variable regions

The convergence assertion also fails for a smooth Kac kernel if **general hard finite-range many-body rules** are allowed. The example is in $d=3$. Its reference free energy is convex, and the Kac free energies have the mean-field convex-envelope limit. Yet at any fixed positive range parameter and any chemical potential **all** translation-invariant Gibbs densities lie on one side of $1/2$. The two mean-field contact densities lie strictly on opposite sides.

We take $\alpha=1$ and any nonnegative smooth radial kernel of compact support on $\mathbb R^3$ of integral one. For example, normalize the function $e^{-1/(1-r^2)}$ on $r<1$, extended by zero. Write $J_\gamma(v)=\gamma^3\phi(\gamma |v|)$ off zero, $J_\gamma(0)=0$ and $S_\gamma=\sum_v J_\gamma(v)\to1$. Use unordered pairs and chemical energy $-\lambda\sum\eta_i$. Our reference has energy zero on allowed patterns and infinity on violations. It is stable and translation invariant. The rules can forbid deletion and the empty configuration. The example allows rigid backgrounds, and does not address the usual mixing gas with a short-range repulsion.

## 1. A fixed planar array of labels

First define a shift $X$ of doubly infinite binary sequences. For every $j\ge1$ put $P_j=2^{j+3}$. Require that every interval of $2P_j$ consecutive positions contain a run of $j$ zeros. The forbidden finite words are computably enumerable, so $X$ is effectively closed. Its all-zero sequence is allowed. It also supports a shift-invariant law of one-density at least $3/4$. For each $j$ take an independent uniform offset modulo $P_j$, put zeros on $j$ consecutive positions at that offset in each period, and take ones outside the union of all these zero sets. This has the stated property since $\sum_{j\ge1}j/P_j=1/4$.

We use [Durand, Romashchenko and Shen, Theorem 1](https://arxiv.org/pdf/1003.3103#page=1). Their result gives a finite alphabet and a finite list of local prohibitions in the plane, with a letter map whose outputs are constant along vertical lines and realize exactly the sequences in $X$ as the horizontal coordinate varies. Take the product with an independent copy of the rules turned through a right angle. In the resulting allowed arrays $c_{ij}$ two letter maps have values $u_i,v_j$ with $u,v\in X$, and every such pair occurs. The arrays only specify labels here. We encode them by actual binary occupations below.

In a $2$ by $2$ planar block for label $c_{ij}$, designate its lower left column as **variable** just when $u_i v_j=1$. The other three columns, and that column when not designated, are rigid. Allow any common horizontal shift of this block grid. Let $a$ be the maximum fraction of variable columns in an invariant law on these decorated planar arrays. Here the index of a column is a site of the unit planar lattice. The maximum exists by compactness, since the indicator is local. We have
$$
                       9/64\le a\le 1/4 .
 \tag{S1}
$$
In fact the two one-dimensional laws above can be sampled independently. Equivalently, on each large square of blocks there is a realizable pair with at least $(3/4)^2$ of the positions having $u_i v_j=1$, by expectation. Lift the pair to labels, then take a subsequential limit of spatial averages over the expanded square. This gives the lower bound with the factor $1/4$ from the block area.

In every allowed planar array and for each fixed $R<\infty$, the variable columns can be separated into rectangles of bounded horizontal dimensions with different rectangles more than $R$ apart. Indeed choose $j>R+1$. There are runs of $j$ zero labels in each coordinate with bounded gaps depending on $j$, making entire strips without variable columns. Use the connected stretches of such zero strips as barriers, retaining any intervening rectangles. The bound can depend arbitrarily badly on $R$.

## 2. Encoding by a finite-range binary interaction

We give details to ensure that no auxiliary species, random external fields or nonlocal interactions enter the example. Choose a large odd prime $p$. Assign to each possible pair (planar label, offset in its $2$ by $2$ block) a different periodic binary word $w$ of period $2p$, subject to
$$
 w(-1-z)=1-w(z).
 \tag{S2}
$$
Use primitive words whose rotation classes are disjoint from one another and from the classes of all their complements. There are enough. Of the $2^p$ words satisfying (S2), any with a complementary rotation must satisfy $w(z+p)=1-w(z)$. Indeed the least period is even by balance, hence $2$ or $2p$, and the complementing rotation has order two on this period. In either case the shift by $p$ works. This property forces the first $p$ letters to form a palindrome by (S2), leaving at most $2^{(p+1)/2}$ options. The remaining words have full period, and each orbit of rotations and complementation excludes at most $4p$ choices.

On each rigid column require $\eta(i',j',z)=w(z-\tau)$ for its designated word and a **common** vertical phase $\tau$ modulo $2p$. On variable columns every bit is arbitrary. All phases and block origins are allowed. This is a finite-type rule on $\{0,1\}^{\mathbb Z^3}$. To see this, take a fixed large cube size and forbid every binary cube of that size not occurring in the described family. Choose the size large enough for each defining planar label rule with a margin of several blocks and for adjacent cubes to overlap by at least $2p$ vertical levels and more than a full horizontal block in each direction.

In a filling with every cube allowed, compare witnessing descriptions on two adjacent cubes. In the overlap there is a column rigid for both descriptions, since each has at most one potentially variable position among the four planar parity classes. The $2p$ common bits determine its offset, label and phase, hence the whole grid alignment and vertical phase agree. Every full common block has its label fixed by its three always rigid offsets. Thus full blocks receive globally consistent labels, and every local rule on the labels holds by the choice of cube size. Conversely the described configurations satisfy all these prohibitions. This argument also decodes the interior of a finite, locally legal cube, up to bounded boundary strips. The rule is fixed independently of $\gamma$. Pure particle-hole complementation takes a legal configuration outside the family, since some column would have to be rigid in both descriptions and no complementary rotation is available.

The entire background of labels, offsets and phase is determined even after deleting any finite set of sites. One can decode arbitrarily high on the vertical columns. A finite legal change can therefore alter only variable bits.

## 3. Reference free energy and double tangent

Use free cubes with densities tending to the target, or density windows shrunk after the thermodynamic limit. Define $H(x)=-x\log x-(1-x)\log(1-x)$ with zero endpoint conventions. The reference free energy is
$$
 f_0(T,\rho)=-aT H\left(\tfrac12+\frac{\rho-1/2}{a}\right)
 \quad\text{for }|\rho-1/2|\le a/2,
 \tag{S3}
$$
and is infinite outside. At every interior density the formula also holds with the particle count rounded to the nearest integer.

Indeed, in an $L$-cube there are only $\exp(O(L^2))$ choices for the planar labels, phases and possible boundary strips. The variable fraction $p_L$ in any decoded such cube is at most $a+o(1)$ uniformly. Otherwise averaging its planar labels over translates inside the square and passing to a limit would produce a planar invariant law of higher fraction. Only a vanishing fraction of translates see the boundary in any fixed observation window, so the limiting law is supported on legal arrays. Conversely restrictions of globally legal arrays attain $a+o(1)$ by averaging with a maximizing invariant law.

Rigid columns supply half their sites up to $O(L^2)$ particles in total. At limiting variable fraction $q$ the binomial count of fillings therefore gives entropy per site at most
$qH(1/2+(\rho-1/2)/q)$ when feasible, with value zero at $q=0,\rho=1/2$. This expression is increasing in $q$ on its feasible interval, by concavity of $H$ and its maximum at $1/2$. At $q=a$ the count attains this bound by choosing the number of occupied variable sites. This proves (S3), including the density-window convention at the two endpoints. In particular $f_0$ is already convex and lower semicontinuous. Passing to its convex envelope or recovering it by Legendre transform does not change it.

Fix $T=1/100$, so $4T<a$ by (S1). As for the elementary binary entropy calculation, $f_0-\rho^2/2$ has exactly two contacts with the supporting line of slope $\lambda_*=-1/2$, at
$$
 \rho_\pm^*=\tfrac12\pm a m/2,\qquad
                  m=\tanh(a m/(4T)),\qquad 0<m<1 .
 \tag{S4}
$$
Indeed subtracting $\lambda_*\rho$ makes the function symmetric about $1/2$, a strict local maximum. The derivative gives the displayed equation and its negative and zero solutions, with the positive root unique by strict concavity of $\tanh$ on the positive half-line. The divergent slopes exclude the endpoints.

## 4. A single side of the midpoint at every finite range

Here a Gibbs state satisfies the finite-volume conditional laws on the full binary lattice. Condition on the decoded background, which is measurable outside each finite set. The remaining conditional law is Gibbs on the variable sites, with fixed interactions to the rigid columns. Conversely any such conditional law mixed over allowed backgrounds gives a Gibbs state, since the background cannot be changed by a finite resampling.

At each fixed $\gamma>0$ the conditional law is **unique**. By §1 with $R$ the interaction range, distinct rectangular tubes of variable columns have no interactions with each other. Each tube has a finite horizontal section and extends along $z$. Group consecutive levels into layers of thickness greater than $R$ divisible by $2p$. Their finite alphabet consists of all assignments on the variable sites of one layer. The nearest-layer transfer matrix is strictly positive because there are no constraints on those bits and all pair energies are finite. The rigid background is periodic in $z$, so the same matrix applies at each step. The Perron–Frobenius theorem gives convergence of normalized powers to a rank-one limit after dividing by the Perron root to the appropriate power. Thus boundary effects at both ends vanish on any fixed finite portion, uniformly in the exterior spins at fixed tube and range. Applying this to any finite collection of tubes gives the product law and uniqueness, also among noninvariant conditional laws.

In spins $\sigma=2\eta-1$ the dimensionless uniform field on the full lattice from attraction and chemical potential is
$$
                  h=(\lambda+S_\gamma/2)/(2T).
$$
At $h=0$ combine spin reversal with the reflection $z\mapsto 2\tau-1-z$. Every rigid column is fixed by (S2), while the variable bits are unconstrained. Radial pair couplings are unchanged. By conditional uniqueness the conditional law is invariant under this operation and under translation by $2p$ in $z$. Hence the expected occupation averaged over a period is exactly $1/2$ in **each** column.

At $h>0$ the conditional density in every column averaged over a period is at least $1/2$, and at $h<0$ it is at most $1/2$. Use the monotone coupling of single-site heat-bath updates with the same exterior in finite regions, then uniqueness. On variable columns the inequalities are strict for a nonzero field. For example the single-site conditional mean strictly increases when the field is increased, by an amount bounded below at fixed fields and range for all neighbor assignments. It is nondecreasing in the neighbors. Comparing the two coupled laws and applying the one-site conditional identity proves strictness.

A translation-invariant law has the same density as its average over one vertical period. The inequalities therefore survive **every** invariant mixture over backgrounds. They exclude simultaneous convergence of two Gibbs densities at a common $\lambda(\gamma)$ to the two values in (S4), even if the chemical potentials themselves are unrestricted. This obstruction also holds for any additional selection criterion imposed on the Gibbs states.

In fact the existence question alone has a positive answer in this example with the stated Gibbs convention. For any nonzero $h$, take an invariant background law with zero variable fraction, obtained from the all-zero projections by translation averaging, and another maximizing the variable fraction. Give the vertical phase its uniform distribution. The conditional Gibbs laws are measurable and covariant by their finite-volume construction and uniqueness. Mixing them gives two translation-invariant Gibbs states with different densities by the strict inequality above. No assertion that both maximize thermodynamic pressure is needed.

## 5. The convex-envelope limit still holds

Here are details showing that the obstruction in §4 is consistent with the usual free-energy limit. Use locally legal free cubes of side $L$ and a fixed density window around $\rho$. Take $L\to\infty$ first, $\gamma\downarrow0$ next and shrink the window last. The lower and upper free-energy limits agree with
$$
              \operatorname{conv}\big(f_0(T,\rho)-\rho^2/2\big),
 \tag{S5}
$$
where the notation denotes the lower convex envelope as a function of density. Equivalently, at each interior density one may round the particle count in the large cube as explained below.

Divide the cube into subcubes of side $\ell$ with $\ell\to\infty$, $\gamma\ell\to0$, taking the large-volume limit first. Replace each occupation by its subcube average $r_B$. The error in the attraction per site is $o(1)$ uniformly. Indeed, the oscillation of the kernel on subcube pairs is $O(\gamma^4\ell)$, only $O(\gamma^{-3})$ sites per site contribute, and including and then deleting diagonal terms costs $O(\gamma^3)$. Incomplete subcubes cost a vanishing boundary fraction for fixed $\gamma,\ell$. By $xy\le(x^2+y^2)/2$ the new positive attraction sum is bounded above per site by the volume average of $S_\gamma r_B^2/2$ up to vanishing errors.

For an upper bound on the number of arrays at fixed subcube counts one can ignore the constraints across subcubes. The entropy estimate of §3 applies uniformly, clipping densities at distance $o(1)$ outside its feasible interval to the nearest endpoint. Uniformity follows also by taking a convergent subsequence of any proposed violating densities. There are at most $(\ell^3+1)$ choices of count per subcube. This gives the lower bound (S5) on free energy by convexity after averaging over subcubes.

For the other direction take one or two densities in the feasible interval realizing the convex envelope at $\rho$ and split the cube into horizontal slabs in their proportions. Use one globally legal planar background with variable fraction tending to $a$ for the whole cube. In each positive-volume slab of target density $\rho'$ fill its variable sites uniformly with the number of ones corresponding to fraction $1/2+(\rho'-1/2)/a$, up to rounding. These choices give the entropy in (S3) per slab. The resulting total density tends to $\rho$. At any interior target an $o(L^3)$ count discrepancy can instead be corrected in the slabs with available capacity, without affecting limiting entropies, since the total capacity for either direction is of order $L^3$.

The average over subcubes inside each slab of $|r_B-\rho'|$ tends to zero in expectation in the indicated limits. Indeed the planar variable fractions of those subcubes are at most $a+o_\ell(1)$ uniformly, and their average tends to $a$ since the same background fills each slab to its full height. Hence the average absolute deviation from $a$ tends to zero. Rigid columns have half occupation up to $O(p/\ell)$ locally. Uniform sampling at the prescribed counts gives variance $O(\ell^{-3})$ for each normalized variable contribution by the hypergeometric variance bound. This proves the claimed approximation. The row sum bound on $J_\gamma$ then allows replacement of the subcube averages by the constants $\rho'$ in expected energy per site. The outer boundary and slab interface have negligible interaction cost per site as $L\to\infty$ at fixed $\gamma$. The expected attraction tends to the corresponding average of $(\rho')^2/2$. Jensen's inequality for the uniform trial fillings now gives the matching upper bound on free energy.

Thus even a correct convex-envelope limit for a smooth kernel need not select two approximating densities at one common finite-range chemical potential under these hard local rules.
