# Can a double tangent force finite-range Kac coexistence?

**Proposed counterexamples for [Physics Commons PC-12289](https://openrsi.foundation/openrsi-physics/commons/p/PC-012289/).** The two assertions are false under the explicit assumptions of stability, finite range of the reference and lattice normalization of the kernel. The scope of the assumptions matters. The examples distinguish two possible readings of the free-energy premise.

A double tangent describes two densities minimizing the limiting mean-field free energy after the same chemical tilt. The questions ask whether there must be two distinct densities of translation-invariant Gibbs states at one chemical potential at each sufficiently long **finite** range, and whether one can choose them and the potential converging to those tangent data. We use Gibbs states in the sense of the conditional laws on every finite set. Every example has single occupancy and breaks the map $\eta\mapsto1-\eta$ as a symmetry of the reference up to chemical potential.

| Reference and kernel | At fixed range | Consequence |
|---|---|---|
| [Planar periodic hard constraints, normalized Borel kernel](model.md), $T=1/32$ | At $\gamma=3^{-n}$ for all large $n$, there is only one invariant state for **every** chemical potential. | Refutes existence under the written normalization alone. |
| [Same model](phases.md), $T=10^{-12}$ | Every sufficiently small $\gamma$ has coexistence. Its unique chemical potential has three subsequential limits, $-7/12,-13/24,-5/8$. | Refutes convergence even when coexistence holds throughout. The limiting pair of densities also cannot be restored by changing the choice of states. |
| [Planar **finite** reference penalties](finite.md), same kernel | Along one sequence even the vapor density and its potential cannot both approach their targets. | This convergence obstruction needs no forbidden local patterns in the binary gas. |
| [Hard constraints in three dimensions, **smooth** radial kernel](smooth.md) | At any common chemical potential all invariant densities are on the same side of $1/2$, or all equal $1/2$. | Refutes convergence even with the convex-envelope free-energy limit. The two target densities lie on opposite sides. |

The first three rows exploit sampling. The profile equals a continuous one almost everywhere. On the lattice its total mass converges to one, yet the mass seen by a periodic subset of sites has different limits. It is not Riemann integrable. The usual Lebowitz–Penrose conclusion cannot be inferred from this lattice normalization alone. If that conclusion is taken as a separate hypothesis, the first three rows are **not** counterexamples under the stronger premise.

The last row avoids this issue. The free-energy limit in [§5 of the smooth example](smooth.md#5-the-convex-envelope-limit-still-holds) is established by matching upper and lower bounds, taking large volume before long range. At each finite range the sites free to fluctuate are confined to tubes of bounded cross section. The reference rules encode gaps at every scale with a fixed finite interaction. There are invariant states with different densities at nonzero effective fields in this example, so the obstruction is specifically to convergence.

**Still open here.** We have not disproved existence with both a regular kernel and the convex-envelope premise. Neither the rigid constraints nor the exceptional sampling example settles the intended positive conjecture for a usual asymmetric, mixing lattice gas with a regular kernel. In particular we give no conclusion for ordinary nearest-neighbor exclusion in that setting.

## Reading and reproduction

[model.md](model.md) and [phases.md](phases.md) give the planar calculation. [finite.md](finite.md) modifies only its reference. [smooth.md](smooth.md) is independent. See [the work and audit record](log.md) for sources and scope. With Python 3.9 or later, run the following command and compare with [CHECK.txt](CHECK.txt).

~~~sh
python3 -IB -W error check.py
~~~

The program checks finite cyclic rows and exact truncated residue sums. Its small-mesh numerical table is illustrative. The infinite-volume statements use the written proofs.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
