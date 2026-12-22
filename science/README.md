# Scientific guide

The task is to prepare the canonical purification of a mixed state whose two nonzero eigenvalues are known. Its unknown eigenvector can occupy an arbitrarily large signal space. Supplying independent conjugate samples removes the need to manufacture the conjugate direction, but leaves a coherence requirement: the known reference branch and the unknown signal-pair branch must be assembled into one pure state.

## Exact allocation route

The [pure exact frontier](exact_frontier.md) starts from the full-space n-by-one filter norm, proves its arbitrary-processor optimum, and derives the attained finite LP for every unequal allocation. Polynomial rigidity identifies the allowable residual support; charged Jacobi kernels turn physical contractivity into finite linear constraints. Its rational example gives success $`12/13`$ from two pure copies of each type at $`d=2`$.

The [mixed-source frontier](mixed_frontier.md) proves that measuring known occupancy flags is lossless. It determines the exact hard-cap optimum by averaging the pure LP over independent binomial signal counts, including zero-signal sectors. It also explains why a fixed rare mixed pool creates an extraction ceiling and counts every failure in bounded repetitions.

The [pure joint-return frontier](exact_joint_return.md) adds the unused specimens to the target. Exact return fixes the success map up to scalar normalization and raises the fixed-success total pure-copy cost to order $`d`$. Polar normalization gives deterministic approximate joint return with balanced supplies of order $`\sqrt d`$ and links the result to program composition and multicopy teleportation.

The [unequal approximate theorem](approximate_allocation.md) extends the robust coherence bound to charged amplitude spaces. It proves that positive pure caps must satisfy $`nm=\Omega(d)`$ for any fixed improvement above squared fidelity $`1/2`$ at fixed positive success. The polar joint-return construction meets that threshold. Its proof explicitly distinguishes the tensor Gram kernel from the conjugate function projection kernel, including a missing-stream boundary outside the product corollary.

## Deterministic joint fidelity

The [finite optimization and high-fidelity proof](deterministic_return.md) use the same charged input weights as the exact frontier. Here the extra variable is the overlap of the states left in a discarded register. The one-pair qubit optimum is $`91/96`$. With fixed signal dimension and $`N`$ pure specimens per stream, preserving overlaps directly costs order $`N^{-2}`$ in joint infidelity. Letting a register carry part of that overlap reduces the optimal error to $`d(d-1)/(32N^4)+o_d(N^{-4})`$. The proof establishes the leading coefficient by testing every possible discarded state family at two scales.

## Total-copy and access-comparison route

1. [Model and theorem](model.md) fixes the promised state family, target, squared-fidelity convention, success instrument and hard total-copy budget. It separates the exact per-stream frontier from the approximate total-copy theorem and states the source promises.
2. [Construction](construction.md) first works with pure signal samples. A collective contraction and a filter on the residual registers produce the target exactly. A fixed-budget extraction step supplies those pure samples from the original mixed sources.
3. [Harmonic analysis](harmonic_analysis.md) develops the common mathematical tool. The balanced input orbit decomposes into projective harmonics. The highest-degree weight and a multiplication coefficient quantify the part of the input that can supply coherent reference-to-signal amplitude.
4. [Converse](converse.md) applies those identities to an arbitrary success Stinespring contraction. The bound controls average unnormalized target fidelity and success together, and therefore covers approximate, adaptive and heralded protocols.
5. [Access comparison](access_comparison.md) derives the two-preparation Bell protocol and explains why the conjugate relation between purifying registers is a real supplied resource. It also identifies the role of the flat spectrum and environmental dimension.

The construction and converse meet at the same total-copy scale. Their combination distinguishes three questions that otherwise look similar: retaining a purification, randomly purifying identical samples, and preparing a prescribed canonical output. The [related-work account](../references/RELATED_WORK.md) compares these operational contracts and identifies the inherited methods.

## Proof and verification

The formulas in the theorem have their proofs in the topic pages above. The [verification code](../verification/README.md) builds the relevant finite matrices from occupation-number actions and checks the complete successful operation. It supplies reproducible checks of normalization and resource interpretation, while the analytical arguments establish the asymptotic and worst-case statements.
