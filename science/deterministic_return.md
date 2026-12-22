# Deterministic joint return and the value of discarding a register

[Model](model.md) · [Exact return and polar map](exact_joint_return.md) · [Finite checks](../verification/README.md#deterministic-joint-fidelity)

Given $`n`$ copies of an unknown pure state and $`m`$ of its conjugate, the target is the canonical purification **together with** every unused specimen. For balanced supplies of $`N`$ per stream and fixed signal dimension $`d`$, the optimal deterministic joint squared fidelity obeys

```math
1-F_* = \frac{d(d-1)}{32N^4}+o_d(N^{-4}).
```

A processor can attain this leading term with a discarded register of dimension $`d^2`$ on the promised symmetric input space. The discarded register is prepared as part of the operation. It is separate from the pure specimens that have to be returned. If the entire map to the specified output registers must be an isometry, the best infidelity is instead of order $`N^{-2}`$. A quantum register carrying some information about the input can therefore reduce the sample cost at small joint infidelity $`\epsilon`$ from order $`\epsilon^{-1/2}`$ to order $`\epsilon^{-1/4}`$. These sample costs concern balanced pure specimens at fixed dimension. The joint limit of dimension and accuracy requires separate estimates.

## Finite supplies

Let $`d\ge2`$. Write $`v_\psi=v_{n,m}(\psi)`$ for the pure input and $`w_\psi=T_\psi\otimes v_{n-1,m-1}(\psi)`$ for the joint target, as in [exact joint return](exact_joint_return.md). Optimize over all trace-preserving channels $`\Lambda`$ independent of $`\psi`$, with the specified output registers. Both pools are fully charged. The score is

```math
F_*=\max_\Lambda\min_{\|\psi\|=1}
\langle w_\psi|\Lambda(|v_\psi\rangle\langle v_\psi|)|w_\psi\rangle.
```

Take $`n\ge m\ge1`$, exchanging the two streams if needed, and write $`r=n-m`$. Use the normalized [charged Jacobi kernels](exact_frontier.md#unequal-harmonic-sectors-and-orbit-weights) from (E3), with superscript $`(r)`$ marking the charge. For $`s=\langle\psi|\phi\rangle`$, $`t=|s|^2`$ and $`g(t)=(1+t)/2`$, the input and target vectors have Gram kernels

```math
s^r t^m,\qquad s^r t^{m-1}g(t).
```

Let $`p_j`$ be the input weights in (E5). Choose a probability vector $`x`$ indexed by $`0\le\ell\le n+m`$. Define the environment polynomial $`f`$ and product weights $`b`$ by

```math
f=\sum_\ell x_\ell Q_\ell^{(0)},\qquad
t^{m-1}gf=\sum_j b_j Q_j^{(r)}.
```

Every $`b_j`$ is nonnegative since this is a product of positive-definite kernels after restoring the charge factor. Their sum is one. Use zero for missing weights of either distribution. The optimal uniform joint squared fidelity is

```math
F_* = \left(\max_x \sum_{j=0}^m \sqrt{p_j b_j}\right)^2.
```

The amplitude being maximized is continuous and concave on the compact probability simplex. Its maximum is attained. The optimum can also be computed with second-order cones imposing $`u_j^2\le p_j b_j`$ and maximizing the sum of nonnegative $`u_j`$. Conditioning and quantum gate synthesis are separate costs.

### Converse

Twirling a channel under basis rotations means applying $`U`$ to ordinary specimens, $`\overline U`$ to conjugate specimens, then undoing those rotations on the output, fixing the vacuum throughout. Averaging over Haar $`U`$ gives a uniform squared fidelity equal to the original Haar average, at least the original minimum. A Stinespring isometry $`V`$ for the twirled channel sends the input $`v_\psi`$ to a purification of the output. For target vector $`w_\psi`$ and uniform positive fidelity $`F`$, set

```math
e_\psi=\frac{(\langle w_\psi|\otimes I)Vv_\psi}{\sqrt F}.
```

These are unit vectors. For the twirled channel one has

```math
F\langle e_\psi|e_\phi\rangle
=\langle w_\phi|\Lambda(|v_\phi\rangle\langle v_\psi|)|w_\psi\rangle.
```

Covariance makes this kernel invariant under a simultaneous change of basis. The input and target acquire the same global phase. Each coordinate of $`e_\psi`$ is therefore phase neutral and homogeneous of bidegree $`(n+m,n+m)`$ after inserting the unit squared norm in the vacuum term of $`w`$. Hence the kernel has precisely the allowed form for $`f`$ by the uncharged harmonic decomposition, with no need to assume a bound on ancillary dimension.

The inner product of $`Vv_\psi`$ and $`w_\psi\otimes e_\psi`$ is $`\sqrt F`$. Integrate it over $`\psi`$ and use orthogonality of charged harmonics. The squared norms in sector $`j`$ of these two vector-valued functions are $`p_j`$ and $`b_j`$, respectively, by their Gram kernels. Indeed, for a Gram kernel $`\sum_j c_j s^r Q_j^{(r)}(t)`$, the direct sum of normalized harmonic features scaled by $`\sqrt{c_j}`$ has the same inner products. It is isometric to the physical family on its span. Its sector norms squared are $`c_j`$, and different degrees are orthogonal in the Haar integral by (E4). Cauchy–Schwarz in each sector gives the claimed upper bound.

### Attaining the bound

Realize any chosen $`f`$ by unit feature vectors $`e_\psi`$. Decompose the vector-valued functions $`v_\psi`$ and $`w_\psi\otimes e_\psi`$ by their kernels. For each $`j`$ with positive $`p_j,b_j`$, the two normalized sector families have exactly the same Gram kernel $`s^r Q_j^{(r)}`$. Map the first isometrically onto the second. Different sectors are orthogonal. If an input sector has zero product weight, place it in an extra orthogonal environment space. The direct sum attains overlap $`\sum_j\sqrt{p_j b_j}`$ with the product for every input. Tracing out the environment gives at least the square of that overlap as joint fidelity. The converse gives equality at a maximizing $`x`$. The map uses known sector data only. Extend it to a channel outside the promised symmetric subspace by detecting its complement and producing a fixed output there.

## A one-pair check

For $`d=2`$ and $`n=m=1`$, the input weights are $`(1/2,1/2)`$. The product weights on the two input sectors, by environment degree zero, one and two, are the columns of

```math
\begin{pmatrix}
3/4 & 1/12 & 0 \\
1/4 & 3/4 & 1/10
\end{pmatrix}.
```

The first column dominates the last in both components. Give the second column weight $`u`$ and the first weight $`1-u`$. Then $`b_0=3/4-2u/3`$ and $`b_1=1/4+u/2`$. The derivative of $`\sqrt{b_0}+\sqrt{b_1}`$ vanishes at $`b_1/b_0=9/16`$. By concavity this gives

```math
x=(45/56,11/56,0),\qquad F_*=91/96.
```

The polar value $`(2+\sqrt3)/4`$ follows from $`u=0`$. In fact $`f=1`$ aligns the input with the joint target itself, which is the action of the polar part of $`W`$ since $`W^\dagger W`$ is scalar on each input sector. The [independent Choi check](../verification/README.md#deterministic-joint-fidelity) also obtains $`91/96`$.

## Balanced supplies and the constructive bound

Set $`n=m=N`$. The environment allows the overlap of the larger product to match the input to higher order. The constant environment leaves a discrepancy $`t^{N-1}(1-t)/2`$. Choosing $`f=g`$ gives instead

```math
t^{N-1}g(t)^2-t^N=t^{N-1}(1-t)^2/4.
```

To see what this cancellation buys in joint fidelity, we need the weights at each harmonic degree.

Fix $`d`$ and put $`a=d-1`$. Write $`p_j(N)`$ for the coefficient of $`Q_j^{(0)}`$ in $`t^N`$, and $`X=j(j+a)/N`$. For the probability law $`p(N)`$, $`X`$ converges in distribution and in all fixed moments to a unit-scale gamma variable of shape $`a`$. Here are the estimates used below. From (E5), using the beta function $`\mathrm B`$,

```math
p_j(N)=h_j\,a\,\mathrm B(N+1,a)\,\beta_N(j),
```

```math
\beta_K(j)=\prod_{i=0}^{j-1}\frac{K-i}{K+d+i},
```

where $`\beta_K(j)=0`$ for $`j\gt K`$. We have $`h_j\sim 2j^{2a-1}/[a!(a-1)!]`$. For $`j=O(\sqrt N)`$, expanding the logarithm gives $`\beta_N(j)=\exp(-X+o(1))`$ uniformly on bounded $`j/\sqrt N`$. For all $`0\le j\le N`$, bounding each factor by the exponential of its decrement gives

```math
p_j(N)\le C_d N^{-a}(j+1)^{2a-1}\exp(-c_d j^2/N).
```

Consequently the Riemann sum in $`j/\sqrt N`$ converges with all polynomial moments, with limiting density $`2y^{2a-1}\exp(-y^2)/(a-1)!`$ on $`y\ge0`$. Squaring this variable gives the stated law.

For $`f=g`$, a feature vector is $`T_\psi`$ itself. Its vacuum and identity-matrix components always occur in a fixed ratio. Its span therefore uses only one scalar direction plus the traceless matrices, of total dimension $`d^2`$. The construction maps directly into the product span without any extra specimens. All input sectors have positive product weights, since

```math
b_j=\tfrac14[p_j(N-1)+2p_j(N)+p_j(N+1)].
```

Write $`\lambda_N=p_j(N-1)/p_j(N)=1+a/N-j(j+a)/N^2`$. With $`j`$ held fixed in the ratios,

```math
\frac{b_j}{p_j(N)}-1 =\frac{\lambda_N+1/\lambda_{N+1}-2}{4}.
```

For bounded $`X`$, multiplying by $`N^2`$ gives the limit $`P(X)/2`$, where

```math
P(X)=X^2/2-(a+1)X+a(a+1)/2.
```

Indeed, expanding at the same index $`j`$ gives

```math
\lambda_{N+1}=1+\frac{a-X}N+\frac{2X-a}{N^2}
+O_d\left(\frac{1+X}{N^3}\right).
```

For $`j\le N/2`$, $`\lambda_{N+1}`$ is bounded below, and the numerator can be written $`\lambda_N-\lambda_{N+1}+(\lambda_{N+1}-1)^2/\lambda_{N+1}`$. Thus the scaled difference is bounded by $`C_d(1+X)^2`$.

The omitted tails of both laws, including $`b_{N+1}`$, are exponentially small. Use $`\sqrt z-1=(z-1)/(\sqrt z+1)`$ to pass to square roots. Since $`\mathbb E P=0`$ and $`\mathbb E P^2=a(a+1)/2`$ under the gamma law, dominated convergence gives

```math
N^4\sum_j(\sqrt{b_j}-\sqrt{p_j})^2\longrightarrow \mathbb E[P^2]/16=a(a+1)/32.
```

Writing $`H=\sum_j\sqrt{b_j p_j}`$, the squared distance is $`2(1-H)`$. As $`H\to1`$ this is asymptotically equivalent to $`1-H^2`$, proving the constructive bound.

## No environment can improve the leading coefficient

A second-order moment obstruction must also control environments whose harmonic degree grows with $`N`$. For integer $`K\ge0`$ define

```math
D_K=\int_0^1 t^K(1-t)^{a-1}(gf-t)\,dt,
```

```math
L_K=\int_0^1 t^K(1-t)^a g\,dt.
```

Then $`D_K/L_K=R_K-I_K`$, with

```math
R_K=\frac{K+a+2}{2K+a+3},
```

```math
I_K=\frac{\int_0^1 t^K(1-t)^{a-1}g(1-f)\,dt}{L_K}.
```

Here $`R_K`$ comes from $`g-t=(1-t)/2`$. The ratio $`I_K`$ is nondecreasing in $`K`$. To prove this, first omit $`g`$ in its numerator and denominator and take one component $`f=Q_\ell^{(0)}`$. The Jacobi integral from (E4)–(E5) satisfies

```math
\int_0^1 t^K(1-t)^{a-1}Q_\ell^{(0)}(t)\,dt
=\mathrm B(K+1,a)\beta_K(\ell).
```

Dividing by $`\mathrm B(K+1,a+1)`$ after subtracting from the constant component gives the ratio

```math
\frac{K+d}{a}(1-\beta_K(\ell))
=\sum_{i=0}^{\ell-1}\frac{d+2i}{a}\frac{K+d}{K+d+i}\beta_K(i).
```

The equality telescopes successive products. For $`K\ge i`$, each factor in $`\beta_K(i)`$ is nonnegative and increasing, as is the ratio $`(K+d)/(K+d+i)`$ for $`i\gt0`$. The term at $`i=0`$ is constant, and the terms at $`i\gt K`$ vanish. Hence each summand is nondecreasing across the cutoff. Mixing the components preserves this property. Reinstating $`g`$ gives a weighted average of the ratios at $`K`$ and $`K+1`$, hence again a nondecreasing sequence. Consequently for $`K'\lt K`$,

```math
D_{K'}/L_{K'}-D_K/L_K\ge R_{K'}-R_K.
```

### A bounded test at two scales

From now on $`s`$ denotes a positive scale parameter. Fix $`s\gt0`$, set $`M=\lfloor N/s\rfloor`$ and $`K=K(s)=N-1+M`$. Expanding the product and input kernels and integrating against $`t^M`$ gives

```math
D_K=\mathrm B(M+1,a)\sum_j\beta_M(j)(b_j-p_j).
```

Define $`T_N(s,j)=a\,\mathrm B(M+1,a)\beta_M(j)/(N L_K)`$. For fixed $`s`$ it is uniformly bounded as $`N`$ grows, and it converges on bounded $`X`$ to $`T_s(X)=(1+s)^{a+1}\exp(-sX)/s`$. This follows from $`\mathrm B(M+1,a)\sim (a-1)!M^{-a}`$, $`L_K\sim a!K^{-a-1}`$ and the same log-product estimate as above.

Let $`Z_N=T_N(2s,\cdot)-T_N(s,\cdot)`$. The inequality just proved implies

```math
N^2\sum_j Z_N(j)(b_j-p_j)
\ge aN(R_{K(2s)}-R_{K(s)}).
```

For fixed $`s`$ the right side tends to

```math
C_s=\frac{a(a+1)}4\left(\frac{2s}{1+2s}-\frac{s}{1+s}\right).
```

Take an optimizing environment for each $`N`$. The constructive bound implies the two distributions approach each other in total variation. Center $`Z_N`$ under $`p`$ and use Cauchy–Schwarz on $`b-p=(\sqrt b-\sqrt p)(\sqrt b+\sqrt p)`$. Write $`Z_N^\circ`$ for the centered test. The resulting upper bound on the square of the sum before scaling is

```math
2(1-\sqrt{F_*})\sum_j (Z_N^\circ(j))^2
(\sqrt{b_j}+\sqrt{p_j})^2.
```

At fixed $`s`$, boundedness lets us replace the weight in this sum by $`4p_j`$ with vanishing error. Indeed, its difference from $`4p_j`$ is $`b_j-p_j+2\sqrt{p_j}(\sqrt{b_j}-\sqrt{p_j})`$, tending to zero in summed absolute value. The weighted sum thus converges to $`4\mathrm{Var}(T_{2s}-T_s)`$ under the gamma law. Therefore

```math
\liminf_N N^4(1-F_*)\ge \frac{C_s^2}{4\mathrm{Var}(T_{2s}-T_s)}.
```

Now send $`s`$ down to zero. After centering and dividing by $`s`$, $`T_{2s}-T_s`$ converges to $`P(X)`$ in squared mean. This follows by expanding $`(1+s)^{a+1}\exp(-sX)`$ through degree two, with remainder bounded by $`C_a s^3(1+X^3)`$ for small positive $`s`$. Since $`C_s/s`$ tends to $`a(a+1)/4`$, the lower bound is $`a(a+1)/32`$, as claimed.

## Why direct isometries are different

The [polar isometry](exact_joint_return.md#polar-normalization-and-deterministic-joint-fidelity) gives infidelity at most $`a/(4N^2+a)`$. Conversely, choose two signal rays with $`t=1-1/N`$ for $`N\ge2`$. The input and ideal target absolute overlaps differ by $`t^{N-1}(1-t)/2`$. A direct isometry preserves the former. If its worst-case fidelity is $`F`$, aligning the individual phases brings each output within vector norm $`\sqrt{2-2\sqrt F}`$ of its ideal target. Twice this distance bounds the absolute-overlap discrepancy, proving infidelity at least of order $`N^{-2}`$. This argument permits arbitrary isometries and uses no covariance assumption on them. The comparison restricts the entire operation to the specified output registers. Every channel considered above still has a dilation by an isometry into a larger space.

## Scope and credit

Marvian and Spekkens [Theorem 15, Eq. (4.16)](https://arxiv.org/pdf/1104.0018) identify the sector fidelity for a fixed pair of pure states under invariant unitaries. Their Theorem 26 gives a stochastic characteristic-function criterion. Alexander [Proposition 2, Eq. (20)](https://arxiv.org/pdf/2505.00427) states a general conditional min-entropy criterion for approximate covariant conversion. Here the finite normalized environment expansion gives a scalar optimization for these supplied orbits. The fourth-order coefficient follows from matching the second difference of the input laws and the monotonicity obstruction for arbitrary environments. Utsumi and coauthors [Theorem 23](https://arxiv.org/pdf/2509.03619) use ordinary mixed samples to produce a canonical purification under a different access and return contract.
