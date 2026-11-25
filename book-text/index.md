# אינדקס הספר — Computational Topology for Data Analysis (Dey & Wang)

מספרי העמודים הם **עמודי הספר המודפסים**. עמוד ב-PDF = עמוד בספר + 15.

| פרק | קובץ | עמודים |
|---|---|---|
| פרק 1: Basics | [ch01.md](ch01.md) | 3–22 |
| פרק 2: Complexes and Homology Groups | [ch02.md](ch02.md) | 23–50 |
| פרק 3: Topological Persistence | [ch03.md](ch03.md) | 51–92 |
| פרק 4: General Persistence | [ch04.md](ch04.md) | 93–122 |
| פרק 5: Generators and Optimality | [ch05.md](ch05.md) | 123–146 |
| פרק 6: Topological Analysis of Point Clouds | [ch06.md](ch06.md) | 147–168 |
| פרק 7: Reeb Graphs | [ch07.md](ch07.md) | 169–188 |
| פרק 8: Topological Analysis of Graphs | [ch08.md](ch08.md) | 189–206 |
| פרק 9: Cover, Nerve, and Mapper | [ch09.md](ch09.md) | 207–234 |
| פרק 10: Discrete Morse Theory and Applications | [ch10.md](ch10.md) | 235–258 |
| פרק 11: Multiparameter Persistence and Decomposition | [ch11.md](ch11.md) | 259–296 |
| פרק 12: Multiparameter Persistence and Distances | [ch12.md](ch12.md) | 297–316 |
| פרק 13: Topological Persistence and Machine Learning | [ch13.md](ch13.md) | 317–334 |

---

## פרק 1: Basics — [ch01.md](ch01.md) (עמ' 3–22)

- **1.1 Topological space** — עמ' 3
    - Definition 1.1 (Topological space) — עמ' 4
    - Definition 1.2 (Closure; Closed sets) — עמ' 5
    - Definition 1.4 (Subspace topology) — עמ' 5
    - Definition 1.5 (Connected) — עמ' 5
    - Definition 1.6 (Cover; Compact) — עמ' 6
    - Definition 1.7 (Quotient topology) — עמ' 6
- **1.2 Metric space topology** — עמ' 6
    - Definition 1.8 (Metric space) — עמ' 6
    - Definition 1.9 (Metric space topology) — עמ' 7
    - Definition 1.10 (Limit point) — עמ' 7
    - Definition 1.11 (Connected) — עמ' 7
    - Definition 1.12 (Closure; Closed; Open) — עמ' 8
    - Definition 1.13 (Boundary; Interior) — עמ' 9
    - Definition 1.14 (Bounded; Compact) — עמ' 9
- **1.3 Maps, homeomorphisms, and homotopies** — עמ' 9
    - Definition 1.15 (Continuous function; Map) — עמ' 10
    - Definition 1.16 (Embedding) — עמ' 10
    - Definition 1.17 (Homeomorphism) — עמ' 10
    - Definition 1.18 (Isotopy) — עמ' 11
    - Definition 1.19 (Homotopy) — עמ' 12
    - Definition 1.20 (Homotopy equivalent) — עמ' 12
    - Definition 1.21 (Deformation retract) — עמ' 13
- **1.4 Manifolds** — עמ' 13
    - Definition 1.22 (Manifold) — עמ' 13
    - Definition 1.23 (Boundary; Interior) — עמ' 14
  - 1.4.1 Smooth manifolds — עמ' 15
    - Definition 1.24 (Smooth embedded manifold) — עמ' 15
- **1.5 Functions on smooth manifolds** — עמ' 16
  - 1.5.1 Gradients and critical points — עמ' 16
    - Definition 1.25 (Gradient for functions on $\mathbb{R}^{d}) — עמ' 17
    - Definition 1.26 (Gradient vector field; Critical points) — עמ' 17
  - 1.5.2 Morse functions and Morse Lemma — עמ' 18
    - Definition 1.27 (Hessian matrix; Non-degenerate critical points) — עמ' 18
    - Definition 1.28 (Morse function) — עמ' 19
  - 1.5.3 Connection to topology — עמ' 19
    - Definition 1.29 (Interval, sub, and superlevel sets) — עמ' 19
    - Theorem 1.3 (Homotopy type of sublevel sets) — עמ' 20
    - Theorem 1.5 (Morse inequalities) — עמ' 21
- **1.6 Notes and Exercises** — עמ' 21

## פרק 2: Complexes and Homology Groups — [ch02.md](ch02.md) (עמ' 23–50)

- **2.1 Simplicial complex** — עמ' 23
    - Definition 2.1 (Simplex) — עמ' 24
    - Definition 2.2 (Geometric simplicial complex) — עמ' 24
    - Definition 2.3 (Abstract simplex and simplicial complex) — עמ' 24
    - Definition 2.4 (Underlying space) — עמ' 25
    - Definition 2.5  — עמ' 25
    - Definition 2.6 (Simplicial map) — עמ' 26
    - Definition 2.7 (Contiguous maps) — עמ' 26
- **2.2 Nerves, Čech and Rips complex** — עמ' 27
    - Definition 2.8 (Nerve) — עמ' 27
    - Theorem 2.1 (Nerve Theorem [46, 300]) — עמ' 27
    - Definition 2.9 ( ˇCech complex) — עמ' 27
    - Definition 2.10 (Vietoris-Rips complex) — עמ' 28
- **2.3 Sparse complexes** — עמ' 29
  - 2.3.1 Delaunay complex — עמ' 29
    - Definition 2.11 (Delaunay simplex; Complex) — עמ' 29
    - Definition 2.12 (Voronoi diagram) — עמ' 30
  - 2.3.2 Witness complex — עמ' 31
    - Definition 2.13 (Weak witness) — עמ' 31
    - Definition 2.14 (Witness complex) — עמ' 31
    - Definition 2.15 (Strong witness) — עמ' 31
  - 2.3.3 Graph induced complex — עמ' 33
- **2.4 Chains, cycles, boundaries** — עמ' 36
  - 2.4.1 Algebraic structures — עמ' 36
    - Definition 2.18 (Group; Homomorphism; Isomorphism) — עמ' 36
    - Definition 2.19 (Free abelian group; Basis; Rank; Generator) — עמ' 37
    - Definition 2.20 (Coset; Quotient) — עמ' 37
    - Definition 2.21 (Homomorphism; Isomorphism; Kernel; Image; Cokernel) — עמ' 37
    - Definition 2.22 (Ring) — עמ' 37
    - Definition 2.23 (Module) — עמ' 37
    - Definition 2.24 (Vector space) — עמ' 38
  - 2.4.2 Chains — עמ' 38
  - 2.4.3 Boundaries and cycles — עמ' 39
    - Definition 2.25 (Cycle and cycle group) — עמ' 40
- **2.5 Homology** — עמ' 41
    - Definition 2.26 (Homology group) — עמ' 41
  - 2.5.1 Induced homology — עמ' 43
    - Definition 2.27 (Chain map) — עמ' 43
  - 2.5.2 Relative homology — עמ' 44
  - 2.5.3 Singular Homology — עמ' 45
    - Definition 2.28 (Singular simplex) — עמ' 45
  - 2.5.4 Cohomology — עמ' 46
    - Definition 2.29 (Cohomology group) — עמ' 47
- **2.6 Notes and Exercises** — עמ' 48

## פרק 3: Topological Persistence — [ch03.md](ch03.md) (עמ' 51–92)

- **3.1 Filtrations and persistence** — עמ' 52
  - 3.1.1 Space filtration — עמ' 52
  - 3.1.2 Simplicial filtrations and persistence — עמ' 54
    - Definition 3.1 (Simplicial filtration) — עמ' 54
    - Definition 3.2 (PL-functions) — עמ' 57
    - Definition 3.3 (Filtration function) — עמ' 57
- **3.2 Persistence** — עמ' 58
    - Definition 3.4 (Persistent Betti number) — עמ' 58
    - Definition 3.5 (Birth and death) — עמ' 58
  - 3.2.1 Persistence diagram — עמ' 59
    - Definition 3.7 (Class persistence) — עמ' 60
    - Definition 3.8 (Persistence diagram) — עמ' 60
    - Definition 3.9 (Bottleneck distance) — עמ' 62
    - Theorem 3.2 (Stability for simplicial filtrations) — עמ' 63
    - Theorem 3.3 (Stability for space filtrations) — עמ' 63
    - Definition 3.10 (Wasserstein distance) — עמ' 63
    - Theorem 3.4 (Stability for Wasserstein distance) — עמ' 64
- **3.3 Persistence algorithm** — עמ' 65
    - Definition 3.11 (Persistence pairs) — עמ' 67
  - 3.3.1 Matrix reduction algorithm — עמ' 68
    - Definition 3.12 (Filtered boundary matrix) — עמ' 68
    - Definition 3.13 (Reduced matrix) — עמ' 68
  - 3.3.2 Efficient implementation — עמ' 72
- **3.4 Persistence modules** — עמ' 75
    - Definition 3.14 (Persistence module) — עמ' 76
    - Definition 3.15 (Commutative diagram) — עמ' 76
    - Definition 3.16  — עמ' 76
    - Definition 3.17 (Interleaving distance) — עמ' 77
    - Definition 3.18 (Isomorphic persistence modules) — עמ' 77
    - Definition 3.19  — עמ' 77
    - Definition 3.20 (Interval module) — עמ' 78
    - Definition 3.21 (PD for persistence module) — עמ' 79
- **3.5 Persistence for PL-functions** — עמ' 79
  - 3.5.1 PL-functions and critical points — עמ' 80
    - Definition 3.22 (Reduced Betti number) — עמ' 80
    - Definition 3.23 (PL-critical points) — עמ' 80
    - Theorem 3.13 (PL-critical Points) — עמ' 83
  - 3.5.2 Lower star filtration and its persistent homology — עמ' 84
    - Theorem 3.16 (Computation of Dgm $f$ in the PL-case) — עמ' 85
  - 3.5.3 Persistence algorithm for 0-th persistent homology — עמ' 86
- **3.6 Notes and Exercises** — עמ' 89

## פרק 4: General Persistence — [ch04.md](ch04.md) (עמ' 93–122)

- **4.1 Stability of towers** — עמ' 94
    - Definition 4.1 (Tower) — עמ' 94
    - Definition 4.2 (Interleaving of simplicial (space) — עמ' 94
    - Definition 4.3 (Interleaving distance between simplicial (space) — עמ' 95
    - Definition 4.4 (Interleaving of vector space towers) — עמ' 95
    - Definition 4.5 (Interleaving distance between vector space towers) — עמ' 95
- **4.2 Computing persistence of simplicial towers** — עמ' 97
  - 4.2.1 Annotations — עמ' 97
    - Definition 4.6 (Annotation) — עמ' 97
  - 4.2.2 Algorithm — עמ' 98
    - Definition 4.7 (Elementary simplicial maps) — עמ' 98
  - 4.2.3 Elementary inclusion — עמ' 99
  - 4.2.4 Elementary collapse — עמ' 100
    - Definition 4.8 (Link condition) — עמ' 101
    - Definition 4.9 (Vanishing; Mirror simplices) — עמ' 102
- **4.3 Persistence for zigzag filtration** — עמ' 103
    - Definition 4.10 (Quiver) — עמ' 104
    - Definition 4.11 (Interval module) — עמ' 104
    - Theorem 4.10 ([13, 265, 163]) — עמ' 105
  - 4.3.1 Approach — עמ' 106
    - Definition 4.12 (Representative cycles) — עמ' 106
  - 4.3.2 Zigzag persistence algorithm — עמ' 108
- **4.4 Persistence for zigzag towers** — עמ' 110
- **4.5 Levelset zigzag persistence** — עמ' 114
    - Definition 4.14 (Critical, regular value) — עמ' 114
  - 4.5.1 Simplicial levelset zigzag filtration — עמ' 115
  - 4.5.2 Barcode for levelset zigzag filtration — עמ' 116
  - 4.5.3 Correspondence to sublevel set persistence — עמ' 117
  - 4.5.4 Correspondence to extended persistence — עמ' 118
- **4.6 Notes and Exercises** — עמ' 119

## פרק 5: Generators and Optimality — [ch05.md](ch05.md) (עמ' 123–146)

- **5.1 Optimal generators/basis** — עמ' 124
    - Definition 5.1 (Weight of cycles) — עמ' 124
    - Definition 5.2 (Optimal generator) — עמ' 125
    - Definition 5.3 (Optimal basis) — עמ' 125
  - 5.1.1 Greedy algorithm for optimal Hp(K)-basis — עמ' 125
  - 5.1.2 Optimal H1(K)-basis and independence check — עמ' 128
- **5.2 Localization** — עמ' 130
    - Definition 5.5 (OHCP) — עמ' 131
  - 5.2.1 Linear program — עמ' 132
  - 5.2.2 Total unimodularity — עמ' 133
  - 5.2.3 Relative torsion — עמ' 134
    - Definition 5.6 (Pure simplicial complex) — עמ' 134
- **5.3 Persistent cycles** — עמ' 136
    - Definition 5.7 (Persistent cycle) — עמ' 136
    - Definition 5.8 (Weak pseudomanifold) — עמ' 137
  - 5.3.1 Finite intervals for weak (p + 1)-pseudomanifolds — עמ' 138
    - Definition 5.9  — עמ' 139
  - 5.3.2 Algorithm correctness — עמ' 141
  - 5.3.3 Infinite intervals for weak (p + 1)-pseudomanifolds embedded in Rp+1 — עמ' 143
- **5.4 Notes and Exercises** — עמ' 144

## פרק 6: Topological Analysis of Point Clouds — [ch06.md](ch06.md) (עמ' 147–168)

- **6.1 Persistence for Rips and Čech filtrations** — עמ' 148
    - Definition 6.1 ( ˇCech, Rips distance) — עמ' 149
    - Definition 6.2 (Hausdorff distance) — עמ' 150
    - Definition 6.3 (Gromov-Hausdorff distance) — עמ' 150
- **6.2 Approximation via data sparsification** — עמ' 150
  - 6.2.1 Data sparsification for Rips filtration via reweighting — עמ' 151
    - Definition 6.4 (Nets and net-tower) — עמ' 151
    - Definition 6.5 (Sparse (Vietoris-) — עמ' 152
  - 6.2.2 Approximation via simplicial tower — עמ' 156
    - Definition 6.6 (Weakly interleaving of vector space towers) — עמ' 157
- **6.3 Homology inference from PCDs** — עמ' 158
  - 6.3.1 Distance field and feature sizes — עמ' 158
    - Definition 6.7 (Distance field) — עמ' 158
    - Definition 6.8 (Local feature size and reach) — עמ' 159
    - Definition 6.9 (Generalized vector field) — עמ' 159
    - Definition 6.10 (Weak feature size) — עמ' 160
  - 6.3.2 Data on manifold — עמ' 160
  - 6.3.3 Data on a compact set — עמ' 161
- **6.4 Homology inference for scalar fields** — עמ' 162
  - 6.4.1 Problem setup — עמ' 163
    - Definition 6.11 (Nested pair filtration) — עמ' 163
    - Definition 6.12 (Strong convexity) — עמ' 164
    - Definition 6.13  — עמ' 164
  - 6.4.2 Inference guarantees — עמ' 164
- **6.5 Notes and Exercises** — עמ' 166

## פרק 7: Reeb Graphs — [ch07.md](ch07.md) (עמ' 169–188)

- **7.1 Reeb graph: Definitions and properties** — עמ' 170
    - Definition 7.1 (Reeb graph) — עמ' 170
- **7.2 Algorithms in the PL-setting** — עמ' 172
    - Definition 7.3 (Augmented Reeb) — עמ' 173
  - 7.2.1 An O(m log m) time algorithm via dynamic graph connectivity — עמ' 173
  - 7.2.2 A randomized algorithm with O(m log m) expected time — עמ' 176
  - 7.2.3 Homology groups of Reeb graphs — עמ' 179
    - Theorem 7.3 ([107]) — עמ' 179
- **7.3 Distances for Reeb graphs** — עמ' 181
  - 7.3.1 Interleaving distance — עמ' 182
    - Definition 7.5 (Reeb graph interleaving) — עמ' 183
    - Definition 7.6 (Interleaving distance) — עמ' 184
  - 7.3.2 Functional distortion distance — עמ' 184
    - Definition 7.7 (Function-induced metric) — עמ' 184
    - Definition 7.8 (Functional distortion distance) — עמ' 184
    - Theorem 7.6 (Bi-Lipschitz equivalence) — עמ' 185
    - Definition 7.9 (Stable distance) — עמ' 185
- **7.4 Notes and Exercises** — עמ' 186

## פרק 8: Topological Analysis of Graphs — [ch08.md](ch08.md) (עמ' 189–206)

- **8.1 Topological summaries for graphs** — עמ' 190
  - 8.1.1 Combinatorial graphs — עמ' 190
    - Definition 8.1 (Clique complex) — עמ' 191
  - 8.1.2 Graphs viewed as metric spaces — עמ' 191
- **8.2 Graph comparison** — עמ' 194
    - Definition 8.2 (Persistence distortion distance) — עמ' 194
- **8.3 Topological invariants for directed graphs** — עמ' 195
  - 8.3.1 Simplicial complexes for directed graphs — עמ' 195
    - Definition 8.3 (Directed clique complex) — עמ' 196
    - Definition 8.4 (Dowker complex) — עמ' 196
    - Theorem 8.5 (Dowker Duality) — עמ' 196
  - 8.3.2 Path homology for directed graphs — עמ' 196
    - Definition 8.5 (Path homology) — עמ' 198
  - 8.3.3 Computation of (persistent) path homology — עמ' 199
- **8.4 Notes and Exercises** — עמ' 204

## פרק 9: Cover, Nerve, and Mapper — [ch09.md](ch09.md) (עמ' 207–234)

- **9.1 Covers and nerves** — עמ' 208
    - Definition 9.1 (Locally finite) — עמ' 211
    - Definition 9.2 (Partition of unity) — עמ' 211
  - 9.1.1 Special case of H1 — עמ' 212
- **9.2 Analysis of persistent H1-classes** — עמ' 215
- **9.3 Mapper and multiscale mapper** — עמ' 217
    - Definition 9.4 (Mapper) — עמ' 218
  - 9.3.1 Multiscale Mapper — עמ' 220
    - Definition 9.5 (Multiscale Mapper) — עמ' 221
  - 9.3.2 Persistence of H1-classes in mapper and multiscale mapper — עמ' 221
    - Definition 9.6 (Pullback metric) — עמ' 222
- **9.4 Stability** — עמ' 223
  - 9.4.1 Interleaving of cover towers and multiscale mappers — עמ' 223
    - Definition 9.7 (Interleaving of cover towers) — עמ' 223
  - 9.4.2 (c, s)-good covers — עמ' 224
    - Definition 9.8 ($(c, s) — עמ' 224
  - 9.4.3 Relation to intrinsic Čech filtration — עמ' 226
    - Definition 9.11 (Intrinsic ˇCech filtration) — עמ' 227
- **9.5 Exact Computation for PL-functions on simplicial domains** — עמ' 227
    - Definition 9.12 (Isomorphic simplicial towers) — עמ' 228
- **9.6 Approximating multiscale mapper for general maps** — עמ' 229
  - 9.6.1 Combinatorial mapper and multiscale mapper — עמ' 230
    - Definition 9.13  — עמ' 230
  - 9.6.2 Advantage of combinatorial multiscale mapper — עמ' 231
- **9.7 Notes and Exercises** — עמ' 232

## פרק 10: Discrete Morse Theory and Applications — [ch10.md](ch10.md) (עמ' 235–258)

- **10.1 Discrete Morse function** — עמ' 236
    - Definition 10.1 (Matching) — עמ' 236
    - Definition 10.2  — עמ' 236
  - 10.1.1 Discrete Morse vector field — עמ' 237
    - Definition 10.3 (DMVF) — עמ' 237
    - Definition 10.4 (Critical $V$-path) — עמ' 238
    - Definition 10.5 (Cancellation) — עמ' 238
- **10.2 Persistence based DMVF** — עמ' 239
  - 10.2.1 Persistence-guided cancellation — עמ' 240
  - 10.2.2 Algorithms — עמ' 242
- **10.3 Stable and unstable manifolds** — עמ' 246
  - 10.3.1 Morse theory revisited — עמ' 246
  - 10.3.2 (Un)Stable manifolds in DMVF — עמ' 247
- **10.4 Graph reconstruction** — עמ' 248
  - 10.4.1 Algorithm — עמ' 248
  - 10.4.2 Noise model — עמ' 250
    - Definition 10.6 ($(\beta , \nu , \omega ) — עמ' 250
  - 10.4.3 Theoretical guarantees — עמ' 251
- **10.5 Applications** — עמ' 253
  - 10.5.1 Road network — עמ' 253
  - 10.5.2 Neuron network — עמ' 255
- **10.6 Notes and Exercises** — עמ' 256

## פרק 11: Multiparameter Persistence and Decomposition — [ch11.md](ch11.md) (עמ' 259–296)

- **11.1 Multiparameter persistence modules** — עמ' 262
  - 11.1.1 Persistence modules as graded modules — עמ' 262
    - Definition 11.1 (Polynomial ring) — עמ' 262
    - Definition 11.2 (Graded module) — עמ' 262
    - Definition 11.3 (Graded module $R) — עמ' 263
    - Definition 11.4  — עמ' 263
    - Definition 11.5  — עמ' 263
    - Definition 11.6 (Morphism) — עמ' 264
    - Definition 11.7 (Shifted module) — עמ' 265
    - Definition 11.8 (Free module) — עמ' 265
    - Definition 11.9 (Homogeneous element) — עמ' 265
- **11.2 Presentations of persistence modules** — עמ' 265
    - Definition 11.10 (Decomposition) — עמ' 265
    - Definition 11.11 (Isomorphic morphisms) — עמ' 265
    - Definition 11.12 (Morphism decomposition) — עמ' 266
  - 11.2.1 Presentation and its decomposition — עמ' 266
    - Definition 11.13 (Presentation) — עמ' 266
    - Definition 11.14 (Presentation matrix) — עמ' 266
- **11.3 Presentation matrix: diagonalization and simplification** — עמ' 268
    - Definition 11.15 (Diagonalization) — עמ' 269
  - 11.3.1 Simplification — עמ' 270
- **11.4 Total diagonalization algorithm** — עמ' 272
  - 11.4.1 Running TotDiagonalize on the working example in Figure 11.5 — עמ' 280
- **11.5 Computing presentations** — עמ' 283
  - 11.5.1 Graded chain, cycle, and boundary modules — עמ' 283
  - 11.5.2 Multiparameter filtration, zero-dimensional homology — עמ' 285
  - 11.5.32 -parameter filtration, multi-dimensional homology — עמ' 285
  - 11.5.4 d > 2-parameter filtration, multi-dimensional homology — עמ' 286
  - 11.5.5 Time complexity — עמ' 287
- **11.6 Invariants** — עמ' 288
  - 11.6.1 Rank invariants — עמ' 288
    - Definition 11.17 (Support) — עמ' 288
    - Definition 11.18 (Rank invariant) — עמ' 288
    - Definition 11.19 (Multirank invariant) — עמ' 289
  - 11.6.2 Graded Betti numbers and blockcodes — עמ' 289
    - Definition 11.20 (Free resolution) — עמ' 289
    - Definition 11.21 (Graded Betti numbers) — עמ' 290
    - Definition 11.22 (Persistent graded Betti numbers) — עמ' 290
    - Definition 11.23 (Blockcode) — עמ' 291
- **11.7 Notes and Exercises** — עמ' 293

## פרק 12: Multiparameter Persistence and Distances — [ch12.md](ch12.md) (עמ' 297–316)

- **12.1 Persistence modules from categorical viewpoint** — עמ' 299
    - Definition 12.1 (Category) — עמ' 299
    - Definition 12.2 (Functor) — עמ' 299
    - Definition 12.3 (Natural transformation) — עמ' 300
    - Definition 12.4 (Persistence module) — עמ' 300
    - Definition 12.5 (Finite type) — עמ' 300
    - Definition 12.6 (Shift) — עמ' 300
- **12.2 Interleaving distance** — עמ' 300
    - Definition 12.7 (Interleaving) — עמ' 300
    - Definition 12.8 (Interleaving distance) — עמ' 301
- **12.3 Matching distance** — עמ' 301
  - 12.3.1 Computing matching distance — עמ' 302
    - Definition 12.10 (Point pair type) — עמ' 302
    - Definition 12.11 (Push) — עמ' 303
- **12.4 Bottleneck distance** — עמ' 305
    - Definition 12.12 (Matching) — עמ' 305
    - Definition 12.13 (Bottleneck distance) — עמ' 305
  - 12.4.1 Interval decomposable modules — עמ' 306
    - Definition 12.14 (Interval) — עמ' 306
    - Definition 12.15  — עמ' 306
    - Definition 12.16 (Interval decomposable module) — עמ' 306
    - Definition 12.17 (Rectangle) — עמ' 306
  - 12.4.2 Bottleneck distance for 2-parameter interval decomposable modules — עמ' 307
    - Definition 12.18 (Intersection module) — עמ' 308
    - Definition 12.19 (Valid intersection) — עמ' 309
    - Definition 12.20 (Diagonal projection and distance) — עמ' 309
    - Definition 12.21 (Trivializable intersection) — עמ' 310
  - 12.4.3 Algorithm to compute dI for intervals — עמ' 312
    - Definition 12.22 (Candidate set) — עמ' 312
- **12.5 Notes and Exercises** — עמ' 313

## פרק 13: Topological Persistence and Machine Learning — [ch13.md](ch13.md) (עמ' 317–334)

- **13.1 Feature vectorization of persistence diagrams** — עמ' 318
  - 13.1.1 Persistence landscape — עמ' 318
    - Definition 13.1 (Persistence landscape) — עמ' 319
  - 13.1.2 Persistence scale space (PSS) kernel — עמ' 320
    - Definition 13.2 (Positive, negative semi-definite kernel) — עמ' 320
    - Definition 13.3 (Persistence scale space kernel (PSSK) — עמ' 321
  - 13.1.3 Persistence images — עמ' 321
    - Definition 13.4 (Persistence image) — עמ' 321
  - 13.1.4 Persistence weighted Gaussian kernel (PWGK) — עמ' 322
    - Definition 13.5 (Persistence weighted kernel) — עמ' 322
  - 13.1.5 Sliced Wasserstein kernel — עמ' 324
    - Definition 13.6 (Sliced Wasserstein distance) — עמ' 324
  - 13.1.6 Persistence Fisher kernel — עמ' 325
    - Definition 13.7 (Persistence Fisher (PF) — עמ' 325
- **13.2 Optimizing topological loss functions** — עמ' 326
  - 13.2.1 Topological regularizer — עמ' 326
  - 13.2.2 Gradients of a persistence-based topological function — עמ' 328
- **13.3 Statistical treatment of topological summaries** — עמ' 330
- **13.4 Bibliographical notes** — עמ' 332
