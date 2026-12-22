# Approximate purification with unequal pure supplies

[Model](model.md) · [Exact allocation](exact_frontier.md) · [Joint return](exact_joint_return.md) · [Balanced converse](converse.md) · [Verification](../verification/README.md#unequal-approximate-converse)

For positive pure-copy supplies, a fixed useful approximation is controlled by the product of the two source sizes. The converse below allows every successful quantum processor and approximate, mixed accepted outputs. Together with the existing polar construction, it proves a necessary and sufficient allocation threshold even when all unused pure specimens are included in the fidelity test.

## Task and finite converse

Fix $`d\ge2`$ and integers $`n,m\ge0`$. The supplied state and target are

```math
v_{n,m}(\psi)=|\psi\rangle^{\otimes n}|\psi^*\rangle^{\otimes m},
\qquad
T_\psi=\frac{|\mathrm{vac},\mathrm{vac}\rangle+|\psi\rangle|\psi^*\rangle}{\sqrt2}.
```

The unknown unit vector belongs to the known $`d`$-dimensional signal space. Conjugation uses the supplied basis. No source environment, preparation unitary, reflection or classical description of $`\psi`$ is supplied. All $`n+m`$ pure specimens are counted, including discarded registers. The processor may use arbitrary collective operations, ancillas, quantum memory and adaptive instruments. Combining every accepting outcome gives a completely positive trace-nonincreasing map $`\Lambda`$.

With normalized Haar measure on the unit sphere, define

```math
\sigma_\psi=\Lambda(|v_{n,m}(\psi)\rangle\langle v_{n,m}(\psi)|),
\qquad
p=\int\mathrm{Tr}\sigma_\psi\,d\mu(\psi),
\qquad
f=\int\langle T_\psi|\sigma_\psi|T_\psi\rangle\,d\mu(\psi).
```

Thus $`p`$ is average success and $`f/p`$ is success-weighted average conditional **squared fidelity** when $`p>0`$. Worst-case success and conditional fidelity imply these average guarantees. Put $`M=\max(n,m)`$, $`k=\min(n,m)`$ and

**Equation (A1).**

```math
\begin{aligned}
p_{n,m}^{\mathrm{top}}
&=\frac{\Gamma(d+n-1)\Gamma(d+m-1)}
{\Gamma(d-1)\Gamma(d+n+m-1)},
&\delta_{n,m}&=1-p_{n,m}^{\mathrm{top}},\\
\lambda_{n,m}
&=1-\frac{(n+d-1)(m+d-1)}{(n+m+d-1)(n+m+d)}.
\end{aligned}
```

The gamma expression is one when either supply is zero. All these quantities depend only on the known dimensions and caps.

**Theorem 1: finite unequal-supply converse.** Every successful processor above obeys

**Equation (A2).**

```math
\boxed{
f\le\left(\frac12+\frac{\sqrt{\lambda_{n,m}}}{2}\right)p
+\sqrt{\delta_{n,m}p}.
}
```

For $`n=m=N`$, this is exactly the [balanced finite converse](converse.md#2-finite-copy-theorem). The proof below derives it directly for unequal supplies; padding the smaller pool would lose the allocation information.

## Charged amplitude spaces

Exchange the two pools if needed so that $`n\ge m`$, and set $`r=n-m`$. Let $`\mathcal H_{a,b}`$ denote restrictions to the unit sphere of polynomials harmonic under $`\sum_i\partial_{z_i}\partial_{w_i}`$, homogeneous of degree $`a`$ in $`z`$ and $`b`$ in $`w`$. The scalar coordinates of any linear image of $`v_{n,m}(\psi)`$ belong to

**Equation (A3).**

```math
\mathcal L_{r,k}=\bigoplus_{j=0}^k\mathcal H_{r+j,j}.
```

These are spaces of functions on the unit sphere, with phase character $`e^{\mathrm{i}r\theta}`$. They need not be functions on rays when $`r>0`$, although their squared norms and all physical probabilities are phase invariant. The Fischer decomposition, irreducibility, dimensions $`h_j`$ and Jacobi normalization are derived in the [unequal harmonic account](exact_frontier.md#unequal-harmonic-sectors-and-orbit-weights), using the standard complex harmonics of [De Bie–Sommen–Wutzig](../references/RELATED_WORK.md#covariant-conversion-and-harmonic-analysis).

Fix $`s=\langle\psi|\phi\rangle`$, $`t=|s|^2`$ and

```math
Q_j(t)=\frac{P_j^{(d-2,r)}(2t-1)}{P_j^{(d-2,r)}(1)}.
```

There are two conjugate kernel conventions to keep distinct. The input **tensor Gram kernel** is $`s^rt^k`$, and its sector kernels are $`s^rQ_j(t)`$. The projection kernel acting on amplitude functions in $`\mathcal H_{r+j,j}`$ is instead

**Equation (A4).**

```math
K_j(\psi,\phi)=h_j\overline s^{\,r}Q_j(t),
\qquad
(\Pi_j a)(\psi)=\int K_j(\psi,\phi)a(\phi)\,d\mu(\phi).
```

Indeed, a function-basis sum has the orientation $`\sum_\alpha Y_\alpha(\psi)\overline{Y_\alpha(\phi)}`$. Its phase in the first argument is positive, whereas $`s=\langle\psi|\phi\rangle`$ has negative phase there. Complex conjugation exchanges the two charged harmonic spaces; it does not preserve either one separately at nonzero charge. Defining the amplitude space directly in (A3) avoids using the balanced proof's charge-zero conjugation shortcut.

Let $`P_j`$ be the corresponding orthogonal tensor-sector projections. The top tensor weight is independent of $`\psi`$ and equals $`p_{n,m}^{\mathrm{top}}`$ in (A1), by the exact orbit-weight calculation. Consequently every contraction $`D`$ from the symmetric input space to any environment satisfies

**Equation (A5).**

```math
\int\|D(I-P_k)v_{n,m}(\psi)\|^2d\mu(\psi)
\le\delta_{n,m}.
```

The coordinates of $`DP_j v_{n,m}(\psi)`$ lie in the function space $`\mathcal H_{r+j,j}`$. This follows by viewing a coordinate of $`D`$ as a linear functional on tensors and restricting its Fischer-sector polynomial to the sphere. It does not require $`D`$ to commute with the group action. Distinct harmonic sectors are Haar-orthogonal.

## Multiplication leakage at nonzero charge

Define $`\chi(\psi)=\psi\otimes\psi^*`$ and the isometry $`(\mathsf M a)(\psi)=\chi(\psi)a(\psi)`$. Function projections act on every signal-pair coordinate. For every $`a\in\mathcal H_{r+k,k}`$,

**Equation (A6).**

```math
\|\Pi_{k+1}\mathsf M a\|_2^2=A_k\|a\|_2^2,
\qquad
\|\Pi_{\le k}\mathsf M a\|_2^2=(1-A_k)\|a\|_2^2,
```

where the projections retain the same phase charge $`r`$ and

```math
A_k=\frac{(k+d-1)(k+r+d-1)}{(2k+r+d-1)(2k+r+d)}
=1-\lambda_{n,m}.
```

**Proof.** Multiplication by $`\psi_i\overline\psi_j`$ raises both polynomial degrees by one, so there are no harmonic sectors above $`k+1`$. The positive operator $`(\mathsf M|_{\mathcal H_{r+k,k}})^\dagger\Pi_{k+1}(\mathsf M|_{\mathcal H_{r+k,k}})`$ commutes with the unitary action. Irreducibility makes it a scalar. Trace it in an orthonormal basis of the top amplitude space. The component sum of the two signal-pair vectors is $`t`$, while the two opposite-charge projection kernels in (A4) contribute $`t^r`$. Thus the trace is

```math
h_kh_{k+1}(d-1)\int_0^1
 t^{r+1}(1-t)^{d-2}Q_k(t)Q_{k+1}(t)\,dt.
```

Charged Jacobi orthogonality says

```math
(d-1)\int_0^1t^r(1-t)^{d-2}Q_i(t)Q_j(t)\,dt
=\frac{\delta_{ij}}{h_j}.
```

The coefficient of $`Q_{k+1}`$ in $`tQ_k`$ is the ratio of their leading coefficients, equal to $`A_k`$ above. The trace is therefore $`h_k A_k`$. The retained scalar is $`1-A_k`$ because $`\mathsf M`$ is an isometry. This also proves (A6) for vector-valued amplitudes by expansion in an orthonormal environment basis. $`\square`$

## Arbitrary processors and the coherence bound

Represent the entire success branch by a Stinespring contraction $`V`$, with the environment retaining every discarded record. Write its two relevant output amplitudes as

```math
Vv_{n,m}(\psi)
=|\mathrm{vac},\mathrm{vac}\rangle a(\psi)+b(\psi)+c(\psi),
```

where $`b`$ lies in the signal-pair output sector and $`c`$ in sectors orthogonal to the target. Put $`A=\|a\|_2^2`$ and $`B=\|b\|_2^2`$, so $`A+B\le p`$. Expanding the target overlap gives

```math
f=\frac12\|a+\mathsf M^\dagger b\|_2^2
\le\frac p2+|\langle\mathsf M a,b\rangle_2|.
```

Split $`a=a_{\lt k}+a_k`$ using the actual tensor-sector projections of the vacuum coordinate map of $`V`$. Equation (A5) gives $`\|a_{\lt k}\|_2^2\le\delta_{n,m}`$ and $`\|a_k\|_2^2\le A`$. All coordinates of $`b`$ belong to $`\mathcal L_{r,k}`$. The lower-degree and top-degree contributions consequently obey

```math
|\langle\mathsf M a_{\lt k},b\rangle_2|
\le\sqrt{\delta_{n,m}B},
\qquad
|\langle\mathsf M a_k,b\rangle_2|
\le\sqrt{\lambda_{n,m}AB}.
```

For the second estimate, project $`\mathsf M a_k`$ into the available charged function space and use (A6). Combining $`B\le p`$ and $`\sqrt{AB}\le p/2`$ proves (A2). No covariance, exact-output or pure-output promise has been imposed on the successful operation.

## Necessary and sufficient positive-pool threshold

Now assume $`n,m\ge1`$. For fixed $`F_0\in(1/2,1)`$ and $`p_{\min}\in(0,1]`$, let $`\Delta=F_0-1/2`$. A protocol with worst-case success at least $`p_{\min}`$ and conditional squared fidelity at least $`F_0`$ must have

**Equation (A7).**

```math
nm\ge
\frac{\Delta^2}{(\sqrt3/2+1/\sqrt{p_{\min}})^2}\,(d-1).
```

To see this, the top-weight product gives $`\delta_{n,m}\le nm/(d+M-1)\le nm/(d-1)`$. Set $`s=n+m`$ temporarily. Direct subtraction in (A1) yields

```math
\lambda_{n,m}
=\frac{d(s+1)+s^2-nm-1}{(d+s-1)(d+s)}
\le\frac{s+1}{d+s-1}
\le\frac{3nm}{d-1},
```

where $`s\le nm+1`$ and $`nm\ge1`$ are used only in the last inequality. Divide (A2) by $`p`$ and use $`p\ge p_{\min}`$ to obtain (A7).

Conversely, the [deterministic polar processor](exact_joint_return.md#polar-normalization-and-deterministic-joint-fidelity) has fidelity with the **entire** target $`T_\psi\otimes v_{n-1,m-1}(\psi)`$ at least

```math
F_{\mathrm{global}}\ge\frac{nm}{nm+(d-1)/4}.
```

It therefore achieves every fixed $`F_0\lt1`$ whenever

**Equation (A8).**

```math
nm\ge\frac{F_0}{4(1-F_0)}(d-1).
```

Partial trace cannot decrease fidelity, so Theorem 1 also lower-bounds this stronger joint-return task. Equations (A7)–(A8) establish the positive-pool allocation threshold: a product of order $`d`$ is necessary and a sufficiently large constant multiple suffices. The constants depend on the requested fidelity and success. The [finite deterministic optimum](deterministic_return.md) uses the stronger joint target and optimizes the channel for each positive allocation. In particular, the lower bound is already valid for target-only heralding, while the upper bound is deterministic and tests every returned specimen jointly.

For balanced positive supplies this recovers $`n=m=\Theta(\sqrt d)`$. With a single conjugate specimen, $`n=\Theta(d)`$ is necessary and sufficient at fixed useful approximate performance. Thus large imbalance is paid for by the other source. Exact joint return has the different fixed-success condition $`\max(n,m)=\Omega(d)`$; its exact frontier remains unchanged.

## Zero supplies, mixed inputs and scope

The finite inequality (A2) includes a missing stream. If $`m=0`$, then $`\delta_{n,0}=0`$ and $`\lambda_{n,0}=(n+1)/(d+n)`$. It does **not** give a product impossibility when $`n`$ grows with $`d`$. For an explicit example, the covariant pure-state measurement has density $`D_n|\phi\rangle\langle\phi|^{\otimes n}d\mu(\phi)`$ on the symmetric input, where $`D_n=\binom{d+n-1}{n}`$. Its estimate satisfies $`\mathbb E|\langle\phi|\psi\rangle|^2=D_n/D_{n+1}=(n+1)/(n+d)`$. Preparing $`T_\phi`$ then has average squared target overlap

```math
\mathbb E\left[\left(\frac{1+|\langle\phi|\psi\rangle|^2}{2}\right)^2\right]
\ge\frac{n+1}{n+d}.
```

The measurement normalization and the stated moment follow from the symmetric Haar moment; covariance makes the guarantee uniform in the unknown input. Thus a sufficiently large ordinary-only supply can achieve fixed useful approximation. The positive-pool threshold (A7)–(A8) assumes $`n,m\ge1`$ and must not be applied at that boundary. The joint-return target written here likewise requires both pools to be nonempty.

Independent mixed specimens under separate caps can be simulated by the stronger corresponding pure supplies using the known vacuum-replacement channel. Hence (A2) is also a valid approximate mixed-source converse with those caps. The pure joint-return upper is not a mixed-source achievability theorem: extraction counts fluctuate, and the [exact binomial frontier](mixed_frontier.md) retains its occupancy ceilings. The sharp high-fidelity asymptotic in the [joint-return analysis](deterministic_return.md) fixes the dimension and balances two pure streams. Its derivation leaves the mixed-source high-fidelity problem and gate-efficient synthesis open.

The result uses the task's charged harmonic decomposition and a bound on the coherence between the known vacuum branch and the signal-pair branch. It does not follow from an exact-output LP or a unitary-Choi composition theorem. The [related-work account](../references/RELATED_WORK.md) distinguishes those inherited tools and the current ordinary-sample canonical-purification algorithms.
