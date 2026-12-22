# Canonical purification from conjugate samples

How many physical samples are needed to assemble a specified purification of an unknown mixed state? This project gives matching bounds for a rank-two family whose spectrum is already known. The source supplies both the mixed state and its complex conjugate, so the remaining task is to create the required coherent correlation.

Let $`|\mathrm{vac}\rangle`$ be a known reference state and let $`|\psi\rangle`$ be an unknown unit vector in an orthogonal $`d`$-dimensional signal space. Define

```math
\rho_\psi=\frac{|\mathrm{vac}\rangle\langle\mathrm{vac}|+|\psi\rangle\langle\psi|}{2},
\qquad
|T_\psi\rangle=\frac{|\mathrm{vac},\mathrm{vac}\rangle+|\psi\rangle|\psi^*\rangle}{\sqrt2}.
```

The target is the canonical purification of $`\rho_\psi`$ in a fixed supplied basis.

## Principal results

Independent copies of $`\rho_\psi`$ and $`\rho_\psi^*`$ require and suffice with **$`\Theta(\sqrt d)`$ total copies** to prepare the target at fixed nontrivial fidelity and success probability. The lower bound allows arbitrary collective operations, quantum memory, adaptive instruments and approximate outputs. The construction produces the exact target on its successful branch.

| Resource and output criterion | Established guarantee |
|---|---|
| Independent mixed samples, fixed error and success | Optimal hard total copy cost $`\Theta(\sqrt d)`$ |
| $`n`$ pure state copies and one conjugate copy, exact heralding | Sharp optimum $`q_d^*(n,1)=2n/(d+2n-1)`$ |
| Arbitrary pure hard allocation $`(n,m)`$, exact heralding | Attained finite LP with $`\min(n,m)`$ variables |
| Pure supplies with exact return of all unused specimens | Sharp heralded success $`2M/(d+2M-1)`$, with $`M=\max(n,m)`$ |
| Positive unequal pure supplies, fixed useful approximate fidelity and success | Necessary product $`nm=\Omega(d)`$; a sufficiently large constant multiple of $`d`$ suffices even with deterministic joint return |
| Positive pure supplies, deterministic joint return | Exact [finite optimization](science/deterministic_return.md) with $`n+m+1`$ environment weights |
| Balanced pure supplies, fixed $`d`$, $`N`$ per stream | Optimal deterministic joint infidelity $`d(d-1)/(32N^4)+o_d(N^{-4})`$ |
| Mixed hard separate caps $`(A,B)`$, exact heralding | Exact binomial average $`Q_d^*(A,B)=\mathbb E[q_d^*(K,L)]`$ |
| Matched purification/conjugate pair with environment dimension two | Two source preparations give the exact target with probability $`1/4`$ |

The first statement uses a hard total-copy budget. More precisely, it holds for every fixed conditional squared fidelity $`F_0\in(1/2,1]`$ and success probability $`p_{\min}\in(0,1)`$, or for deterministic preparation with fixed squared fidelity $`F_0\in(1/2,1)`$. It does not require a separate lower bound on each sample stream. Every source preparation, including those in rejected attempts, is charged.

The comparison shows what is lost when the purifying registers are discarded. Both sample streams already contain the unknown direction and its conjugate. Retaining a matched pair of small purifying registers additionally permits coherent assembly of the two target branches. The cost of recovering that capability from independent marginals grows with the ambient dimension even though the source rank is only two.

The [exact unequal-budget frontier](science/exact_frontier.md) uses polynomial rigidity and charged harmonic kernels to cover arbitrary processors. It gives $`q_2^*(2,2)=12/13`$, improving the simple balanced residual-projection filter's $`1/2`$ success at that allocation. The [mixed-source frontier](science/mixed_frontier.md) counts every requested specimen, with independent signal counts $`K\sim\mathrm{Bin}(A,1/2)`$ and $`L\sim\mathrm{Bin}(B,1/2)`$. One conjugate mixed specimen imposes success at most $`1/2`$, however large the other supply.

The mixed frontier concerns separate hard caps with total maximum $`A+B`$. The [pure joint-return results](science/exact_joint_return.md) quantify the effect of preserving the unused specimens. Exact return requires order $`d`$ total pure specimens for fixed positive success. Deterministic approximate joint return is possible with balanced supplies of order $`\sqrt d`$ at fixed fidelity. The [unequal approximate converse](science/approximate_allocation.md) proves that, for positive pure supplies, a fixed squared fidelity above $`1/2`$ at fixed positive success requires $`nm=\Omega(d)`$. The polar construction meets this product threshold even when every unused pure specimen is returned in the global fidelity test.

## Why discarding a register helps

Suppose the sources now supply **pure** copies of the unknown signal and its conjugate. The processor must output the purification and return every specimen except one per stream. One squared fidelity tests the entire product. Can a deterministic channel outperform every isometry directly into those output registers?

Yes. With $`N`$ copies per stream and $`d`$ fixed, direct isometries preserve pairwise overlaps and have optimal infidelity of order $`N^{-2}`$. A channel can let an extra register carry part of the overlap and discard it. An extra register of dimension $`d^2`$ suffices on the promised inputs to attain the optimal leading term

```math
1-F_*=\frac{d(d-1)}{32N^4}+o_d(N^{-4}).
```

The [joint-fidelity proof](science/deterministic_return.md) gives the optimum for every positive allocation as a finite convex optimization. With one specimen per stream at $`d=2`$, it gives $`91/96`$ instead of the polar construction’s $`(2+\sqrt3)/4`$. This comparison concerns deterministic squared fidelity. The probability of heralding an exact result answers a separate question.

## Sister relationship

[Quantum Program Composition](https://github.com/GoGoKo699/Quantum-Program-Composition/blob/main/science/exact_joint_return.md) and [Quantum Multicopy Teleportation](https://github.com/GoGoKo699/Quantum-Multicopy-Teleportation/blob/main/science/exact-return.md) share the same symmetric contraction norm. Their exact-return success is $`1/(d\lambda)`$, where $`\lambda=(d+M-1)/M`$. The extra signal extraction branch in canonical purification gives $`2/(1+\lambda)`$. Program composition also supplies the polar normalization method used to derive the approximate purification construction.

## Read the science

Start with the [model and theorem](science/model.md). The [science guide](science/README.md) connects the proof and its interpretation.

| Question | Authoritative account |
|---|---|
| What is supplied, produced and counted? | [Operational model](science/model.md) |
| What is the exact optimum for each unequal pure allocation? | [Exact frontier and arbitrary-processor converse](science/exact_frontier.md) |
| How does preserving spare pure specimens change the task? | [Exact return and polar construction](science/exact_joint_return.md) |
| How much can a discarded register improve deterministic accuracy? | [Finite optimum and sharp high-fidelity law](science/deterministic_return.md) |
| How do hard mixed-source caps enter the exact frontier? | [Lossless extraction and binomial frontier](science/mixed_frontier.md) |
| How does the protocol reach the square-root scale? | [Exact construction and finite copy budget](science/construction.md) |
| Which symmetry identities control the bound? | [Projective harmonics](science/harmonic_analysis.md) |
| What approximate performance is possible with unequal pure supplies? | [Unequal approximate converse and matching product threshold](science/approximate_allocation.md) |
| Why can arbitrary approximate processors do no better at a smaller total budget? | [Balanced converse](science/converse.md) |
| What does a matched purification pair provide? | [Access comparison](science/access_comparison.md) |
| How does this relate to existing purification and program results? | [Related work](references/RELATED_WORK.md) |

## Learn the result

The educational anchor is John Watrous's *The Theory of Quantum Information* (2018). The [learning guide](learning/README.md) connects the relevant foundations to this project's mechanism and proof. Its [source bridge](learning/anchor.md) gives focused section pointers, translates notation and fidelity conventions, and explains the additional mathematics developed here. The [30-milestone map](learning/milestones.md) follows the project from its basic objects to the complete resource comparison.

## Reproduce the finite checks

The [verification guide](verification/README.md) specifies the environment, command and expected output. Run `python3 verification/check_deterministic_return.py` for the qubit Choi certificate, finite allocations and high-fidelity checks. The other tests construct occupation-basis matrices for the complete successful operation. It checks physical normalization, accepted-state factorization, success probabilities and the matched-purification comparison. These finite checks test implementation and normalization; the dimension-uniform theorem follows from the analytical proofs.

## Scope

The known reference direction, flat rank-two spectrum and fixed conjugation basis are part of the model. The constant-cost comparison supplies an exactly conjugate-correlated pair with a known constant environmental dimension. Arbitrary purifications with unrelated gauges do not provide that resource. The result concerns producing a quantum state; no decision-query separation is claimed.

The upper bounds and optimal filters are information theoretic. The exact unequal-allocation LP and the positive-pool approximate product threshold are established. Questions remaining include efficient gate synthesis, general-rank preparation and uniform high-fidelity estimates when dimension and both supplies grow together. The approximate product threshold assumes both pure pools are nonempty; the finite converse also treats a missing stream without imposing a product impossibility there. [Related work](references/RELATED_WORK.md) credits the existing random-purification, superposition and mixed-tensor methods that inform the proof.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
