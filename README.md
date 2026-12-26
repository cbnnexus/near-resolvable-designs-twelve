# Thirty-seven near-resolvable designs with block size twelve

Christopher Nelson · Multitude Observatory - Multipass AI LLC · [ORCID](https://orcid.org/0009-0008-1359-2574)

These finite constructions give near-resolvable 2-(v,12,11) designs for all 37 entries of [R. J. R. Abel, Australasian Journal of Combinatorics 67 (2017), Lemma 7.6 and Table 6, pp. 39–40](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf), the values t for which that paper leaves the existence of a design on v = 12t + 1 points open. Each of v rounds partitions all but one of the v points into blocks of twelve. Each point is absent once, and every unordered pair occurs eleven times. The first twenty-eight schedules below are simple. For the others we count block occurrences with multiplicity, as in the rows with 12m = 12 in Abel's Table 5, which use eleven copies of the whole set for the resolvable ingredient. We impose no team conditions. The list is the one printed in 2017. We make no claim of priority.

## Reproduction

Run `python -I -S verify.py` with Python 3.10 or later. The script contains all the seeds, expands every round, checks every bye and pair, and counts groups as sorted tuples without identifying groups under relabeling. It uses only the standard library. The generator `cases()` yields triples of the order, an iterable of rounds, and the expected number of distinct blocks used eleven times. Each round is a list of blocks on integer labels from 0 through v−1.

| t | v | Pairs at 11 | Distinct blocks | Total blocks | Method |
|---:|---:|---:|---:|---:|---|
|7|85|3,570|595|595|One fixed point|
|12|145|10,440|1,740|1,740|One fixed point|
|11|133|8,778|1,463|1,463|Cyclic|
|18|217|23,436|3,906|3,906|Cyclic|
|42|505|127,260|21,210|21,210|Cyclic|
|68|817|333,336|55,556|55,556|Cyclic|
|88|1057|558,096|93,016|93,016|Cyclic|
|21|253|31,878|5,313|5,313|Frame 12^21 via order-3 shear, XOR on a|
|22|265|34,980|5,830|5,830|Frame 12^22 via order-3 shear + fixed hole, mod 4 on a|
|32|385|73,920|12,320|12,320|Frame 12^32 with one fixed hole, order-3 map on Z_31|
|72|865|373,680|62,280|62,280|Frame 48^18, fill GF(49)|
|132|1585|1,255,320|209,220|209,220|Frame 24^61 120^1, fill GF(25) and GF(121)|
|57|685|234,270|39,045|39,045|Mixed classes on 36 labels, q = 19|
|87|1045|545,490|90,915|90,915|Mixed classes on 36 labels, q = 29|
|267|3205|5,134,410|855,735|855,735|Mixed classes on 36 labels, q = 89|
|95|1141|650,370|108,395|108,395|Half-orbit frame 60^19, fill GF(61)|
|270|3241|5,250,420|875,070|875,070|Half-orbit frame 120^27, fill GF(121)|
|524|6289|19,772,616|3,295,436|3,295,436|Half-orbit frame 48^131, fill GF(49)|
|60|721|259,560|43,260|43,260|Frame 36^20 with one fixed hole, fill GF(37)|
|120|1441|1,037,520|172,920|172,920|Frame 72^20, two layers of the same seeds, fill GF(73)|
|90|1081|583,740|97,290|97,290|Frame 24^43 48^1, two layers over 12^43 24^1, fill GF(25) and GF(49)|
|136|1633|1,332,528|222,088|222,088|Frame 96^17, eight colours, fill GF(97)|
|143|1717|1,473,186|245,531|245,531|Frame 132^13, eleven colours, fill cyclic 133|
|153|1837|1,686,366|281,061|281,061|Frame 108^17, nine colours, fill GF(109)|
|92|1105|609,960|101,660|101,660|85 × 13|
|144|1729|1,493,856|248,976|248,976|133 × 13|
|215|2581|3,329,490|554,915|554,915|Truncation, m = 16|
|228|2737|3,744,216|624,036|624,036|Truncation, m = 17|
|116|1393|969,528|135,428|161,588|Extension, W = 85, q = 109|
|128|1537|1,180,416|153,176|196,736|Extension, W = 85, q = 121|
|164|1969|1,937,496|209,876|322,916|Extension, W = 85, q = 157|
|284|3409|5,808,936|436,316|968,156|Extension, W = 85, q = 277|
|192|2305|2,655,360|355,680|442,560|Extension, W = 133, q = 181|
|204|2449|2,997,576|383,796|499,596|Extension, W = 133, q = 193|
|240|2881|4,148,640|471,600|691,440|Extension, W = 133, q = 229|
|205|2461|3,027,030|411,865|504,505|Extension, W = 145, q = 193|
|522|6265|19,621,980|2,560,410|3,270,330|Extension over the integers modulo 493, W = 349|

All 37 entries of Table 6 are covered here.

## Eight starters

`CYCLIC` holds six cyclic starters, for v = 133, 217, 493, 505, 817 and 1057. The order 493 = 12 · 41 + 1 is not an entry of Table 6; its design is the ingredient of the last row of the table. In `CYCLIC` each order v has a multiplier g and rows (L,B). Take the blocks g^i B modulo v for 0 ≤ i < L. The resulting starter covers 1 through v−1 exactly once. The procedure `cyclic` checks the least periods and counts all ordered differences of distinct elements in a block. Every nonzero residue occurs eleven times. Translate by each residue t. The bye is t, and each ordered pair of the prescribed difference translates uniquely to the required pair. To check simplicity it suffices to subtract each point in turn from its own block. All v−1 resulting blocks through zero differ, so no two developed occurrences coincide.

For 85 use the group of order 84 with coordinates modulo 2, 2, 3, 7 in lexicographic order, plus point 84 at infinity. The map (a,b,c,d) ↦ (b,a+b,c,2d) fixes infinity. In `base` take one fixed block consisting of 84, 7, 14 and the nine listed entries. Take all three images of each moving seed, including itself. These seven blocks omit only zero. The finite ordered differences occur ten times for the eleven nonzero elements with last coordinate zero and eleven times otherwise. Translate by the group, keeping infinity fixed. The eleven finite points in the fixed block give every finite point eleven meetings with infinity. For the round missing infinity partition by last coordinate, adding exactly the missing occurrence for each pair with equal last coordinate.

For 145 use the group of order 144 with coordinates modulo 4, 4, 3, 3 in lexicographic order, plus point 144 at infinity. The map (a,b,c,d) ↦ (−b,a−b,c,d+c) has order three and fixes infinity and the points 0, 1 and 2. In `base145` take one fixed block consisting of 144, 1, 2 and the nine listed entries, the two further fixed blocks, and all three images of each of the three moving seeds, including itself. These twelve blocks omit only zero. Let U be the subgroup of order twelve whose first two coordinates are even and whose third is zero. The finite ordered differences occur ten times for the eleven nonzero elements of U and eleven times otherwise. Translate by the group, keeping infinity fixed. The eleven finite points in the first block give every finite point eleven meetings with infinity. The round missing infinity consists of the twelve cosets of U, adding exactly the missing occurrence for each pair whose difference lies in U.

## Three small frames of hole size twelve

For 253, 265 and 385 the schedule comes from a (12, 11)-frame of type 12^21, 12^22 or 12^32, filled with one extra point ∞ = v − 1. For each bye p < v − 1, append {∞} together with the eleven other points of p's hole; for bye ∞ take all holes. Since each hole has size 12, this covers every within-hole pair eleven times (ten other local byes and the last round) and every pair with ∞ eleven times (the eleven other byes of that hole).

* **v = 253 (t = 21, frame 12^21):** Finite points are four-digit words abzr in (Z_2 × Z_2) × Z_3 × Z_3 × Z_7 (bitwise XOR on a, cyclic addition on b, z, r), numbered 12(7z + r) + 3a + b, with 21 holes indexed by (z, r). The order-three shear A(a, b, z, r) = (a, b + z, z, 2r) acts on `SEEDS253`: the first six lines of twelve give three blocks each (under I, A, A²), and the last two lines of four give one block each (the union of their three images). These twenty blocks partition 12 through 251, and their 2,640 ordered differences cover every nonzero-hole label 12 through 251 eleven times and none in 0 through 11. Translate by every finite point p for bye p.
* **v = 265 (t = 22, frame 12^22):** Finite points are abzr in Z_4 × Z_3 × Z_3 × Z_7 (addition modulo 4 on a), numbered 12(7z + r) + 3a + b, with 21 finite holes plus an extra hole 252 through 263. Using the same order-three shear A on `SEEDS265`, lines i = 0, 1, 2, 3 (length 11) give three blocks each under A^j with point 252 + 3i + j adjoined; lines 4, 5, 6 (length 12) give three blocks each; these 21 blocks form P. Line 7 (length 4) gives one block Q as the union of its three A-images. P partitions 12 through 263, Q meets each (a, b) once, and the 2,640 finite ordered differences in P and Q cover 12 through 251 eleven times and 0 through 11 zero times. For finite bye p translate P by p (fixing 252 through 263); for bye 252 + 3a + b take the 21 translates Q + (a, b, z, r).
* **v = 385 (t = 32, frame 12^32):** Finite points are (a, b, y) in (Z_2 × Z_2) × Z_3 × Z_31 (XOR on a), numbered 12y + 3a + b, with 31 finite holes plus an extra hole I(i, j) = 372 + 3i + j (0 ≤ i < 4, 0 ≤ j < 3). The order-three permutation T(a, b, y) = (a, b + 1, 5y) acts on `SEEDS385`: the first four rows of 11 give three blocks each under T^j with I(i, j) adjoined; the next six rows of 12 give three blocks each; row 10 (length 4) gives one T-invariant block in P; and row 11 (length 4) gives one T-invariant block Q. P partitions 12 through 383, Q meets each (a, b) once, and the 3,960 finite ordered differences in P and Q cover 12 through 371 eleven times and 0 through 11 zero times. For finite bye 12z + 3r + s translate P by (r, s, z) (fixing I); for bye 372 + 3r + s take the 31 translates Q + (r, s, z).

The procedures `shear_frame` and `affine32` verify each starter partition, Q projection and ordered difference histogram before developing the rounds, and full enumeration confirms all pair counts equal eleven and all blocks are distinct.

## Two affine maps for the same differences

The designs on 865 and 1585 points use two maps that differ by a translation. One makes the partial class P for the finite byes, the other makes the blocks Q for the byes in an extra hole I. The finite points (a,b,y) have label hy + 3a + b. Each y gives a hole of size h. The extra hole consists of w consecutive labels starting at hq. The last label v − 1 is reserved for the filling.

* For 865 take (h,q,w) = (48,17,48) and the additive group Z₁₆ × Z₃ × Z₁₇. The P map sends (a,b,y) to (a+4,b,9y) and the Q map uses a+2 instead of a+4. Both have order m = 8.
* For 1585 take (h,q,w) = (24,61,120) and the additive group (Z₂)³ × Z₃ × Z₆₁. Add the first coordinate by XOR. Let σ swap its two low bits. The P map sends (a,b,y) to (σ(a),b+1,4y) and the Q map toggles the high bit of σ(a) as well. Both have order m = 30.

Use the rows in `ROWS865` or `ROWS1585`. Each S row gives m blocks in P by taking powers 0 through m−1 and appending successive points of I in row order. For each other row of length l set d = ml/12. For each j from 0 through d−1 unite the images at powers j, j+d, … below m into one block. Use the Q map only for Q rows. Put their blocks into Q₀ for 865 or Qⱼ for 1585. All other blocks go into P.

P partitions all points outside hole 0 and the reserved point. Translate its finite coordinates by each finite point for the round resting that point. For bye hq + hc + 3r + s, translate Q_c by (r,s,z) over all z. Each Q_c covers each (a,b) once, so these rounds partition the finite points. Across the base blocks the ordered finite differences cover each triple with last coordinate nonzero eleven times and no other triple. The program checks these conditions directly. Each block receives every finite translation, giving the required finite cross-hole pair counts. Each point of I has eleven finite partners in P, each running through the whole finite group.

Fill each hole together with the reserved point using all additive translates of the multiplicative cosets of the subgroup of order twelve. In a field of order p² use x + yi with i² = 2 for p = 5 and i² = −1 for p = 7, 11. For 865 index the hole in increasing order followed by the reserved point, using index 7x + y. For 1585 place the reserved point first and use x + py. The translate by u misses the label of u and joins the round for that bye. Combine all parts missing the reserved point into its round. The program checks the filling differences and counts the full schedules.

## Mixed classes on thirty-six labels

For 685, 1045 and 3205 the schedule comes from a frame with q = 19, 29 or 89 holes of size 36. Abel's Section 3 defines a base factorisation as a set of parallel classes whose blocks have size 12 or 6, with every point in eleven sixes and every pair counted eleven times when a shared twelve counts once and a shared six twice. Theorem 3.6 is stated for uniform ones, in which each class has a single block size. The one used here is not uniform, so the lift is given directly.

Label (i,x) by 12i+x, with i modulo 3 and x modulo 11 or a star, encoded as 11. Three classes each consist of the three layers i. One further class is given by the rows of `MIXED`: row i, column x holds the block number of (i,x). Blocks 0 and 2 are twelves and blocks 1 and 3 are sixes. The stars of layers 1 and 2 go in block 0 and the star of layer 0 in block 1. Take the 33 translates of this class under shifts of i and of x, the stars being fixed by shifts of x. The procedure `mixed36` checks that these 36 classes are partitions and that all 630 weighted pair counts, and the number of sixes through each label, equal eleven.

The points of the frame are (a,y) with a one of the 36 labels and y in the field of order q. The hole of a point is y. Each class gives one partial class missing the hole zero. A twelve, with its labels in the listed order, gets the coefficients 1 through 12, and for each nonzero t the block of all (a, c_a t). A six gets the coefficients 1 through 6, and for t from 1 to (q−1)/2 the block of all (a, c_a t) and (a, −c_a t). Each label meets every nonzero y once, so the partial class partitions the other holes. A block meets each hole at most once, since its coefficients, with their negatives in a six, are distinct modulo q. Translate by every centre y.

Two points with different labels in different holes lie together once for each shared twelve, by solving for t and the centre. For each shared six the four sign choices each give one solution, and negating both signs and t gives the same block, so they lie together twice. Two points with the same label lie together once for each six through that label, with centre their midpoint. All counts are therefore eleven. `mixed36` also counts these differences exactly for each q.

In the three layer classes the first coefficient is exchanged with the one at position 0, 1 or 2 respectively, so that the three copies give different blocks. Adjoin one extra point. On each hole with the extra point place the design of order 37 formed by the three cosets of the subgroup of order twelve, translated additively. Add its round missing label j to partial class j at that centre, and unite the rounds missing the extra point into the last round. The full enumeration confirms that no block repeats.

## Half-orbit frames

For 1141, 3241 and 6289 the schedule comes from a (12, 11)-frame of type h^q on G = H × F, where H is an abelian group of order h and F is a finite field of order q ≡ 3 (mod 4), with holes H × {y} for y in F. Points are numbered a·q + y, with a in lexicographic mixed-radix order on H:

* **v = 1141 (t = 95, frame 60^19):** H = Z_2 × Z_2 × Z_3 × Z_5, F = GF(19), β(x_1, x_2, w_3, w_5) = (x_2, x_1, −w_3, w_5), six half sets and two full blocks; filled with the GF(61) design.
* **v = 3241 (t = 270, frame 120^27):** H = Z_8 × Z_3 × Z_5, F = GF(27) = F_3[x]/(x^3 + 2x + 1) with c_0 + c_1 x + c_2 x^2 numbered c_0 + 3c_1 + 9c_2, β(a_8, a_3, a_5) = (3a_8, a_3, a_5), four half sets and eight full blocks; filled with the GF(121) design (F_11[i]/(i^2 + 1)).
* **v = 6289 (t = 524, frame 48^131):** H = Z_4 × Z_4 × Z_3, F = GF(131), β(x_1, x_2, w) = (−x_2, −x_1, w), four half sets and two full blocks; filled with the GF(49) design (F_7[i]/(i^2 + 1)).

In each case β is an order-2 automorphism of H, z is a primitive element of F, ψ(a, y) = (β(a), z·y) has order q − 1, and τ = ψ^((q−1)/2) acts as (a, y) ↦ (β(a), −y). Each half set P of 6 points yields the τ-invariant block P ∪ τ(P) and its (q − 1)/2 images under ψ; each full block of 12 points yields its q − 1 images under ψ. Together they form a partial class C_0 of h(q − 1)/12 blocks. The procedure `half_orbit_frame` verifies that C_0 partitions G \ (H × {0}) and that its ordered differences cover every (d, δ) with δ ≠ 0 exactly eleven times and none with δ = 0. Its hq translates C_0 + g therefore form a (12, 11)-frame of type h^q. Adjoin one extra point ∞ = hq and fill each hole H × {y} ∪ {∞} with the additive coset design on GF(h + 1), combining the rounds missing ∞ into the last round. Full enumeration confirms all pair counts equal eleven and all blocks are distinct.

## Twenty holes, in one or two layers

For 721 and 1441 the schedule comes from a (12, 11)-frame with twenty holes of size 36n, where n = 1 or 2: nineteen holes indexed by y modulo 19 and one further hole I. A finite point is (a,b,y,z) with a modulo 4, b modulo 9, y modulo 19 and a colour bit z < n, numbered n(36y + 9a + b) + z. The points of I are (r,e,c) with r < 4, e < 9 and c < n, numbered 684n + n(9r + e) + c, and the extra point is 720n. The map D(a,b,y) = (a, b+1, 4y) has order nine. `SEEDS20` lists 76 triples (a,b,y) in eight rows: four of eleven, two of twelve and two of four.

For n = 1 form a list P of 57 blocks. Take the nine images under D^e, 0 ≤ e < 9, of each of the first six rows, and give the image under D^e of row j < 4 the point (j,e) of I as its twelfth point. From the seventh row take three blocks, for i = 0, 1, 2: the union of its images under D^i, D^(i+3) and D^(i+6). The eighth row gives three blocks Q by the same rule. The procedure `affine20` checks that the finite points of P are exactly the 648 points with y ≠ 0, that Q meets each (a,b) once, and that the ordered differences of two finite points in a block of P or Q cover every (a,b,y) with y ≠ 0 exactly eleven times and nothing else. The round missing a finite point g is P translated by g, with I fixed. The round missing the point (a,b) of I is the union of the nineteen translates Q + (a,b,y). So each element of the group translates every block of P and of Q exactly once, and two finite points in different holes meet once per occurrence of their difference, eleven times. A point of I has eleven finite neighbours in P, so it meets every finite point eleven times.

For n = 2 use two layers h = 0, 1 and the two strings of 76 bits in `LAYERS20`, one per layer, indexed like the triples. In layer h every block of P and Q above is used twice, for w = 0 and 1: every point coming from triple i gets the colour (bit i of string h) + w modulo 2, whatever the power of D. The eleven from row j, exponent e and copy w receives the point (r,e,c) of I, where (r,c) = (j,w) in layer 0; in layer 1, r is entry j of (2,0,1,3) and c = w, except that c = 1 − w for j = 3. Call the results P_h and Q_h. The round missing the finite point (a,b,y,h) is P_h translated by (a,b,y), with colours and I fixed, and the round missing the point (a,b,h) of I is the union of the nineteen translates Q_h + (a,b,y). `affine20` checks that each P_h covers every coloured point with y ≠ 0 and every point of I once, that each Q_h meets every (a,b,z) once, that over both layers every difference with y ≠ 0 occurs eleven times for each ordered pair of colours and no other difference occurs, and that every point of I has eleven neighbours of each colour. The same counting as before gives eleven meetings for every pair of points in different holes.

In both cases list the points of each hole in increasing order, followed by the extra point, as local labels 0 to 36n. Place on them the design formed by the cosets of the subgroup of order twelve modulo 37 or 73, translated additively. Add its round missing local label s to the round of the schedule missing that point, and unite the twenty rounds missing the extra point into the last round. The full enumeration confirms that no block repeats. The two strings were found by a search; nothing here says that every such frame can be doubled.

## Forty-four holes in two layers (v = 1081)

For 1081 (t = 90) the schedule comes from a (12, 11)-frame of type 24^43 48^1 built by doubling an uncoloured 12^43 24^1 frame with two binary strings. Finite points are triples (a, b, y) in G = (Z/2)² × Z/3 × Z/43 (with a in {0, 1, 2, 3} added by XOR) together with a colour bit c in {0, 1}, numbered 24y + 6a + 2b + c. Each y gives a hole of size 24, the extra hole I consists of labels 1032 through 1079, and the reserved point is 1080. Let σ swap 1 and 2 and fix 0 and 3. The two order-six permutations T(a, b, y) = (σ(a), b, 7y) and U(a, b, y) = (σ(a), b + 1, 7y) act on the eleven rows of `ROWS1081` (88 triples in total): four `S` rows of eleven, one `F_full` row of twelve, four `F_half` rows of six, one `F_third` row of four (all under T), and one `Q` row of four (under U).

For each layer h in {0, 1}, `LAYERS1081[h]` gives one bit per printed triple in row order. Take d = 6 with exponent e for `S` and `F_full`; d = 3 with exponents e and e + 3 for `F_half`; and d = 2 with exponents e, e + 2 and e + 4 for `F_third` and `Q`. For each e < d and each bit w in {0, 1}, form one block by giving each image the colour (triple bit) XOR w, except on `F_half` at exponent e + 3 where the colour is XORed with h as well. On `S` row j append extra point 1032 + 12r + 2e + u, where (r, u) = (j, w) for h = 0 and (r, u) = ((3, 0, 1, 2)[j], w XOR [j = 2]) for h = 1. Put the `Q` blocks in Q_{h,e} and all others in P_h.

The procedure `double43` verifies directly that each P_h has 88 twelves partitioning 24 through 1079, each Q_{h,e} has two twelves projecting bijectively onto the 24 values of (a, b, c), every block has distinct finite y coordinates, the 22,176 ordered finite differences across P_0, P_1 and the four Q_{h,e} cover every one of the 2,016 keys (x − x', c, c') with nonzero y difference exactly eleven times, and every point of I has eleven finite neighbours of each colour across P_0 and P_1. Translating finite coordinates by (r, s, t) gives P_h + (r, s, t) for finite bye 24t + 6r + 2s + h and the 43 translates Q_{h,e} + (r, s, t) over all t for extra-hole bye 1032 + 24e + 6r + 2s + h (the two labellings of I, for point attachment and for round indexing, are intentional). Fill each finite hole plus 1080 with the additive coset design of order 25 over F_5[x]/(x² − 2) and I plus 1080 with the additive coset design of order 49 over F_7[x]/(x² + 1) (indexing A + Bx as A + pB), combining all parts missing 1080 into the last round. Full enumeration confirms 1,081 rounds, 97,290 distinct blocks and all 583,740 pairs eleven times each. No general doubling theorem is claimed.

## Twelve labels with eight, nine or eleven colours

For 1633, 1717 and 1837 the schedule comes from a (12, 11)-frame of type 96^17, 132^13 or 108^17. A point is (a,y,z) with a label a < 12, a hole y modulo q and a colour z in the field F of order n, numbered 12n·y + n·a + z. The extra point is 12nq.

| v | q | n | F |
|---:|---:|---:|---|
| 1633 | 17 | 8 | F_2[X]/(X^3 + X + 1), bit i the coefficient of X^i |
| 1717 | 13 | 11 | integers modulo 11 |
| 1837 | 17 | 9 | F_3[X]/(X^2 + 1), c_0 + c_1 X numbered c_0 + 3c_1 |

Without the colours this is a frame of type 12^q built like the one in the section on truncated transversal designs below, with other coefficients. For s = 0, …, 10 split the labels into the side holding 11 and s + {1, 3, 4, 5, 9} modulo 11, and its complement. Each side gets nonzero coefficients c_a, distinct up to sign modulo q. Let T be 1, …, 8 for q = 17 and (1, 2, 3, 5, 6, 9) for q = 13, one representative of each pair ±t. For each t in T a side gives one block with the two positions (a, c_a t) and (a, −c_a t) for each of its labels. A twelfth class, s = 11, has one block for each nonzero t, with the positions (a, (a+1)t). Each of the twelve classes meets every (a,y) with y ≠ 0 once.

Every position also carries a slope and an offset in F. For each s and each u in F, starter number ns + u gives every position of class s the colour slope · u + offset. The round missing the point (a,y,z) takes the blocks of starter number na + z, moves their holes by y, and uses each block n times, once for each element of F added to all its colours. The procedure `colours` checks that every starter meets each (a,y) with y ≠ 0 once, and counts the ordered pairs of positions in a block, over all 12n starters, by first label, second label, difference of holes and difference of colours: each of the 18,432, 19,008 and 20,736 keys with a nonzero difference of holes occurs eleven times, and no pair lies in one hole. Two points in different holes then meet once per occurrence, by the one shift of holes and of colours that fits. When two positions have different slopes their colour difference takes every value once as u runs through F. Positions with equal slopes are balanced by the offsets below, which is why fewer than twelve slopes suffice.

In the rules, p = a mod 2, the labels 2j and 2j+1 form pair j, and d = 0 for the position (a, c_a t) and 1 for (a, −c_a t). For two labels, their five joint splits are those s < 11 with both on one side, and the other six are their separate splits. Field elements are written by their numbers. For eight and nine colours a rule gives a key instead of a slope: in each block the distinct keys, sorted as pairs of integers, are numbered 0, 1, 2, … and that number is the slope.

**Eight colours.** On each side the labels in increasing order get the coefficients 1, …, 6. For pair j take its joint splits in increasing order with ranks 0 to 4, and its separate splits in increasing order with ranks 0 to 5.

* Joint rank 0: key (j,0), offset d. Joint rank 1: key (j,0), offset 2p + 4d.
* Joint ranks 2, 3, 4: key (j,d), offset p times 3, 5, 7 respectively.
* Separate rank r: key (j,0), offset d times 0, 2, 3, 5, 6, 7 respectively.
* Class 11: slope j, offset 4p.

**Eleven colours.** Label a has slope a modulo 11 in every class, so labels 0 and 11 share the slope 0. On a side, label 11 gets the coefficient 1 and label 0 the coefficient 7. The other labels of the side in increasing order get 2, 3, 4, 5, then 1 if label 11 is not on the side, then 6 if label 0 is not. For s < 11 a position of a label from 1 to 10 has offset s if its hole lies in T and −s otherwise. For labels 11 and 0, give their joint splits 2, 6, 7, 8, 10 the values m = 1, 3, 4, 5, 9 and their separate splits 0, 1, 3, 4, 5, 9 the values m = 0, −1, −3, −4, −5, −9. The offset is m for label 11 and 2m for label 0 at the position with d = 0, and the negative of that at the position with d = 1. In class 11 all offsets are zero.

**Nine colours.** On each side the pairs that lie on it entirely get, in order of j, the next of the coefficient pairs (1,2), (3,6), (4,8), (5,10), the even label first. The other labels of the side in increasing order get the smallest of 1, …, 8 not used so far, where 10 counts as 7. For pair j take its joint splits in the order of row j of `NINE`, with r = 0, …, 4. Its separate split of rank k in increasing order has r = 5 + ((k + j) mod 6).

* r = 4 or 10: key (a,d), offset zero.
* Otherwise: key (2j,0). Let C be 1, 2, 3, 6 for r = 0, 1, 2, 3 and 0, 4, 5, 7, 8 for r = 5, …, 9, multiplied in F by the element 4 when p = 1. The offset is C if y/2^p modulo 17 lies in T, where y is the hole of the position, and −C otherwise.
* Class 11: slope j, offset zero.

List the points of each hole in increasing order, followed by the extra point, as local labels 0 to 12n. Place on them the coset design on 97 or 109 points, or for 133 the cyclic design of `CYCLIC`, translated additively. Add its round missing local label s to the round of the schedule missing that point, and unite the rounds missing the extra point into the last round. The full enumeration confirms that no block repeats. Only these three schedules are claimed, with no general rule for other numbers of colours.

## Product with thirteen

For each base round missing x and each slope s modulo 13, include the fibre over x except (x,s). For each block with entries b_i indexed from zero take the thirteen blocks of points (b_i,si+c) as c varies. These partition the other fibres. Any two points over distinct base points meet once per common base block by interpolation. A pair in one fibre appears in eleven complements. This uses the first part of Abel Lemma 2.7, then Lemma 2.3 with e = 0.

## Two truncated transversal designs

A frame here has twelve partial classes per hole of size twelve. Each class partitions the complement of that hole. Pairs across holes occur eleven times, and no block meets a hole twice.

* For fourteen holes use the nonzero points of the affine plane of order thirteen, grouped by direction from zero. For each point p, take every line through p avoiding zero and delete p. The resulting class misses exactly its direction. Two points in different directions determine one line, on which there are eleven other choices of p.
* For q = 13 or 17 use points (y,x) in q holes indexed by y in the field, with twelve labels x. For a centre y form eleven classes from the eleven complementary splits of the labels in `frame`. Each split uses the five translated nonzero quadratic residues modulo eleven together with the last label, and their complement. Every pair shares a side five times, verifiable by enumeration. In each side list the labels in order, indexed j = 1 through 6. Form blocks using both offsets ±jt from y for each j, with t running over one representative per pair ±t of nonzero scalars. A twelfth class uses all twelve labels with distinct coefficients 1,−1,…,6,−6 multiplied by every nonzero t. These classes cover exactly the other holes once each. Across centres, two points in different holes with different labels occur twice per shared side by the four sign choices modulo simultaneous negation, then once in the last class. For equal labels they occur once per split, with centre their midpoint. This implements Abel Theorem 3.6.

In a field of order m = 16 or 17 use thirteen columns with distinct indices i. For every s,t take the points si+t in those columns and append s in a fourteenth column when its integer label is below seven. The field of order sixteen uses binary coefficients modulo X⁴+X+1. Each pair from different columns lies on exactly one such line. Replace each point by twelve copies and use the corresponding frame on each line (Abel Lemma 2.4). For each copy collect the partial classes indexed by it from all incident lines. Together they partition the other inflated columns, because each point outside its column lies on just one line with its original point.

Adjoin one shared infinity. Fill each column plus infinity with a design of order 193 or 205 for the long columns, and 85 for the short column. Append the filling round missing each copy to its partial class. Combine the filling rounds missing infinity into the final round. This covers all remaining pairs, including pairs with infinity. For 205 fill the seventeen-hole frame by the same rule using all twelve-subsets of thirteen points. For 193 use the field starter below.

## Field extension

Use [Yin and Miao, Construction 4.1](https://combinatorialpress.com/article/ars/Volume%20035/volume-35-paper-30.pdf) as in Abel Theorem 2.15. In the field of order q partition the nonzero elements into cosets of the subgroup of order twelve. Their ordered differences cover every nonzero value eleven times, since for each subgroup element r other than one, y ↦ (r−1)y is a bijection on nonzero elements. For 121 the field uses X²+1 over the field of eleven elements. Take the first (W−1)/12 cosets P by least unused representative and call the remaining cosets Q. Let T be zero together with the union of P.

Use twelve rows of q field points and W additional points f_g indexed by T. For distinct nonzero coefficients a_j, let A(g,t) contain (j,g+a_j t) in every row. For each field element t and each row i form a round as follows.

1. For all g in T replace row i in A(g,t) by f_g.
2. In row i include P shifted by a_i t.
3. If i is nonzero include all A(g,t) for g outside T. If i is zero include Q in every row j shifted by a_j t.

Only (i,a_i t) is absent. For each g in T take a further round with A(g,t) for all t and the small design's round missing f_g. This partitions all other points since each a_j is nonzero.

Same-row pairs are covered by the cosets. Cross-row pairs determine one transversal. For g outside T it occurs eleven times. For g in T the pair survives ten replacements and appears once more in the additional round. Each f_g meets a specified field point for one value of t and eleven replacements. The small design handles all pairs of additional points. Thus all pair counts are eleven. The full enumeration checks that exactly q(q−W) different blocks occur eleven times and all others once.

For 6265 = 12 · 493 + 349 the same construction runs over the integers modulo 493 = 17 · 29, which is not a field. The argument above uses the field in two places only. The coefficients a_j = j + 1 must be invertible, so that A(g,t) meets every point of a row once as t varies, and their differences must be invertible, so that two points in different rows lie on exactly one A(g,t). Both hold modulo 493, since no prime below 13 divides it. In place of the cosets take the 41 blocks of the cyclic starter on 493 points in `CYCLIC`, in the listed order: they partition the nonzero residues and their ordered differences cover every nonzero residue eleven times, which is what the same-row pairs need. P is the first 29 blocks and Q the other twelve. The small design on W = 349 points is the coset design of the field of order 349. The procedure `ring493` checks both ingredients in full before use, and the enumeration of the 6265 rounds finds 493 · 144 = 70,992 blocks eleven times each and all others once.

## Scope

Together with Abel (2017) Lemma 7.6, these 37 finite existence certificates cover all 37 entries left open in Table 6 for ordinary near-resolvable 2-(v,12,11) designs. Nine of them repeat blocks, as the table shows, and nothing here says whether simple designs exist for those nine orders. The verification is an exhaustive Python count, with no formal proof in a proof assistant.

**Project credit** - [Christopher Nelson](https://orcid.org/0009-0008-1359-2574), Multitude Observatory - Multipass AI LLC. The constructions, code, documentation and computational checks were produced by AI sessions using Gemini, GPT and Claude. For every order, a session of a model family other than the one that found the schedule rebuilt it from the written description with its own program and checked it directly. This repository is a public collection of certificates without external peer review.
