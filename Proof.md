# A cyclic inequality with one split terminal

**Theorem.** For every integer $r\ge 2$, the inequality below defines a genuine facet of the static holographic entropy cone on $N=2r+2$ parties. There are $N$ positive and $N+1$ negative terms, all of weight one. A basis of the face consists entirely of integer stars.

## The cuts

Use $n=2r+1$ circle terminals in the following order, numbered from zero, and two more terminals $B,E$. Take $Z=M_{r-1}$ as purifier. Write $L,M$ for the two blocks, and juxtapose disjoint sets for union.

```math
L_0,\ldots,L_{r-1},F,M_0,\ldots,M_{r-1}.
```

Let $W_i$ be the $r$ consecutive circle points starting at $ir$ modulo $n$, for $0\le i<n$. Thus $W_0=L$, $W_{n-1}=M$, and neighboring windows in this indexing are disjoint. All starts occur since $r$ is coprime to $n$. Define

```math
P_i= BW_i \cup \begin{cases}\{E\}& Z\in W_i\text{ or }i=0,\\ \varnothing&\text{otherwise},\end{cases}
\qquad
Q_i= W_i \cup \begin{cases}\{E\}& Z\in W_i\text{ and }i\ne n-1,\\ \varnothing&\text{otherwise}.\end{cases}
```

The proposed inequality is

```math
\boxed{\sum_{i=0}^{n-1} S(P_i)+S(BEF)\ \ge\ \sum_{i=0}^{n-1} S(Q_i)+S(BE)+S(BF).}
```

Use purity $S(U)=S(U^c)$ throughout. Restricting each cut to the circle and choosing its smaller side distinguishes the windows from one another and from the extra terms (circle sizes zero or one). Within a window the two cuts differ at $B$; the two cuts with circle side $F$ differ at $E$. Thus nothing cancels. In the raw cut listing every terminal occurs with nonzero multiplicity: the circle points have distinct window memberships of weight $r$, $E$ has $r+1$ positive window memberships, and $B$ has $n$. Complementing cuts to exclude any chosen purifier $Z$ makes $Z$ appear in zero terms while leaving every non-purifier terminal with a distinct, nonzero occurrence vector, ruling out grouping or omitting any terminal under any purifier choice.

## A contraction with a marked seam

Write the input as a ring of $n$ bits in window order and one bit $t$ for $BEF$. The outputs are a ring for $Q_i$ followed by flags $b,c$ for $BE,BF$. Unspecified bits are zero. Mark the seam between $n-1$ and zero.

* For an all-one ring set $b=1,c=t$, with empty output ring.
* Otherwise, at $t=0$, mark the first position of every maximal cyclic run of ones of odd length.
* At $t=1$ let $a,d$ be the lengths of the initial and final strings of ones in the linear word. Remove both strings and use the same odd-run rule on the remaining positions, retaining their indices. Set $b=1$ if both lengths are odd and $c=1$ if both are even. Mixed parity sets neither flag.

For an ordinary circle point other than $F$, the input ones are isolated and $t=0$, so the ring is copied. For $F$ both seam ends are zero and $t=1$, giving the copied ring and $c$. For $E$ the ring is the membership of $Z$ augmented by position zero. Its seam strings both have length one: $W_1$ and $W_{n-2}$ omit $Z$. Removing the two ends leaves precisely the required isolated ones and gives $b$. The all-one case handles $B$. This checks every boundary, including $Z$.

To check edges, first toggle $t$. The seam strings at $t=0$ form one cyclic run if nonempty. An odd total loses one mark, an even total gains one flag, including total zero. The all-one case changes only $c$.

Next delete a ring one. From an all-one ring the remainder is a single even cyclic run; at $t=1$ the two seam lengths sum to $n-1$ and exactly one flag remains. Otherwise, for any ordinary run the deletion leaves lengths $u,v$, allowing zero. If both are even the old mark disappears; if both odd the first mark stays and a second appears; for mixed parity there was no mark and one appears. Finally at $t=1$ a deletion within a seam string splits it into a shorter seam string and a detached ordinary piece of length $h$. If $h$ is odd the seam parity is unchanged and one mark appears. If $h$ is even the parity flips, toggling exactly one flag and creating no mark. This exhausts the edges. Shortest cube paths prove the distance bound for every pair.

In the graph model of Bao et al., label vertices by membership in minimum positive cuts. Output bits give feasible negative cuts by the boundary check. On every graph edge the output crossing count is at most the input count. Sum with nonnegative capacities and minimize the negative cuts to prove validity.

## A convenient expansion

Let $D$ be left minus right. First group $E$ with $Z$ in all windows, calling the resulting windows $V_i$. By complementing $ME$ and $M$ one obtains

```math
\begin{aligned}
D &= C+T, & C&=\sum_i [S(BV_i)-S(V_i)]-S(B),\\
T &= S(B)-S(BL)-S(BE)-S(BF)\\
  &\quad +S(BLE)+S(BLF)+S(BEF)-S(BLEF).
\end{aligned}
```

This is a cyclic expression plus a conditional tripartite term, not an assumption that the latter is valid separately. Both vanish on every single edge between terminals. For $T$ this follows by alternating over three blocks when an edge depends on at most two. For $C$ only edges from $B$ matter, and their value is $n-2r-1=0$. Thus every Bell pair saturates. In coordinates excluding any purifier, pairing with each party-to-purifier edge gives zero single-party coefficient sum; pairing with each other edge then gives zero pair sum. This proves superbalance.

## Coordinates and stars

On the full terminal set $H$, view an entropy vector as a complement-symmetric function vanishing at the empty set. Use nonempty even subsets $A$ as columns, with entries

```math
\widehat S(A)=2^{-|H|}\sum_{U\subseteq H}(-1)^{|U\cap A|}S(U).
```

These are invertible coordinates: the sign characters are orthogonal by pairing subsets differing in one bit of the symmetric difference, odd coefficients vanish by purity, and the constant is fixed by $S(\varnothing)=0$. There are $2^N-1$ columns. For a star supported on $K$, the two hub placements give $S(U)=\min(w(U),w(H\setminus U))$. Columns outside $A\subseteq K$ vanish by flipping an unused bit; inside, one can sum on $K$ alone with denominator $2^{|K|}$.

Take one row for each pair, the unit Bell star. For every even $K$ of size $s\ge4$, pick a center leaf $p\in K$ of weight $s-3$, the rest unit, with a single internal hub. On the cut side away from $p$, let $m$ count supported leaves. The value is $m$ except at $m=s-1$, when it is $m-2$. Equivalently it is the sum of Bell edges from $p$ to the others minus twice the indicator that the cut isolates $p$ on $K$. Thus its top character numerator is $4$ (the two exceptional subsets have odd size); the pair numerator is $-2$. In increasing support size these rows already show full ambient dimension, without requiring saturation.

For $s\ge6$ choose $p$ so no negative cut isolates it. To see existence, let $q$ count the supported circle points, so $q\ge4$. For a window cut to isolate one of them, the two gaps to its neighbors in the supported cyclic order must sum to at least $r+1$: an arc of at least $r$ positions must fit strictly between those neighbors. The sums total $2n=4r+2$, so at most three points qualify. The negative cut $BE$ isolates no circle point and $BF$ can only isolate $F$ if $B$ is absent, in which case $q\ge5$. Hence a choice exists. The Bell decomposition now gives $D\le0$, and validity gives equality. Choose the first eligible point, or alternatively for constructing a basis take the first leaf with zero gap.

## The exceptional quartets

For $s=4$ the star is unit. Call a quartet exceptional if its gap is nonzero. The complete list, each of gap two, is:

1. $B$ and three circle points with all three clockwise gaps at most $r$ (a balanced triple).
2. $E,F,L_i,M_j$ for any $i,j$.
3. $B,E,L_i,M_j$ for $j<i$.

Here is a derivation. Without $E$, only $C$ contributes, and without $B$ as well it vanishes. With $B$ and a triple, a window contributes $+1$ if it contains at most one triple point and $-1$ otherwise. If $q_2$ windows contain at least two, the gap is $2(r-q_2)$. For a balanced triple no window contains all three, and summing pair counts over the three gaps $g$ gives $q_2=\sum_g(r-g)=r-1$. Otherwise the points span an arc of length $d\le r$ in steps. The three pair counts sum to $3r-2d$, and $r-d$ windows contain all three. Subtract twice the latter to get $q_2=r$.

With $E$ but not $B$, only $T$ contributes. It vanishes if any of $L,E,F$ is missing or if their union is the entire support (by purity). Otherwise the three singles, three pairs and union give $-3+6-1=2$.

With both $B,E$, the cyclic part treats $E$ as $Z$. If $Z$ itself is supported, the grouped star has only three active terminals and is a sum of Bell edges (weights $2,1,1$); otherwise apply the balanced-triple test with $Z$ and the other two points. Two points in the same block cannot balance with $Z$, nor can $F$ and an $M_j$. For $L_i,M_j$ the only potentially excessive gap is $r+1+j-i$, giving exactly case 3. For $L_i,F$ the triple with $Z$ always balances, but $T$ contributes $1-6+3-0=-2$, canceling it. In all other two-special-terminal cases $T$ lacks an active block and vanishes.

## Connecting the missing columns

Join two exceptional quartets if their union has size five and contains no other exceptional quartet. This graph is connected:

* For type 1, any single-point move to a new balanced triple gives an edge. Indeed in the four circle points of the union all four gaps are at most $r$. Deleting a point works exactly when the two incident gaps sum to at most $r$. Opposite such sums add to $2r+1$, so exactly two deletions work. To see reachability, label the three points in cyclic order. The three deficits $r-g$ are nonnegative and sum to $r-1$. Moving one point a step transfers a unit between incident deficits. Any distribution can be reached since each pair is incident and no deficit can exceed $r-1$. To translate the whole triple one step, circulate one available unit through all three deficits in the appropriate direction. This moves each point once and restores the gaps. These operations connect all placements.
* For each $i,j$, the five points $B,E,F,L_i,M_j$ contain the type 2 quartet and exactly one other: type 1 if $j\ge i$ (the wrap gap is $r+i-j$), type 3 otherwise. All type 2 quartets are connected by changing one index at a time: their five-point unions omit $B$ and contain exactly those two type 2 quartets. Taking $i=j$ links to type 1, and every type 3 is attached.

Root a breadth-first tree at the least exceptional mask. For each parent $P$ and child $Q$, take the star on $K=P\cup Q$ with weight two on the unique leaf $p$ of $Q\setminus P$ and one elsewhere. On the side away from $p$ the value is $m$ except at $m=4$, when it is $m-2$. Thus the same Bell decomposition gives character numerators $-4$ on $P$ and $+4$ on the four other quartets: the two isolating subsets have positive sign when $p$ is absent from the column and negative otherwise. There are no larger even columns. Modulo the span of Bell pairs, which spans all pair coordinates, this row therefore equals

```math
\frac12\left(-S_P+\sum_{A\subset K,\ |A|=4,\ A\ne P} S_A\right),
```

where $S_A$ denotes a unit quartet star (top coefficient $4/16$ versus magnitude $4/32$). Exactly $P,Q$ have gap two, so the row saturates.

Order columns and corresponding rows as pairs, nonexceptional quartets, tree children in discovery order, then even supports of size at least six in increasing size. Omit the root column. Each row is zero on all later columns and has nonzero diagonal. This is a square triangular certificate of rank $2^N-2$ over the rationals. In ordinary entropy coordinates one may also delete the column $BE$ (complement if necessary): its coefficient is $-1$, so projection is injective on the equality hyperplane. Since an exceptional quartet is strict, the supporting face is proper and has exactly codimension one. This proves the theorem.

## Determinant in ordinary coordinates

In fact the absolute determinant after deleting $BE$ is a power of two. Write $d=2^N$ and let $e$ count exceptional quartets. Summing the three disjoint types gives $e=\frac{r(r+1)(2r+1)}{6}+r^2+\binom{r}{2}=\frac{r(r^2+6r-1)}{3}$ (giving $10,26,52,90,142$ for $r=2,3,4,5,6$). Insert the root star before the tree rows and restore its character column. The enlarged matrix is still triangular in character coordinates. Its absolute determinant is the product of $2^{2-s}$ over all nonempty even supports of size $s$, with an extra factor $1/2$ for each pair and each of the $e-1$ tree rows. The sum of support sizes is $(N+1)d/2$, by counting even subsets containing a fixed terminal.

To convert an ordinary row to character coordinates, choose the representatives excluding $Z$. Even characters restrict bijectively to all characters on those $N$ bits. Thus the conversion matrix is the Walsh matrix of order $d$ divided by $d$, with the empty row and column deleted. Before deletion its absolute determinant is $d^{-d/2}$ by orthogonality, and deletion preserves the magnitude because the corresponding inverse entry is one. Consequently the enlarged ordinary determinant is larger than the character determinant by $d^{d/2}$. In the enlarged ordinary matrix replace column $BE$ by the signed gap; this preserves absolute determinant since its coefficient is $-1$. Only the root row contributes, with gap two. Expanding along that column gives the requested ordinary minor:

```math
|\det A_{\widehat{BE}}|=2^{3d/2-2-\binom{N+1}{2}-e}.
```
