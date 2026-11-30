---
url: https://arxiv.org/abs/2611.16570v1
published: 2026-11-12T09:55:55+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# On graceful labeling of Jahangir graphs

For a graph with $q$ edges, a graceful labeling assigns distinct integers from $\{0,\ldots,q\}$ to its vertices so that the absolute differences across the edges are exactly $1,\ldots,q$. A Jahangir graph $J_{n,m}$, with $n\geq 2$ and $m\geq 3$, consists of an outer cycle on $nm$ vertices and a hub joined to $m$ equally spaced vertices of that cycle, with $q=(n+1)m$ edges. This family of graphs is known to be graceful. In this paper we strengthen the gracefulness property of such graphs by assigning labels to their vertices through a parametric formula. These labeled graphs have a monotonicity property: deleting an edge from the outer cycle leaves a path whose edge differences, in the negative orientation, are strictly increasing for even $n$ and strictly decreasing for odd $n$. The starting observation is that large differences admit few endpoint pairs and require adjacencies between high and low labels. This suggests a construction based on alternating two separated label sets along the outer cycle. The formula has two parity branches, each with two cases modulo $4$. Applications are given for every case.

## 1. Introduction

Graph labeling encompasses several types of numerical assignments on graphs. A labeling assigns numbers to vertices, edges, or both, subject to prescribed conditions [12]. A graceful labeling of a graph with $q$ edges assigns distinct integers from $\{0,\ldots,q\}$ to its vertices and realizes the absolute differences $1,\ldots,q$ on adjacent vertices. Rosa introduced these assignments as $\beta$-valuations in 1967 [14]; Gardner attributed the term graceful to Golomb [5]. Gallian surveys graph labelings and known graceful families [4].

The original motivation was cyclic decomposition of complete graphs. For a graph with $q$ edges, translating graceful vertex labels modulo $2q+1$ gives isomorphic copies whose edge sets partition $K_{2q+1}$ [14, Theorem 7]; see also [3, Theorem 3.7].

We use the standard notation $P_{t}$, $C_{t}$, $K_{t}$ for paths, cycles and complete graphs on $t$ vertices, and $K_{r,s}$ for complete bipartite graphs with parts of orders $r$ and $s$ [1]. Paths admit graceful labelings by alternating small and large values [14, Theorem 2]. Caterpillars are trees whose non-leaf vertices form a path. We write $P_{k}(a_{1},\ldots,a_{k})$ for $P_{k}$ with $a_{i}$ leaves added at vertex $i$. Caterpillars are graceful [14, Theorem 2]; further graceful trees and construction operations are surveyed in [2]. A cycle $C_{t}$ is graceful exactly when $t\equiv 0$ or $3\pmod{4}$ [14, Theorem 1(b)]. Identifying an endpoint of $P_{s}$ with a vertex of $C_{t}$ gives the kite $K_{s}(C_{t})$, which is graceful for $s\geq 2$ and $t\geq 3$ [9]. An explicit labeling of $K_{3}(C_{5})$ is given in [8, Theorem 3.6].

The complete graph $K_{t}$ is graceful exactly when $t\leq 4$; Golomb proves the obstruction for $t>4$ [6, Problem 4]. Every complete bipartite graph $K_{r,s}$ is graceful [14, Theorem 6]. One may label its two parts by $0,\ldots,r-1$ and $r,2r,\ldots,sr$: their differences cover $1,\ldots,rs$ exactly once.

Families with a hub lead to Jahangir graphs. The fan $F_{t}=P_{t}+K_{1}$ joins a hub to every path vertex; the wheel $W_{t}=C_{t}+K_{1}$ uses an outer cycle. Fans are graceful for $t\geq 2$ [7, § 9, Remarks (ii)]. Identifying a leaf of a star on $k$ vertices with each path vertex produces the $k$-enriched fan $kF_{t}$ [10, Definition 5.1]. These graphs are graceful for $k,t\geq 2$ [10, Theorem 5.3]. For wheels, Imbesi and La Barbiera give explicit graceful numberings [11, Theorem 3.2], with separate assignments for even and odd outer cycle orders.

The gear $G_{m}$ subdivides each outer cycle edge of $W_{m}$ once, retaining the spokes. Replacing each outer cycle edge by a path of $n$ edges gives the multigear $(nG)_{m}$ [11, Definition 3.7]. The Jahangir graph $J_{n,m}$ consists of an outer cycle on $nm$ vertices and a hub joined to $m$ equally spaced outer cycle vertices [11, Definition 3.9]. Thus $n$ counts outer cycle edges between consecutive radial vertices and $m$ counts spokes. We have $W_{m}=J_{1,m}$ [11, Remark 3.10], while $G_{m}=J_{2,m}$ and $(nG)_{m}=J_{n,m}$ [11, Remark 3.11]. These graphs are graceful [11, Proposition 3.12]; explicit gear labelings are given in [11, Theorem 3.14]. Representative graceful labelings appear in Figure 1.

Figure 1. Graceful labelings of representative graphs.

Rofa gives a direct algebraic labeling function for rooted symmetric trees [13, Theorem 1]. For Jahangir graphs, we give an explicit graceful labeling for every $n\geq 2$ and $m\geq 3$, with monotone differences along the outer cycle after removing one edge. The repeated sectors give a natural way to describe vertex positions, but the outer cycle and spokes must be treated together: radial vertex labels occur in both sets of edge differences.

The largest differences are especially restrictive. The maximum requires adjacency between zero and the maximum available label, while the next difference permits only two endpoint pairs. This suggests reserving differences for the spokes and closing edge, then organizing the remaining assignments along the path left by removing that edge. Our construction alternates high and low label bands along this path and orders its differences monotonically. The restriction on the largest differences is necessary for every graceful labeling; the two bands and monotone order are choices of the construction. The hub and radial labels are chosen jointly to realize distinct spoke differences and keep the hub value unused on the outer cycle. Deleting one specified outer cycle edge leaves a path whose differences increase for even $n$ and decrease for odd $n$ in the negative orientation. The formula has two parity branches, each with two cases modulo $4$.

In Section 2, we fix the vertex notation and the orientation of the outer cycle, then discuss the observations that motivate the construction. In Section 3, we state the theorem and prove it by constructing the labeling. The proof treats even and odd $n$ separately, giving a common construction and verification for the cases of each parity. The corollary follows from this construction. Finally, Section 4 shows how to use the formula on individual Jahangir graphs. Each application presents the assignments in steps, relating the parameters of the formula to the vertex labels and the induced edge labels.

## 2. Definitions and motivation

For integers $n\geq 2$ and $m\geq 3$, the Jahangir graph $J_{n,m}$ consists of an outer cycle of $N=nm$ vertices and a hub $h$ joined to $m$ equally spaced outer cycle vertices [11, Definition 3.9]. It has $N+1$ vertices and $q=(n+1)m$ edges. Write the outer cycle vertices as $v_{i,t}$ in sector order, with $0\leq i<m$ and $0\leq t<n$. The radial vertices $v_{i,0}$ are adjacent to the hub. Sector $i$ is the path

$$v_{i,0},v_{i,1},\ldots,v_{i,n-1},v_{(i+1)\bmod m,0},$$

of $n$ outer cycle edges; its terminal vertex is indexed in the next sector. We take the negative orientation of the outer cycle, following the sector order above. Figure 2 shows the sectors of $J_{3,3}$.

Figure 2. The graph $J_{3,3}$ and its sectors.

A graceful labeling $f$ of a graph with $q$ edges assigns distinct integers from $\{0,\ldots,q\}$ to its vertices so that the absolute edge differences are exactly $1,\ldots,q$ [14]. The edge labels are induced by the vertex labels: each edge $uv$ receives the value $|f(u)-f(v)|$. Figure 3 shows such an assignment for $J_{3,3}$.

Figure 3. A graceful labeling of $J_{3,3}$.

The largest differences admit few endpoint pairs. Difference $q$ requires the pair $(0,q)$; difference $q-1$ allows only $(0,q-1)$ or $(1,q)$. Decreasing the difference by one adds one pair. In general, difference $d$, with $1\leq d\leq q$, requires labels $(z,z+d)$ with $0\leq z\leq q-d$, giving $q-d+1$ pairs:

$$\begin{array}[]{c|l|c}\text{Difference}&\text{Possible endpoint pairs}&\text{Number}\\ \hline\cr q&(0,q)&1\\ q-1&(0,q-1),\ (1,q)&2\\ q-2&(0,q-2),\ (1,q-1),\ (2,q)&3\\ d&(z,z+d),\quad 0\leq z\leq q-d&q-d+1.\end{array}$$

Figure 4 illustrates the count for $q=12$.

Figure 4. Candidate endpoint pairs for $q=12$.

This restriction forces high–low adjacencies for the largest differences. If $d>q/2$, its endpoint labels satisfy

$$z\leq q-d<q/2,\qquad z+d\geq d>q/2.$$

The endpoints lie on opposite sides of $q/2$. Every graceful labeling must realize all $\lceil q/2\rceil$ such differences. Since only $m$ edges are spokes, at least $\lceil q/2\rceil-m$ of these high–low adjacencies lie on the outer cycle, as illustrated by the pairs in Figure 4.

These forced adjacencies suggested two separated label bands, $H$ and $L$, with $\max L<\min H$. We alternate them along the outer cycle, apart from the closing edge when $n$ and $m$ are both odd: that edge joins two $H$ labels. All outer cycle vertices receive a label (Figure 5).

Figure 5. High and low label positions for even (a) and odd (b) outer cycles; $b=f_{n,m}(h)$.

We reserve the spoke differences and a closing difference, then seek a monotone ordering of the remaining outer cycle differences (Figure 6). This ordering and the alternation of bands are choices of the construction; neither is forced by gracefulness.

Figure 6. Strictly monotone differences along the outer cycle with one edge removed.

The hub and radial assignments must realize the reserved spoke differences while keeping the hub label unused on the outer cycle. Spoke differences need not be monotone.

## 3. Main result

###### Theorem 3.1.

If $J_{n,m}$ is a Jahangir graph with $n\geq 2$ and $m\geq 3$, then there exists a function $f_{n,m}$ which defines a graceful labeling of $J_{n,m}$: the vertex labels are distinct integers from $\{0,\ldots,q\}$, and the induced edge labels take each value in $\{1,\ldots,q\}$ exactly once, where $q=(n+1)m$.

###### Proof.

We construct $f_{n,m}$ in four cases according to $n\bmod 4$. All indices and intervals below are integer-valued; empty intervals are omitted. Write $\mathbf{1}_{\{P\}}=1$ when $P$ holds and $0$ otherwise. The closing edge joins the endpoints of the auxiliary path and has difference $c$. The formulas below align the path vertices with the sectors and assign the hub value.

$n$ even.

Let $n=2k$, $P=km$ and $a=(k+1)m$. An even sector has endpoints in the same label band; radial vertices are $k$ high positions apart. The parity of $k$ distinguishes $n\equiv 0,2\pmod{4}$. Each even case specifies the hub label $f_{n,m}(h)=b$, an increasing sequence $H_{0},\ldots,H_{P-1}$, a phase $\eta$ and $c=H_{0}$. Reserve the spoke differences

$$S=\{|H_{ki+\eta}-b|:0\leq i<m\},$$

and let $d_{1}<\cdots<d_{2P-2}$ be the elements of $\{1,\ldots,q\}\setminus(S\cup\{c,q\})$. Set

$$L_{j}=H_{j}-d_{2j+1}\quad(0\leq j<P-1),\qquad L_{P-1}=0.$$

The labels are

$$\displaystyle f_{n,m}(v_{i,2s}) \displaystyle=H_{(ki+s+\eta)\bmod P},$$

$$\displaystyle f_{n,m}(v_{i,2s+1}) \displaystyle=L_{(ki+s+\eta)\bmod P},\qquad 0\leq i<m,\quad 0\leq s<k.$$

Thus the outer cycle is the list $H_{0},L_{0},\ldots,H_{P-1},L_{P-1}$ rotated to start at $H_{\eta}$. The high sequence fixes alternate outer cycle positions, including all radial vertices. Their distances from the hub give $S$; the residual differences then determine the low labels.

Each segment $H_{j},L_{j},H_{j+1}$ realizes a pair of differences through the identity

$$H_{j+1}-H_{j}=d_{2j+2}-d_{2j+1}\quad\Longrightarrow\quad\begin{cases}H_{j}-L_{j}=d_{2j+1},\\ H_{j+1}-L_{j}=d_{2j+2}.\end{cases}$$

Once their gaps match the high increments, every residual difference is realized. Moreover,

$$L_{j}-L_{j+1}=d_{2j+3}-d_{2j+2}>0\qquad(0\leq j<P-2).$$

In the cases below, $H_{P-1}=q$, $H_{P-2}=q-1$, the last residual pair is $(q-2,q-1)$, and $L_{0}<a\leq H_{0}$. Consequently $L_{P-2}=1$, and the low labels decrease strictly to zero. The two bands are disjoint and lie in $[0,q]$. The two edges incident with $L_{P-1}=0$ supply $q$ and $c$.

Case $n\equiv 0\pmod{4}$.

Here $k$ is even. Let $g=P/2$ and set $f_{n,m}(h)=b=a+g$. Put

$$c=a,\qquad\eta=\mathbf{1}_{\{m\text{ odd and }k\equiv 0\pmod{4}\}},$$

and define

$$H_{j}=a+j+\mathbf{1}_{\{j\geq g\}}\qquad(0\leq j<P).$$

For $m=2s$ the reserved spoke set is

$$S=\{1+kj,k+kj:0\leq j<s\}.$$

For $m=2s+1$, put $t=k/2-\eta$. Then

$$S=\{t+kj:0\leq j\leq s\}\cup\{k-t+1+kj:0\leq j<s\}.$$

Case $n\equiv 2\pmod{4}$.

Here $k=n/2$ is odd, including $k=1$. Set

$$f_{n,m}(h)=b=\begin{cases}a,&m\text{ even},\\ a-k-1,&m\text{ odd}.\end{cases}$$

Take $\eta=0$ and use the following outer cycle parameters in (1):

$$\begin{array}[]{c|cc}&c&H_{j}\quad(0\leq j<P)\\ \hline\cr m\text{ even}&a+1&a+1+j\\[2.0pt] m\text{ odd}&a&a+j+\mathbf{1}_{\{j\geq(k+1)/2\}}.\end{array}$$

The spoke sets are respectively

$$S=\{1+ki:0\leq i<m\},\qquad S=\{k+1\}\cup\{k(i+1)+2:1\leq i<m\}.$$

Verification for both even cases.

For these spoke sets and $0\leq j<P-1$, the retained intervals give

$$d_{2j+2}-d_{2j+1}=H_{j+1}-H_{j}=1+\begin{cases}\mathbf{1}_{\{j=P/2-1\}},&k\text{ even},\\ \mathbf{1}_{\{j=(k-1)/2\}},&k,m\text{ odd},\\ 0,&k\text{ odd},\ m\text{ even}.\end{cases}$$

Indeed consecutive omissions leave intervals of even length, apart from the single pair crossing the displayed jump of $H$. Identity (2) therefore realizes every difference in the residual list. The two remaining outer cycle edges have differences $q$ and $c$.

The hub value is omitted from the high sequence when $k$ is even, and lies between the two bands when $k$ is odd and $m$ is even. When $k,m$ are odd, the low sequence satisfies

$$L_{k-1}=b+1,\qquad L_{k}\leq b-1,$$

so it skips the hub as well. Thus all vertex labels are distinct and lie in $[0,q]$. The spoke sets contain $m$ distinct positive values, disjoint from $\{c,q\}$; together with the residual list and the two outer cycle edges at $L_{P-1}$, they partition $\{1,\ldots,q\}$.

$n$ odd.

Let $n=2p-1$, $\varepsilon=p\bmod 2$, $K=\lceil m/2\rceil$ and $L=\lfloor m/2\rfloor$. An odd sector contained in the open path has endpoints in opposite label bands. The parity of $p$ determines the phase, distinguishing $n\equiv 1,3\pmod{4}$. Both cases use

$$\displaystyle S={} \displaystyle\{q-\varepsilon-2pr:0\leq r<K\}\cup\{p+2pr:0\leq r<L\},$$

$$\displaystyle c={} \displaystyle pm+\varepsilon\mathbf{1}_{\{m\text{ even}\}}.$$

Order $\{1,\ldots,q\}\setminus(S\cup\{c\})$ decreasingly as $d_{1},\ldots,d_{N-1}$ and put

$$x_{0}=q,\qquad x_{j}=q+\sum_{r=1}^{j}(-1)^{r}d_{r}\quad(1\leq j<N).$$

The assignment on the outer cycle is

$$f_{n,m}(v_{i,t})=x_{(ni+t+\varepsilon)\bmod N}\quad(0\leq i<m,\ 0\leq t<n).$$

The absolute differences along the auxiliary path are exactly $d_{1},\ldots,d_{N-1}$.

Case $n\equiv 1\pmod{4}$.

Here $p\geq 3$ is odd and $\varepsilon=1$. Assign

$$f_{n,m}(h)=q-1.$$

Equations (5) and (6) give all outer cycle labels.

Case $n\equiv 3\pmod{4}$.

Here $p$ is even and $\varepsilon=0$. Assign

$$f_{n,m}(h)=0.$$

The same outer cycle assignment has the following sector form. Put

$$r=p/2,\qquad M=\lfloor m/2\rfloor,\qquad A_{i}=pi,\qquad B_{i}=q-pi,\qquad\delta_{i}=\mathbf{1}_{\{i\geq M\}}.$$

Then

$$\begin{array}[]{c|cc}&f_{n,m}(v_{i,2s})&f_{n,m}(v_{i,2s+1})\\ \hline\cr i\text{ even}&B_{i}-s-\delta_{i}\mathbf{1}_{\{s\geq r\}}&A_{i}+s+1\\[2.0pt] i\text{ odd}&A_{i}+s+\delta_{i}\mathbf{1}_{\{s\geq r\}}&B_{i}-s-1.\end{array}$$

Here $0\leq i<m$, with $0\leq s<p$ in even positions and $0\leq s<p-1$ in odd positions. To identify this expression with (5), put $t_{i}=q-2pi$. For $0\leq i<m-1$, the differences through a sector and the next radial vertex are

$$t_{i}-j\quad(1\leq j<p),\qquad t_{i}-j-\delta_{i}\quad(p\leq j<2p).$$

The last sector has the internal difference set $\{1,\ldots,2p-1\}\setminus\{p\}$. These are precisely the successive blocks of the descending residual list. Since the first label is $q$, the two expressions agree.

Verification for both odd cases.

For both odd cases the hub value is $b=\varepsilon(q-1)$. The smallest element of the upper progression in $S$ and the largest element of the lower progression are

$$U=q-\varepsilon-2p(K-1),\qquad V=p+2p(L-1).$$

They satisfy $U-V=3p-\varepsilon$ and $V<c<U$; hence $S$ has $m$ distinct values and does not contain $c$.

For $0\leq i<m$, set $T_{i}=q-2pi-\varepsilon-1$. The numbers of reserved values above $T_{i}$ in the upper progression, the lower progression and $\{c\}$ are respectively $\min(i+1,K)$, $\max(0,i-K)$ and $\mathbf{1}_{\{i\geq K\}}$. Their sum is $i+1$, so $T_{i}=d_{ni+\varepsilon+1}$. For $0\leq i<m-1$, the integer interval $[T_{i}-2p+1,T_{i}]$ therefore contains exactly one reserved value. The other $2p-1$ values form the block between successive radial positions. All reserved values have parity $\varepsilon$, opposite to $T_{i}$, so after its first term this block consists of $p-1$ consecutive pairs. Its alternating sum, with positive first sign, is $T_{i}-(p-1)=q-(2i+1)p-\varepsilon$. Hence

$$x_{n(i+1)+\varepsilon}-x_{ni+\varepsilon}=(-1)^{i+\varepsilon+1}\bigl(q-(2i+1)p-\varepsilon\bigr)\quad(0\leq i<m-1).$$

Starting from $x_{\varepsilon}=(1-\varepsilon)q$, induction yields the radial labels

$$R_{i}=f_{n,m}(v_{i,0})=\begin{cases}q-pi-\varepsilon,&i+\varepsilon\text{ even},\\ pi,&i+\varepsilon\text{ odd}.\end{cases}$$

Their distances from $b$ give exactly $S$. The final retained block consists of $\{1,\ldots,2p-\varepsilon-1\}\setminus\{p\}$ in decreasing order. Its alternating sum with positive first sign is $p$: writing $p=2r$ gives $3r-r=2r$, while $p=2r+1$ gives $(3r+1)-r=2r+1$. Thus

$$x_{N-1}=R_{m-1}+(-1)^{m+\varepsilon}p=q-c.$$

Thus the edge joining the path endpoints has difference $c$.

Finally, the strict decrease of the $d_{j}$ makes $x_{0},x_{2},\ldots$ strictly decreasing and $x_{1},x_{3},\ldots$ strictly increasing. Their closest terms are consecutive along the path and differ by $d_{N-1}=1$. The bands are therefore disjoint and lie in $[0,q]$. When $\varepsilon=0$ all path labels are positive, leaving the hub value $0$ unused. When $\varepsilon=1$, the first labels are $q,0,q-2$, leaving the hub value $q-1$ unused. The path, closure and spokes realize the disjoint sets $\{d_{1},\ldots,d_{N-1}\}$, $\{c\}$ and $S$, respectively. This proves gracefulness in all four cases. ∎

###### Corollary 3.1.

For the labeling constructed in the proof of Theorem 3.1, deleting the closing edge from the outer cycle leaves a path whose edge differences, in the negative orientation, are strictly increasing if $n$ is even and strictly decreasing if $n$ is odd.

###### Proof.

For even $n$, identity (2) gives the path differences $d_{1},\ldots,d_{2P-2},q$ in this order, with $d_{1}<\cdots<d_{2P-2}<q$. For odd $n$, (5) gives the strictly decreasing list $d_{1},\ldots,d_{N-1}$. In both cases the omitted edge has difference $c$. ∎

## 4. Applications

We apply the formulas with $m=4$ and $n=4,5,6,7$, one graph per residue class (Table 1). Each assignment step has a corresponding panel.

Table 1. Parameters of the four applications; $S$ contains the spoke differences.

| $n\bmod 4$ | Graph | $q$ | $f_{n,m}(h)$ | $S$ |
|---|---|---|---|---|
| 0 | $J_{4,4}$ | 20 | 16 | $\{1,2,3,4\}$ |
| 1 | $J_{5,4}$ | 24 | 23 | $\{3,9,17,23\}$ |
| 2 | $J_{6,4}$ | 28 | 16 | $\{1,4,7,10\}$ |
| 3 | $J_{7,4}$ | 32 | 0 | $\{4,12,24,32\}$ |

### 4.1. $J_{4,4}$

Step 1. Hub and high labels (Figure 7(a)). Here $k=2$, $P=8$, $a=12$, $g=4$ and $q=20$. Equation (3) gives

$$b=16,\qquad\eta=0,\qquad H_{j}=12+j+\mathbf{1}_{\{j\geq 4\}},\qquad H=(12,13,14,15,17,18,19,20).$$

Place these labels at alternate outer cycle positions. Assign the omitted value $16$ to the hub. The radial labels $H_{0}=12$, $H_{2}=14$, $H_{4}=17$ and $H_{6}=19$ give spoke differences $4$, $2$, $1$ and $3$. Reserve $S=\{1,2,3,4\}$ and the differences $c=12$, $q=20$ through the final zero. The residual list is

$$D=(5,6,7,8,9,10,11,13,14,15,16,17,18,19).$$

Step 2. First three low labels (Figure 7(b)). Apply $L_{j}=H_{j}-d_{2j+1}$ to $(5,6)$, $(7,8)$ and $(9,10)$:

$$L_{0}=12-5=7,\qquad L_{1}=13-7=6,\qquad L_{2}=14-9=5.$$

The segments $(12,7,13)$, $(13,6,14)$ and $(14,5,15)$ realize these three pairs of differences.

Step 3. Remaining positive low labels (Figure 7(c)). The pair $(11,13)$ matches the high increment $17-15=2$. It gives $L_{3}=15-11=4$. The remaining pairs give

$$L_{4}=17-14=3,\qquad L_{5}=18-16=2,\qquad L_{6}=19-18=1.$$

The segments through $L_{3},L_{4},L_{5},L_{6}$ realize $(11,13)$, $(14,15)$, $(16,17)$ and $(18,19)$, respectively. The first pair allows the high sequence to skip the hub label $16$.

Step 4. Zero and outer cycle closure (Figure 7(d)). Set $L_{7}=0$. The last two edges have differences

$$|20-0|=20,\qquad|0-12|=12.$$

The completed outer cycle, grouped by sectors, is

$$(12,7,13,6)\mid(14,5,15,4)\mid(17,3,18,2)\mid(19,1,20,0).$$

Its differences are $\{5,\ldots,20\}$; the spokes supply $\{1,2,3,4\}$.

(a) Hub and high labels.

(b) First three low labels.

(c) Remaining low labels.

(d) Zero and outer cycle closure.

Figure 7. Construction of $J_{4,4}$.

### 4.2. $J_{5,4}$

Step 1. Hub and starting label (Figure 8(a)). Here $p=3$, $q=24$ and $b=23$. Since $m=4$ is even, $c=pm+1=13$. The spoke set is $S=\{23,23-6,3,3+6\}=\{3,9,17,23\}$. Removing $S\cup\{13\}$ from $\{1,\ldots,24\}$ gives

$$\displaystyle D=\bigl( \displaystyle 24,22,21,20,19,18,16,15,14,12,$$

$$\displaystyle 11,10,8,7,6,5,4,2,1\bigr).$$

Set $x_{0}=24$ and use $x_{j}=x_{j-1}+(-1)^{j}d_{j}$. The sector order is $(x_{1},\ldots,x_{19},x_{0})$, with radial positions $x_{1},x_{6},x_{11},x_{16}$. Assign $23$ to the hub and $x_{0}=24$ to the last outer cycle position.

Step 2. First sector (Figure 8(b)). The first five differences give

$$\displaystyle x_{1} \displaystyle=24-24=0, \displaystyle x_{2} \displaystyle=0+22=22,$$

$$\displaystyle x_{3} \displaystyle=22-21=1, \displaystyle x_{4} \displaystyle=1+20=21,$$

$$\displaystyle x_{5} \displaystyle=21-19=2.$$

The sector is $(0,22,1,21,2)$; its radial label $0$ gives spoke difference $|23-0|=23$.

Step 3. Second sector (Figure 8(c)). Continue with $18,16,15,14,12$:

$$\displaystyle x_{6} \displaystyle=2+18=20, \displaystyle x_{7} \displaystyle=20-16=4,$$

$$\displaystyle x_{8} \displaystyle=4+15=19, \displaystyle x_{9} \displaystyle=19-14=5,$$

$$\displaystyle x_{10} \displaystyle=5+12=17.$$

The sector is $(20,4,19,5,17)$; its radial label $20$ gives spoke difference $3$.

Step 4. Third sector (Figure 8(d)). The next five differences give

$$\displaystyle x_{11} \displaystyle=17-11=6, \displaystyle x_{12} \displaystyle=6+10=16,$$

$$\displaystyle x_{13} \displaystyle=16-8=8, \displaystyle x_{14} \displaystyle=8+7=15,$$

$$\displaystyle x_{15} \displaystyle=15-6=9.$$

The sector is $(6,16,8,15,9)$; its radial label $6$ gives spoke difference $17$.

Step 5. Last sector and outer cycle closure (Figure 8(e)). The remaining differences give

$$\displaystyle x_{16} \displaystyle=9+5=14, \displaystyle x_{17} \displaystyle=14-4=10,$$

$$\displaystyle x_{18} \displaystyle=10+2=12, \displaystyle x_{19} \displaystyle=12-1=11.$$

The radial label $14$ gives spoke difference $9$. The reserved edge joins $x_{19}=11$ to $x_{0}=24$, with difference $13=c$. The completed sector order is

$$\displaystyle(0,22,1,21,2)\mid(20,4,19,5,17)$$

$$\displaystyle\mid(6,16,8,15,9)\mid(14,10,12,11,24).$$

After rotation, the last-to-first edge joins $24$ and $0$ and has difference $24$. The differences in $D$, the reserved difference $13$ and the spokes $\{3,9,17,23\}$ partition $\{1,\ldots,24\}$.

(a) Hub and starting label.

(b) First sector.

(c) Second sector.

(d) Third sector.

(e) Last sector and closure.

Figure 8. Construction of $J_{5,4}$.

### 4.3. $J_{6,4}$

Step 1. Hub and high labels (Figure 9(a)). Here $k=3$, $P=12$, $a=16$ and $q=28$. The even-$m$ branch of (4) gives

$$b=16,\qquad\eta=0,\qquad c=17,\qquad H_{j}=17+j\quad(0\leq j<12).$$

Place $H=(17,18,\ldots,28)$ at alternate outer cycle positions. The radial labels $H_{0}=17$, $H_{3}=20$, $H_{6}=23$ and $H_{9}=26$ give $S=\{1,4,7,10\}$. Removing $S\cup\{17,28\}$ leaves

$$\displaystyle D=\bigl( \displaystyle 2,3,5,6,8,9,11,12,13,14,15,16,$$

$$\displaystyle 18,19,20,21,22,23,24,25,26,27\bigr).$$

Every residual pair is consecutive, matching the unit increments of $H$.

Step 2. First sector (Figure 9(b)). Apply $L_{j}=H_{j}-d_{2j+1}$ to the first three pairs:

$$\displaystyle(2,3):\quad L_{0} \displaystyle=17-2=15,$$

$$\displaystyle(5,6):\quad L_{1} \displaystyle=18-5=13,$$

$$\displaystyle(8,9):\quad L_{2} \displaystyle=19-8=11.$$

The sector $(17,15,18,13,19,11)$ and its edge to the next radial label $20$ realize differences $2,3,5,6,8,9$.

Step 3. Second and third sectors (Figure 9(c)). The next three pairs give

$$L_{3}=20-11=9,\qquad L_{4}=21-13=8,\qquad L_{5}=22-15=7.$$

They fill the second sector $(20,9,21,8,22,7)$. The following pairs $(18,19)$, $(20,21)$ and $(22,23)$ give

$$L_{6}=23-18=5,\qquad L_{7}=24-20=4,\qquad L_{8}=25-22=3,$$

filling the third sector $(23,5,24,4,25,3)$. Low labels are at most $15$ and high labels at least $17$, leaving $16$ for the hub.

Step 4. Last sector and outer cycle closure (Figure 9(d)). The last pairs $(24,25)$ and $(26,27)$ give

$$L_{9}=26-24=2,\qquad L_{10}=27-26=1.$$

Set $L_{11}=0$. The remaining edges have differences $|28-0|=28$ and $|0-17|=17$. The completed outer cycle is

$$\displaystyle(17,15,18,13,19,11)\mid(20,9,21,8,22,7)$$

$$\displaystyle\mid(23,5,24,4,25,3)\mid(26,2,27,1,28,0).$$

Its outer cycle differences are the values in $D$ together with $17$ and $28$; the spokes supply $\{1,4,7,10\}$. Together they give $\{1,\ldots,28\}$ exactly once.

(a) Hub and high labels.

(b) First sector.

(c) Second and third sectors.

(d) Last sector and closure.

Figure 9. Construction of $J_{6,4}$.

### 4.4. $J_{7,4}$

Step 1. Hub and radial labels (Figure 10(a)). Here $p=4$, $r=2$, $M=2$ and $q=32$. The sector parameters are

$$A=(0,4,8,12),\qquad B=(32,28,24,20),\qquad\delta=(0,0,1,1).$$

Assign $0$ to the hub. The radial labels are $B_{0}=32$, $A_{1}=4$, $B_{2}=24$ and $A_{3}=12$, so $S=\{4,12,24,32\}$. Reserve $c=pm=16$. The other outer cycle differences, in decreasing order, are

$$\displaystyle D=\bigl( \displaystyle 31,30,29,28,27,26,25,23,22,21,20,19,18,17,$$

$$\displaystyle 15,14,13,11,10,9,8,7,6,5,3,2,1\bigr).$$

Step 2. First sector (Figure 10(b)). For $i=0$ and $\delta_{0}=0$, (7) gives

$$\displaystyle f_{n,m}(v_{0,2s}) \displaystyle=32-s \displaystyle(0\leq s\leq 3),$$

$$\displaystyle f_{n,m}(v_{0,2s+1}) \displaystyle=s+1 \displaystyle(0\leq s\leq 2).$$

The sector is $(32,1,31,2,30,3,29)$. Its internal differences are $31,30,29,28,27,26$; the edge to the next radial label $4$ has difference $25$.

Step 3. Second sector (Figure 10(c)). For $i=1$, $\delta_{1}=0$, so

$$\displaystyle f_{n,m}(v_{1,2s}) \displaystyle=4+s \displaystyle(0\leq s\leq 3),$$

$$\displaystyle f_{n,m}(v_{1,2s+1}) \displaystyle=27-s \displaystyle(0\leq s\leq 2).$$

The sector is $(4,27,5,26,6,25,7)$. Its internal differences are $23,22,21,20,19,18$; the edge to the next radial label $24$ has difference $17$.

Step 4. Third sector (Figure 10(d)). For $i=2$, $\delta_{2}=1$ activates the correction:

$$\displaystyle f_{n,m}(v_{2,2s}) \displaystyle=24-s-\mathbf{1}_{\{s\geq 2\}} \displaystyle(0\leq s\leq 3),$$

$$\displaystyle f_{n,m}(v_{2,2s+1}) \displaystyle=9+s \displaystyle(0\leq s\leq 2).$$

The even positions receive $24,23,21,20$ and the odd positions receive $9,10,11$. In particular, $f_{n,m}(v_{2,4})=24-2-1=21$. The sector $(24,9,23,10,21,11,20)$ has internal differences $15,14,13,11,10,9$. Its edge to radial label $12$ has difference $8$.

Step 5. Last sector and outer cycle closure (Figure 10(e)). For $i=3$, $\delta_{3}=1$, giving

$$\displaystyle f_{n,m}(v_{3,2s}) \displaystyle=12+s+\mathbf{1}_{\{s\geq 2\}} \displaystyle(0\leq s\leq 3),$$

$$\displaystyle f_{n,m}(v_{3,2s+1}) \displaystyle=19-s \displaystyle(0\leq s\leq 2).$$

The sector is $(12,19,13,18,15,17,16)$, with internal differences $7,6,5,3,2,1$. The closing difference is $|16-32|=16$. The completed outer cycle is

$$\displaystyle(32,1,31,2,30,3,29)\mid(4,27,5,26,6,25,7)$$

$$\displaystyle\mid(24,9,23,10,21,11,20)\mid(12,19,13,18,15,17,16).$$

The differences in $D$, the closing difference $16$ and the spoke differences $\{4,12,24,32\}$ partition $\{1,\ldots,32\}$.

(a) Hub and radial labels.

(b) First sector.

(c) Second sector.

(d) Third sector.

(e) Last sector and closure.

Figure 10. Construction of $J_{7,4}$.

## Acknowledgement

The research that led to the present paper was partially supported by a grant of the group of GNSAGA of INdAM, Italy.
