---
url: https://arxiv.org/abs/2611.17473v1
published: 2026-11-12T20:00:15+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# CAT(0) Coxeter cell complexes, Bipodality and the Parallel Wall Property

Coxeter cell complexes are a simultaneous generalization to cube complexes and the Davis complex of a Coxeter group. We show that 1-skeleta of CAT(0) Coxeter cell complexes isometrically embed into a CAT(0) cube complex. When the resulting cube complex is finite dimensional, we show that the condition of bipodality (satisfied by both CAT(0) cube complexes and Davis complexes of Coxeter groups) implies local finiteness of the cubulation. To this end, we show a Parallel Wall Theorem for bipodal CAT(0) Coxeter cell complexes satisfying a uniform bound on the size of a collection of pairwise intersecting walls. In particular, our methods give a new, purely geometric proof of the Parallel Wall Theorem for Coxeter groups.

## 1 Introduction

A Coxeter cell complex is a cell complex built out of polytopes whose symmetry groups are finite Coxeter groups. More precisely, Coxeter cells are Davis complexes of finite Coxeter groups, in the sense of [5]. We say a Coxeter cell complex is CAT(0) if it is built out of finitely many types of Coxeter cells and its induced piecewise Euclidean metric is a CAT(0) metric. Motivating examples of such complexes are finite dimensional cube complexes, whose $n$-cells correspond the Davis complex of the Coxeter group $(\mathbb{Z}/2\mathbb{Z})^{n}$, and the Davis complex of any Coxeter group, whose cells are formed by the Coxeter cells associated to the group’s finite parabolic subgroups. As in these examples, CAT(0) Coxeter cell complexes come equipped with a natural wallspace structure. For Coxeter groups, this wallspace structure has been thoroughly studied to deduce combinatorial properties of the groups. At the heart of this study lie two key properties:

The BPI Property (Bounded Pairwise Intersections): There is a bound, depending only on the complex, on the number of pairwise intersecting walls.

The PW Property (Parallel Wall Property): There is a constant $C$, depending only on the complex, such that for any wall $\mathcal{W}$ and vertex $x$ at distance $\geq C$ from $\mathcal{W}$, there is a wall $\mathcal{W}^{\prime}$ separating $x$ from $\mathcal{W}$.

These two properties were first shown to hold for Coxeter groups by Brink and Howlett in [3]. In general, the PW Property is difficult to establish. We have shown the PW Property always holds in the 2-dimensional case in [10]. The question is currently open in higher dimensions. Here, we give a criterion allowing us to guarantee the PW Property.

We say that $X$ is bipodal if it satisfies the following: Suppose that $\mathcal{W},\mathcal{V}$ are intersecting walls sharing a common adjacent vertex $y$, and that $x$ is a vertex not separated from $y$ by $\mathcal{W}$ and $\mathcal{V}$. If $\mathcal{W}$ is separated from $x$ by a wall $\mathcal{W}^{\prime}$, then for any wall $\mathcal{U}\neq\mathcal{V}$ containing $\mathcal{W}\cap\mathcal{V}$, there is a wall $\mathcal{U}^{\prime}$ separating $x$ from $\mathcal{U}$. It is shown by Dyer and Hohwleg in [6] that the Davis complex of a Coxeter group is bipodal (see also [13] for an elementary proof).

###### Theorem 1.1.

Suppose that $X$ is a bipodal $\mathrm{CAT(0)}$ Coxeter cell complex satisfying the BPI Property. Then $X$ satisfies the PW Property.

We emphasize that the original proof of the Parallel Wall theorem for Coxeter groups makes extensive use of the algebraic language coming from root systems. As such, the proof of Theorem 1.1 gives a new, geometric proof of the Parallel Wall theorem.

Using the BPI and PW Properties, it can be deduced from [12] and [4] that Coxeter groups act properly on finite dimensional, locally finite CAT(0) cube complexes. In general, Sageev’s construction allows us to isometrically embed the 1-skeleton of a CAT(0) Coxeter cell complex $X$ into a cube complex $C(X)$, whose $n$-cubes correspond to collections of $n$ pairwise intersecting walls in $X$. In [9]*Thm 5.7, Hruska and Wise show that if the complex is itself locally finite, then local finiteness of $C(X)$ is equivalent to $X$ having compact-wall separation, an analog of the PW Property for compact sets. We show that for locally finite CAT(0) Coxeter cell complexes, the PW Property implies the compact-wall separation (Corollary 3.5). In particular, we obtain the following:

###### Corollary 1.2.

Suppose that $X$ is a bipodal locally finite $\mathrm{CAT(0)}$ Coxeter cell complex satisfying the BPI Property. Then $X^{(1)}$ isometrically embeds into a finite dimensional, locally finite $\mathrm{CAT(0)}$ cube complex.

Furthermore, metrically proper group actions on $X$ extend to metrically proper actions on $C(X)$ [9]. It follows, for example, that if $G$ is a group acting properly on $X$, and $G$ has a bound on the size of its finite subgroups (e.g. when the action is cocompact or, more generally, when $X$ is uniformly locally finite), then $G$ satisfies the Tits alternative [15].

###### Corollary 1.3.

If $G$ acts properly by automorphisms on a bipodal locally finite $\mathrm{CAT(0)}$ Coxeter cell complex satisfying the BPI Property, then $G$ acts properly on a locally finite, finite dimensional $\mathrm{CAT(0)}$ cube complex.

Contrary to much of the theory of CAT(0) cube complexes, we rely on the CAT(0) metric in most of our proofs. Basic results in CAT(0) geometry, as well as background on Coxeter cell complexes, can be found in Section 2. In Section 3, we recall Sageev’s construction and show Corollary 1.2 under the assumption of Theorem 1.1. In Section 4, we introduce the notion of angle between walls, and use this to give a CAT(0)-like inequality for “wall triangles”. We also generalize [3]*Lem 1.7, showing that these angles can be used to compute the distance between a vertex and a wall. Finally, we prove Theorem 1.1 in Section 5.

Acknowledgements. The author would like to thank Piotr Przytycki for his helpful discussions throughout this project, and for reviewing preliminary versions of this paper. The author would also like to thank Dani Wise for providing initial feedback on the author’s thesis, which served as the foundation for this work. We acknowledge that AI was not used in any capacity in the process of writing this paper, or proving the results therein.

## 2 Background

### 2.1 CAT(0) Geometry

Let $(X,d)$ be a geodesic metric space. We denote by $[x,y]$ a geodesic segment connecting $x$ and $y$. A geodesic triangle in $X$ consists of a triple of points $x,y,z\in X$, together with geodesic segments between the three points. We denote by $\Delta(x,y,z)$ the union of these segments. For every geodesic triangle in $X$ with vertices $x,y,z\in X$, there is a unique (up to isometry) Euclidean triangle $\overline{\Delta}(x,y,z)$ in $\mathbb{R}^{2}$, called the comparison triangle, with vertices $\overline{x},\overline{y},\overline{z}\in\mathbb{R}^{2}$ and side lengths $d_{\mathbb{R}^{2}}(\overline{x},\overline{y})=d(x,y),d_{\mathbb{R}^{2}}(\overline{x},\overline{z})=d(x,z)$ and $d_{\mathbb{R}^{2}}(\overline{y},\overline{z})=d(y,z)$. A point $\overline{p}\in[\overline{x},\overline{y}]$ (resp $[\overline{x},\overline{z}]$ and $[\overline{y},\overline{z}]$) is called a comparison point for $p\in[x,y]$ (resp $[x,z]$ and $[y,z]$) if $d_{\mathbb{R}^{2}}(\overline{x},\overline{p})=d(x,p)$.

###### Definition 2.1.

A geodesic space $X$ is CAT(0) if for any geodesic triangle $\Delta$ and comparison points $\overline{p},\overline{q}\in\overline{\Delta}$ for $p,q\in\Delta$, we have $d(p,q)\leq d_{\mathbb{R}^{2}}(\bar{p},\bar{q})$. We say that $X$ is non-positively curved if it is locally CAT(0).

It is a standard exercise to show that CAT(0) spaces are uniquely geodesic and thus contractible. Conversely, the Cartan-Hadamard theorem states that if $X$ is complete, non-positively curved and simply connected, then $X$ is CAT(0) [1]*Thm II.4.1.

There is also an equivalent definition for CAT(0) spaces in terms of angles. Given $x,y,z\in X$, the comparison angle $\overline{\angle_{z}}(x,y)$ is the Euclidean angle in the comparison triangle $\overline{\Delta}(x,y,z)$ at the vertex $\overline{z}$. Given geodesics $\gamma_{1},\gamma_{2}$ with $\gamma_{1}(0)=\gamma_{2}(0)=p$, we may then define the Alexandrov angle between $\gamma_{1}$ and $\gamma_{2}$ as

$$\angle(\gamma_{1},\gamma_{2})=\lim_{\epsilon\to 0}\sup_{t,t^{\prime}\leq\epsilon}\overline{\angle_{p}}(\gamma_{1}(t),\gamma_{2}(t^{\prime}))$$

We denote by $\angle_{z}(x,y)$ the Alexandrov angle between segments $[z,x]$ and $[z,y]$.

###### Proposition 2.2 ([1, Prop II.1.7]).

$X$ is $\mathrm{CAT(0)}$ if and only if $\angle_{z}(x,y)\leq\overline{\angle_{z}}(x,y)$ for all $x,y,z\in X$. In particular, the sum of Alexandrov angles in a geodesic triangle of a $\mathrm{CAT(0)}$ space is bounded by $\pi$.

The metric of a CAT(0) space is convex, and due to this CAT(0) spaces behave nicely with respect to their convex subsets.

###### Proposition 2.3 ([1, Prop II.2.4]).

Let $X$ be a complete $\mathrm{CAT(0)}$ space, and $C\subset X$ a closed convex subset of $X$. Then for $x\in X$, there is a unique point $\pi_{C}(x)\in C$ such that $d(x,\pi_{C}(x))=d(x,C)$. Furthermore, if $x\notin C$ then $\pi_{C}(x)$ is the unique point in $X$ satisfying $\angle_{\pi_{C}(x)}(x,y)\geq\pi/2$ for all $y\in C\setminus\{\pi_{C}(x)\}$.

As a consequence, one can show that the function $x\to d(x,C)$ is a convex function [1, Cor II.2.5], and therefore the $r$-neighborhood of $C$, defined by $N_{r}(C)=\{x\in X:d(x,C)<r\}$, is convex in $X$ for any $r\geq 0$.

### 2.2 Coxeter groups and Coxeter cell complexes

Let $\Gamma$ be a simplicial graph with edge labels taking values in $\{2,3,\dots\}$. Then the Coxeter group with defining graph $\Gamma$ is

$$W_{\Gamma}=\left\langle V(\Gamma)\Bigm|s^{2}=1,(st)^{m_{st}}=1\text{ for each}\begin{matrix}\hbox to43.37pt{\vbox to16.18pt{\pgfpicture\makeatletter\hbox{\hskip 11.55351pt\lower-6.4084pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {}{{}}{}{{{}}{\lx@inpgf@ignorespaces}{}{\lx@inpgf@ignorespaces}{}{}{}{}{}}{{}}{}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 0 0 M 1.38 0 C 1.38 0.76 0.76 1.38 0 1.38 C -0.76 1.38 -1.38 0.76 -1.38 0 C -1.38 -0.76 -0.76 -1.38 0 -1.38 C 0.76 -1.38 1.38 -0.76 1.38 0 Z M 0 0}{} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{{}{}}}{{}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-8.2205pt}{-2.15277pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -11.37 -2.98)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {}{{}}{}{{{}}{\lx@inpgf@ignorespaces}{}{\lx@inpgf@ignorespaces}{}{}{}{}{}}{{}}{}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 29.53 0 M 30.91 0 C 30.91 0.76 30.29 1.38 29.53 1.38 C 28.76 1.38 28.14 0.76 28.14 0 C 28.14 -0.76 28.76 -1.38 29.53 -1.38 C 30.29 -1.38 30.91 -0.76 30.91 0 Z M 29.53 0}{} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{24.87257pt}{-3.0754pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 34.42 -4.26)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {}{{}}{} {}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 0 0 L 29.53 0}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{5.89746pt}{4.283pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 8.16 5.93)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} \lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{matrix}\in E(\Gamma)\right\rangle$$

A Coxeter group $W_{\Gamma}$ has an associated faithful representation called the Tits representation. We consider a vector space $V$ with basis $\{\alpha_{s}\}_{s\in V(\Gamma)}$, equipped with the symmetric bilinear form $\langle\alpha_{s},\alpha_{t}\rangle=-\cos\frac{\pi}{m_{st}}$. Then $W_{\Gamma}$ acts faithfully on $V$ via

$$s\cdot v=v-2\langle\alpha_{s},v\rangle\alpha_{s}$$

for $s\in V(\Gamma)$ [5, Sec 6.12]. A Coxeter group $W_{\Gamma}$ is finite if and only if the bilinear form arising from the Tits representation is positive definite [5, Thm 6.12.9]. In this case, the representation gives an action of $W_{\Gamma}$ by isometries on a Euclidean space $V$, where conjugates of elements in $V(\Gamma)$ act by reflections along hyperplanes in $V$. These hyperplanes partition $V$ into a set of cones, on which $W_{\Gamma}$ acts transitively. The fundamental cone in $V$ is the cone supported by the hyperplanes fixed by the generators of $W_{\Gamma}$. We denote by $e$ the point at distance $\frac{1}{2}$ from each supporting hyperplane in the fundamental cone.

###### Definition 2.4.

The Coxeter cell of type $\Gamma$, denoted by $Z_{\Gamma}$, is the convex hull of $W_{\Gamma}\cdot e$.

The cell structure on $Z_{\Gamma}$ can be described in terms of the Coxeter subgroups $W_{\Gamma^{\prime}}\leq W_{\Gamma}$ generated by subgraphs $\Gamma^{\prime}\subset\Gamma$. As shown in [5, Lem 7.3.3], every codimension-1 face of a Coxeter cell $Z_{\Gamma}$ corresponds to a coset $gW_{\Gamma^{\prime}}$, where $\Gamma^{\prime}\subset\Gamma$ is a full subgraph with size $\#V(\Gamma)-1$. The face corresponding to $gW_{\Gamma^{\prime}}$ is isometric to the convex hull of $gW_{\Gamma^{\prime}}\cdot e$. Thus each $Z_{\Gamma^{\prime}}$ embeds into $Z_{\Gamma}$, allowing us to inductively define the cell structure on $Z_{\Gamma}$. In particular, the vertices of $Z_{\Gamma}$ correspond to elements of $W_{\Gamma}$, and we have a clear vertex-transitive action of $W_{\Gamma}$ on $Z_{\Gamma}$.

Figure 1: Coxeter cells of type , $\begin{matrix}\hbox to31.51pt{\vbox to21.96pt{\pgfpicture\makeatletter\hbox{\hskip 1.6143pt\lower-6.19942pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 1.96 0 C 1.96 1.08 1.08 1.96 0 1.96 C -1.08 1.96 -1.96 1.08 -1.96 0 C -1.96 -1.08 -1.08 -1.96 0 -1.96 C 1.08 -1.96 1.96 -1.08 1.96 0 Z M 0 0}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{0.0pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 0 0)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{{{}}}}{{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 21.53 19.57 C 21.53 20.65 20.65 21.53 19.57 21.53 C 18.49 21.53 17.61 20.65 17.61 19.57 C 17.61 18.49 18.49 17.61 19.57 17.61 C 20.65 17.61 21.53 18.49 21.53 19.57 Z M 19.57 19.57}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{14.14215pt}{14.14215pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 19.57 19.57)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{{{}}}}{{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 41.09 0 C 41.09 1.08 40.22 1.96 39.14 1.96 C 38.06 1.96 37.18 1.08 37.18 0 C 37.18 -1.08 38.06 -1.96 39.14 -1.96 C 40.22 -1.96 41.09 -1.08 41.09 0 Z M 39.14 0}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{28.2843pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 39.14 0)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 1.58 1.58 L 17.99 17.99}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ }}{ } {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{3.87137pt}{10.27078pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 5.36 14.21)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 21.15 17.99 L 37.56 1.58}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{}}{} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{24.41293pt}{10.27078pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 33.78 14.21)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 2.23 0 L 36.9 0}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{14.14215pt}{-3.1997pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 19.57 -4.43)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} \lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{matrix}$, and $\begin{matrix}\hbox to31.51pt{\vbox to21.96pt{\pgfpicture\makeatletter\hbox{\hskip 1.6143pt\lower-6.19942pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 1.96 0 C 1.96 1.08 1.08 1.96 0 1.96 C -1.08 1.96 -1.96 1.08 -1.96 0 C -1.96 -1.08 -1.08 -1.96 0 -1.96 C 1.08 -1.96 1.96 -1.08 1.96 0 Z M 0 0}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{0.0pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 0 0)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{{{}}}}{{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 21.53 19.57 C 21.53 20.65 20.65 21.53 19.57 21.53 C 18.49 21.53 17.61 20.65 17.61 19.57 C 17.61 18.49 18.49 17.61 19.57 17.61 C 20.65 17.61 21.53 18.49 21.53 19.57 Z M 19.57 19.57}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{14.14215pt}{14.14215pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 19.57 19.57)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{{{}}}}{{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {{}{{{}}}{{}}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{}{}{}{}{}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{fill=#000000} {}\lxSVG@fillstroke\lxSVG@drawpath@unclipped{M 41.09 0 C 41.09 1.08 40.22 1.96 39.14 1.96 C 38.06 1.96 37.18 1.08 37.18 0 C 37.18 -1.08 38.06 -1.96 39.14 -1.96 C 40.22 -1.96 41.09 -1.08 41.09 0 Z M 39.14 0}{} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{28.2843pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 39.14 0)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 1.58 1.58 L 17.99 17.99}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ }}{ } {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{3.87137pt}{10.27078pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 5.36 14.21)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 21.15 17.99 L 37.56 1.58}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{}}{} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{24.41293pt}{10.27078pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 33.78 14.21)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} {{}}{}{{}} {{{{{}}{}{}{}{}{{}}}}}{}{{{{{}}{}{}{}{}{{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 2.23 0 L 36.9 0}{fill:none} \lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lx@inpgf@ignorespaces }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{14.14215pt}{-3.1997pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 19.57 -4.43)} \pgfsys@hbox{58}\lxSVG@closescope }}} \lxSVG@closescope }}} \lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{matrix}$ (generated using SageMath [14]).

###### Definition 2.5.

A Coxeter cell complex is a Euclidean polyhedral complex whose cells are isometric to Coxeter cells. A Coxeter cell complex is CAT(0) if its set of isometry classes of cells is finite, and its induced piecewise Euclidean metric is a CAT(0) metric (as defined in [1]*Def I.7.4).

Note that in general, the induced piecewise Euclidean (pseudo)metric on a polyhedral complex may fail to be complete or even geodesic. In fact, it may fail to be a metric at all. However, these pathologies are avoided when the cell complex has a finite set of isometry classes of cells [1]*Thm I.7.19. We denote the set of isometry classes of cells in a Coxeter cell complex $X$ by $\operatorname{Shapes}(X)$.

###### Example 2.6.

Let $W_{\Gamma}$ be a Coxeter group. The Davis complex (or Davis–Moussong complex) $X=X_{\Gamma}$ has a Coxeter cell of type $\Gamma^{\prime}$ for each coset $gW_{\Gamma^{\prime}}$, where $\Gamma^{\prime}\subseteq\Gamma$ is the defining graph of a finite Coxeter subgroup $W_{\Gamma^{\prime}}\leq W_{\Gamma}$. The faces of Coxeter cells in $X$ are identified whenever they correspond to the same coset. Note that $W_{\Gamma}$ acts freely and transitively on the vertices of $X$.

###### Example 2.7.

If $\Gamma$ is the complete graph on $n$ vertices with edge labels all equal to 2, then $W_{\Gamma}=(\mathbb{Z}/2\mathbb{Z})^{n}$ and $Z_{\Gamma}$ is an $n$-dimensional cube. Thus cube complexes are also examples of Coxeter cell complexes.

The work of Moussong in [11] provides a combinatorial condition on the links of vertices in $X$ that guarantees that $X$ is CAT(0). The combinatorial link of a vertex $v\in X^{(0)}$ has a $n$-simplex for each $(n+1)$-cell incident to $v$, where each face of the simplex corresponding to a cell $Z\subset X$ corresponds to a lower dimensional cell of $Z$ incident to $v$. Vertices of the combinatorial link correspond to edges of $X$ and these vertices are connected by an edge whenever the corresponding edges in $X$ bound a $2n$-gon. The labeled link, denoted by $\operatorname{Lk}_{\ell}(v,X)$ is the combinatorial link of $v$, where edges of $\operatorname{Lk}_{\ell}(v,X)$ corresponding to $2n$-gons in $X$ have label $n$.

If $X_{\Gamma}$ is the Davis complex of the Coxeter group $W_{\Gamma}$, then $\operatorname{Lk}_{\ell}(v,X)$ has as 1-skeleton $\Gamma$, and has an $n$-simplex for each full subgraph $\Gamma^{\prime}\subset\Gamma$ with $W_{\Gamma^{\prime}}$ finite. In [11]*Cor 10.2, Moussong shows that the metric link of the identity in $X_{\Gamma}$ is CAT(1). As a consequence of Moussong’s work and [1, Thm II.5.4], we obtain:

###### Theorem 2.8.

Let $X$ be a Coxeter cell complex with $\operatorname{Shapes}(X)$ finite. Then $X$ is non-positively curved if and only if every vertex in $X$ is labelled-flag:

1.  $\operatorname{Lk}_{\ell}(v,X)$ is a simplicial complex,

2.  every full subgraph $\Gamma\subset\operatorname{Lk}_{\ell}(v,X)$ with $W_{\Gamma}$ finite spans a simplex.

When $X$ is a cube complex, then a full subgraph $\Gamma\subset\operatorname{Lk}_{\ell}(v,X)$ has $W_{\Gamma}$ finite if and only if $\Gamma$ is a clique. Simplicial complexes for in which every clique span a simplex are called flag complexes. As such, Theorem 2.8 is a natural generalization of the flag link condition typically given as the defining property of non-positively curved cube complexes [1, Thm II.5.20].

### 2.3 Walls in CAT(0) Coxeter cell complexes

Here, we develop the basic theory of walls in CAT(0) Coxeter cell complexes. As we will show, many of the definitions and properties in this section bear a striking resemblance to those present in both the theories of Coxeter groups and CAT(0) cube complexes. Most of the results in this section are direct generalizations of those in [10], and so their proofs will be omitted. We reiterate that throughout $X$ will be assumed to be a Coxeter cell complex built out of finitely many types of Coxeter cells. In particular, $X$ is a complete geodesic metric space.

A midcell in a Coxeter cell $Z=Z_{\Gamma}$ is the fixed point set of a reflection in $W_{\Gamma}$. Note that each edge $e$ in $Z$ intersects a unique midcell in $Z$, denoted by $M(e,Z)$. We say two edges $e,e^{\prime}\in Z$ are equivalent if $M(e,Z)=M(e^{\prime},Z)$. We may then extend this equivalence relation to all edges of $X$.

###### Definition 2.9.

The wall in $X$ dual to an edge $e$ of $X$ is the abstract complex $\bigsqcup_{e^{\prime}\in[e]}M(e^{\prime},Z)/\!\sim$, where the cell $M(e^{\prime},F)$ is naturally identified with the appropriate subcomplex of $M(e^{\prime},Z)$ whenever $F$ is a face of $Z$.

Figure 2: Examples of walls in a CAT(0) Coxeter cell complex

###### Remark 2.10.

In the case where $X$ is the Davis complex of a Coxeter group, walls are fixed point sets of reflections. Therefore, they are closed, convex [1, Prop II.6.2] and separate $X$ into two connected components. Furthermore, the combinatorial distance between vertices in $X$ (defined by the path metric on the 1-skeleton of $X$) is exactly the number of walls separating them. Note that two walls in a Davis complex intersect if and only if the underlying reflections generate a finite dihedral subgroup.

###### Proposition 2.11 ([10]*Prop 3.6).

Let $X$ be a $\mathrm{CAT(0)}$ Coxeter cell complex, and $\mathcal{W}$ a wall in $X$. Then

1.  The map $f:\mathcal{W}\to X$ that sends cells in $\mathcal{W}$ to their appropriate midcells in $X$ is an isometric embedding. In particular, $\mathcal{W}$ can be identified with a closed and convex subset of $X$.

2.  Under this identification, $N_{\frac{1}{2}}(\mathcal{W})$ convex, and isometric to $\mathcal{W}\times\left(-\frac{1}{2},\frac{1}{2}\right)$,

3.  $\mathcal{W}\subset X$ separates $X$ into two convex components, called (open) halfspaces.

In what follows, the wall $\mathcal{W}$ will always be identified with its image $f(\mathcal{W})\subset X$.

###### Corollary 2.12 ([10]*Cor 3.7).

The combinatorial distance (denoted by $d_{1}$) between vertices $v,w\in X^{(0)}$ is equal to the number of walls in $S(v,w)$, where $S(v,w)$ is the set of walls separating $v$ from $w$.

Figure 3: $N(\mathcal{W})$ fails to be convex in both the CAT(0) metric and the combinatorial metric.

The carrier of a wall $\mathcal{W}$, denoted by $N(\mathcal{W})$ is defined to be the union of all cells in $X$ intersecting $\mathcal{W}$. In contrast to cube complexes, the carrier is in general distinct from $N_{\frac{1}{2}}(\mathcal{W})$, and may fail to be convex both with the CAT(0) metric and the combinatorial metric on $X^{(1)}$ (Fig. 3). However, the inclusion $N(\mathcal{W})^{(1)}\hookrightarrow X^{(1)}$ remains an isometric embedding [10]*Lem 3.10.

Many of the properties enjoyed by walls are inherited by intersections of walls.

###### Definition 2.13 (c.f. [9]*Def 2.5).

Let $X$ be a CAT(0) Coxeter cell complex. A codimension-$k$ wall $\mathcal{W}^{k}$ is an intersection of $k$ walls $\mathcal{W}_{1},\dots,\mathcal{W}_{k}$ in $X$ such that for any cell $Z$ intersecting $\mathcal{W}^{k}$, $\mathcal{W}^{k}\cap Z$ is a codimension-$k$ subspace of $Z$.

In particular, a codim-$1$ wall is a wall as previously defined. We will also consider $X$ to be a codim-0 wall. Note that if $\mathcal{W}$ is a codim-$k$ wall, then $\mathcal{W}$ is still closed and convex in $X$ and $N_{\frac{1}{2}}(\mathcal{W})$ is isometric to $\mathcal{W}\times B^{k}$, where $B^{k}$ is the ball of radius $\frac{1}{2}$ in $\mathbb{R}^{k}$.

###### Lemma 2.14.

Let $\mathcal{W}^{k}$ be a codim-$k$ wall, and $\mathcal{V}$ a wall such that $\mathcal{U}=\mathcal{W}^{k}\cap\mathcal{V}$ is a non-empty, proper subset of $\mathcal{W}^{k}$. Then $\mathcal{U}$ is a codim-$(k+1)$ wall, and separates $\mathcal{W}^{k}$ into two connected components.

###### Proof.

Let $\mathcal{V}^{\pm}$ be the two halfspaces of $\mathcal{V}$. Let $Z$ be a cell whose interior intersects $\mathcal{U}$. Then $(\mathcal{W}^{k}\cap\mathcal{V})\cap Z\subsetneq\mathcal{W}^{k}\cap Z$, so $\mathcal{U}$ is codim-$(k+1)$ in $Z$ and $\mathcal{W}^{k}\cap\mathcal{V}^{\pm}$ are non-empty. Since $\mathcal{V}^{\pm}$ and $\mathcal{W}^{k}$ are convex, the sets $\mathcal{V}^{\pm}\cap\mathcal{W}^{k}$ are also convex and therefore connected. It follows that $\mathcal{V}\cap\mathcal{W}^{k}$ separates $\mathcal{W}^{k}$ into two components. ∎

## 3 Cubulating Coxeter cell complexes

We briefly summarize the description of Sageev’s construction by Hruska and Wise in [9], which in our setting associates to each CAT(0) Coxeter cell complex $X$ a connected, CAT(0) cube complex $C(X)$:

###### Definition 3.1 (c.f. [7]*Def 2.3, 2.6).

Let ${W}$ be a (possibly infinite) set of walls in $X$. A coorientation of walls in ${W}$ is an map $\sigma$ that assigns to each wall $\mathcal{W}\in{W}$ one of its halfspaces $\sigma(\mathcal{W})$. A coorientation is consistent if $\sigma(\mathcal{W}_{1})\cap\sigma(\mathcal{W}_{2})\neq\emptyset$ for any pair $\mathcal{W}_{1},\mathcal{W}_{2}\in{W}$. We say a coorientation satisfies the Descending Chain Condition (DCC) if every sequence of halfspaces $\sigma(\mathcal{W}_{1})\supseteq\sigma(\mathcal{W}_{2})\supseteq\penalty\ \dots$ with $\mathcal{W}_{k}\in{W}$ has a minimal halfspace $\sigma(\mathcal{W}_{n})$.

The vertex set of $C(X)$ is the set of all consistent coorientations of walls in $X$ satisfying the DCC. We put an edge between two coorientations if and only if the two maps differ on a single wall of $X$. Finally, vertices in $C(X)$ span a cube if and only if they span the 1-skeleton of a cube in $C(X)^{(1)}$. There is a natural bijection between the hyperplanes of $C(X)$ and the walls in $X$. By Corollary 2.12, we have an isometric embedding $X^{(1)}\subset C(X)^{(1)}$.

Observe that the edges in $C(X)$ incident to a vertex $x\in X^{(0)}\subset C(X)^{(0)}$ are in 1-1 correspondence with the set of walls that are not separated from $x$ by any other wall in $X$. We call this set the set of $x$-elementary walls, and denote it by $\mathcal{E}_{x}$. If $X$ is locally finite and satisfies the PW Property, then this set is finite for any $x\in X^{(0)}$. However, this does not a priori give us local finiteness for all of $C(X)$. More precisely, the following is a special case of [9, Thm 5.7] (see also [12]*Thm 3):

###### Theorem 3.2.

Suppose $X$ is locally finite. Then $C(X)$ is locally finite if and only if $X$ has compact-wall separation: there is a constant $f(K)$ for each compact $K\subset X$ such that any wall at distance $\geq f(K)$ from a compact subset $K$ is separated from $K$ by another wall.

Under the assumption that $X$ is equipped with a geometric group action, it can be deduced from [8]*Prop 3.7, Thm B that the PW Property implies compact-wall separation. In general, we will need the following lemma:

###### Lemma 3.3.

Suppose that $X$ satisfies the PW Property. Then there is a constant $C_{0}$ such that for any vertices $x,y\in X$ and $\mathcal{W}\in\mathcal{E}_{x}$ separating $x$ from $y$, there is a vertex $z$ lying on a combinatorial geodesic from $x$ to $y$ separated from $x$ by $\mathcal{W}$ at combinatorial distance $\leq C_{0}$ from $x$.

###### Proof.

The proof is identical to that of [13]*Lem 4.3. We reformulate their proof in the language of CAT(0) Coxeter cell complexes. Let $z\in X^{(1)}$ be a vertex as desired at minimal combinatorial distance from $x$. Note that by minimality of $z$, $\mathcal{W}$ is the only wall adjacent to $z$ separating $x$ from $z$.

Since $X$ is quasi-isometric to $X^{(1)}$, it suffices to uniformly bound the CAT(0) distance $d(z,x)$. We use the following quantities to do so:

- Let $\alpha$ be the minimal angle formed by a geodesic $[m,m^{\prime}]$ in the midcell of a cell $Z\subset X$ and a geodesic connecting $m$ to a vertex of $Z$.

- Let $C_{1}$ be the maximal distance between a vertex in a cell $Z$ and a point in a midcell of $Z$.

- Let $C_{2}$ be the uniform bound for $d(x,\pi_{\mathcal{W}}(x))$ guaranteed by the PW Property.

Now, let $m$ be the intersection of the CAT(0) geodesic $[z,x]$ with $\mathcal{W}$. Since $\mathcal{W}$ is the unique wall adjacent to $z$ intersecting $[z,x]$, the segment $[z,m]$ must be contained in a cell $Z$ (see Fig. 4). Let $Z$ be the unique such cell containing $m$ in its interior. Then we see that $\angle_{m}(x,\pi_{\mathcal{W}}(x))\geq\alpha$, and so by the CAT(0) inequality,

$$d(z,x)\leq C_{1}+d(m,x)\leq C_{1}+C_{2}\sin\alpha,$$

giving us the desired bound. ∎

Figure 4: The geodesic $[z,x]$ passes through the union of cells in $N(\mathcal{W})$ containing $z$.

###### Proposition 3.4.

Suppose $X$ satisfies the PW Property. Then there are constants $(C_{n})_{n\in\mathbb{N}}$ such that any vertex $x\in X$ at combinatorial distance $\geq C_{n}$ from a wall $\mathcal{W}$ is separated from $\mathcal{W}$ by at least $n$ distinct walls.

###### Proof.

We claim that we can take $C_{n}=n\max\{C,C_{0}\}$, where $C$ and $C_{0}$ are the constants from the PW Property and Lemma 3.3 respectively. Indeed, suppose that $x$ is at distance $\geq C_{n}$ from a wall $\mathcal{W}$. By the PW Property, there is an $x$-elementary wall $\mathcal{W}^{\prime}$ separating $x$ from $\mathcal{W}$. By Lemma 3.3, there is a vertex $x^{\prime}$ lying on a combinatorial geodesic from $x$ to $\mathcal{W}$ of length $d(x,\mathcal{W})$ such that $\mathcal{W}^{\prime}$ separates $x^{\prime}$ from $x$, and $d(x^{\prime},\mathcal{W})\geq C_{n}-C_{0}\geq C_{n-1}$. By induction, $x^{\prime}$ is separated from $\mathcal{W}$ by at least $n-1$ walls. But such walls must also separate $x$ from $\mathcal{W}$, and so $x$ is separated from $\mathcal{W}$ by at least $n$ walls. ∎

###### Corollary 3.5.

If $X$ is locally finite and satisfies the PW Property, then $C(X)$ is locally finite.

###### Proof.

If $X$ is locally finite, then the number of walls that can intersect a given compact set is also bounded. Therefore, Proposition 3.4 implies that $X$ has ball-wall separation (i.e. compact-wall separation, where the value of $f(K)$ depends only on $\operatorname{diam}(K)$). Thus $C(X)$ is locally finite by Theorem 3.2. ∎

## 4 Angles between walls

In analogy to Coxeter groups, we have a well-defined notion of angle between two intersecting codim-$k$ walls $\mathcal{W}_{1}$ and $\mathcal{W}_{2}$, provided they are contained in a common codim-$(k-1)$ wall $\mathcal{V}$. Fix first a cell $Z$ of $\mathcal{V}$ whose interior intersects $\mathcal{W}_{1}\cap\mathcal{W}_{2}$. Then $Z\cap\mathcal{W}_{1}$ and $Z\cap\mathcal{W}_{2}$ correspond to Euclidean hyperplanes in $Z$ intersecting at the center of $C$. There are now two choices of normal vectors for each hyperplane which, by Lemma 2.14, are determined by a coorientation $\sigma$ of $\mathcal{W}_{1}$ and $\mathcal{W}_{2}$ in $\mathcal{V}$. The angle between $\mathcal{W}_{1}$ and $\mathcal{W}_{2}$ in $\mathcal{V}$ with respect to $\sigma$ is $\pi$ minus the angle between the associated normal vectors in $Z$, and is denoted by $\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2})$. Since this quantity does not change when restricting to a face of $Z$ containing $\mathcal{W}_{1}\cap\mathcal{W}_{2}$, the angle $\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2})$ does not depend on our choice of $Z$.

###### Remark 4.1.

If $\mathcal{W}_{1},\mathcal{W}_{2}$ and $\mathcal{W}_{3}$ are codim-$k$-walls contained in a common codim-$(k-1)$ wall $\mathcal{V}$ and $\mathcal{W}_{1}\cap\mathcal{W}_{2}\cap\mathcal{W}_{3}$ is a codim-$(k+2)$ wall, then the angle between $\mathcal{W}_{1}\cap\mathcal{W}_{2}$ and $\mathcal{W}_{1}\cap\mathcal{W}_{3}$ can be written in terms of the angles between $\mathcal{W}_{1},\mathcal{W}_{2}$ and $\mathcal{W}_{3}$. Indeed, let $\theta_{ij}=\angle_{\mathcal{V},\sigma}(\mathcal{W}_{i},\mathcal{W}_{j})$ and let $\alpha=\angle_{\mathcal{W}_{1},\sigma}(\mathcal{W}_{1}\cap\mathcal{W}_{2},\mathcal{W}_{1}\cap\mathcal{W}_{3})$. Then by the spherical law of cosines,

$$\cos(\alpha)=\frac{\cos\theta_{23}-\cos\theta_{12}\cos\theta_{13}}{\sin\theta_{12}\sin\theta_{13}}$$

As such, if $X$ has finitely many types of Coxeter cells, the set of values taken by angles between codim-$k$ walls is finite.

###### Remark 4.2.

Suppose that $X$ is the Davis complex of a Coxeter group $W$ and that $\mathcal{W}_{r},\mathcal{W}_{q}$ are intersecting walls fixed by reflections $r,q\in W$. Let $\sigma$ be the coorientation of the $\mathcal{W}_{r}$ and $\mathcal{W}_{q}$ containing the identity in $W$. Then $\cos(\angle_{X,\sigma}(\mathcal{W}_{r},\mathcal{W}_{q}))=-\langle\alpha_{r},\alpha_{q}\rangle$, where $\alpha_{r},\alpha_{q}$ are the positive roots associated to $r$ and $q$ in the Tits representation of $W$.

###### Proposition 4.3.

Let $\mathcal{W}_{1},\mathcal{W}_{2}$ be intersecting codim-$k$ walls lying in a codim-$(k-1)$ wall $\mathcal{V}$, and let $\gamma_{1}=[x,z]$, $\gamma_{2}=[z,y]$ be geodesics in $\mathcal{W}_{1},\mathcal{W}_{2}$ respectively, such that the union $[x,z]\cup[z,y]$ is a geodesic in $\mathcal{W}_{1}\cup\mathcal{W}_{2}$, with the intrinsic path metric. Then

$$\angle(\gamma_{1},\gamma_{2})\geq\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2}),$$

where $\sigma$ is the coorientation such that $\sigma(\mathcal{W}_{2})$ contains $\gamma_{1}$ and $\sigma(\mathcal{W}_{1})$ contains $\gamma_{2}$.

We first prove Proposition 4.3 for arbitrary hyperplanes in $\mathbb{R}^{3}$. Here, we reuse the notation of $\angle_{\mathbb{R}^{3},\sigma}$ to refer to the angle between cooriented hyperplanes in $\mathbb{R}^{3}$.

###### Lemma 4.4.

Let $H_{1},H_{2}\in\mathbb{R}^{3}$ be distinct intersecting hyperplanes and let $\sigma$ be a coorientation of $H_{1}$ and $H_{2}$. Let $x\in H_{1}\cap\sigma(H_{2}),y\in H_{2}\cap\sigma(H_{1})$, and let $z\in H_{1}\cap H_{2}$ minimize $d(x,z)+d(z,y)$. Then $\angle_{z}(x,y)\geq\angle_{\mathbb{R}^{3},\sigma}(H_{1},H_{2})$.

Figure 5: Proof of Lemma 4.4

###### Proof.

Assume without loss of generality that $z=(0,0,0)$, that $\|x\|=\|y\|$, and that $H\cap H^{\prime}$ is the $Z$-axis. Let $\pi(x)$ and $\pi(y)$ be the projections of $x$ and $y$ onto the $XY$-plane. Note that $\angle_{z}(\pi(x),\pi(y))=\angle_{\mathbb{R}^{3},\sigma}(H_{1},H_{2})=:\alpha$. Write $x=\pi(x)+h(0,0,1)$ and $y=\pi(y)+h^{\prime}(0,0,1)$. By our assumption, the function

$$f(t)=\|x-t(0,0,1)\|+\|y-t(0,0,1)\|$$

is minimized at $t=0$. Thus we have $0=f^{\prime}(0)=\frac{h}{\|x\|}+\frac{h^{\prime}}{\|y\|}$, and so $h^{\prime}=-h$. Now, letting $\lambda=\|\pi(x)\|=\|\pi(y)\|$ and $\beta=\angle_{z}(x,y)$, we see that

$$\|\pi(x)-\pi(y)\|^{2}=2\lambda^{2}-2\lambda^{2}\cos\alpha\qquad\text{and}\qquad\|x-y\|^{2}=2(\lambda^{2}+h^{2})-2(\lambda^{2}+h^{2})\cos\beta$$

Additionally, the Pythagorean theorem gives us the relation $\|x-y\|^{2}=\|\pi(x)-\pi(y)\|^{2}+4h^{2}.$ Combining the three equalities above gives us that

$$cos\beta=\frac{\lambda^{2}\cos\alpha-h^{2}}{\lambda^{2}+h^{2}}$$

and so $\cos\beta-\cos\alpha=\frac{h^{2}(1-\cos\alpha)}{\lambda^{2}+h^{2}}\geq 0$. ∎

###### Proof of Proposition 4.3.

Set $Y=\mathcal{W}_{1}\cap\mathcal{W}_{2}$, so that $z\in Y$, and assume without loss of generality that $x,y$ are contained in $\mathcal{W}_{1}\cap N_{\frac{1}{2}}(\mathcal{W}_{2})$ and $\mathcal{W}_{2}\cap N_{\frac{1}{2}}(\mathcal{W}_{1})$ respectively. Note that we have an isometric embedding $i:N_{\frac{1}{2}}(Y)\hookrightarrow Y\times\mathbb{R}^{2}$, under which $\mathcal{W}_{i}\cap N_{\frac{1}{2}}(\mathcal{W}_{j})$ gets mapped into $Y\times L_{i}$ for some distinct intersecting lines $L_{1}$ and $L_{2}$ in $\mathbb{R}^{2}$. Since the projection of a geodesic onto a factor is itself geodesic, $J:=\pi_{Y}([x,z]\cup[z,y])$ is isometric to either a line segment or a point. This gives us a further isometric embedding of $J\times\mathbb{R}^{2}\hookrightarrow\mathbb{R}\times\mathbb{R}^{2}$, under which $i([x,z])$ and $i([z,y])$ map into $H_{1}=\mathbb{R}\times L_{1}$ and $H_{2}=\mathbb{R}\times L_{2}$ respectively. Now, $H_{1}$ and $H_{2}$ are hyperplanes in $\mathbb{R}^{3}$, with coorientations determined by $\sigma$, and $\angle_{\mathbb{R}^{3},\sigma}(H_{1},H_{2})=\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2})$. Therefore, by Lemma 4.4 we have that $\angle_{z}(x,y)\geq\angle_{\mathbb{R}^{3},\sigma}(H_{1},H_{2})=\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2})$. ∎

###### Corollary 4.5 (CAT(0) inequality for walls).

Suppose that $\mathcal{W}_{1},\mathcal{W}_{2},$ and $\mathcal{W}_{3}$ are three pairwise intersecting codim-$k$ walls contained in a codim-$(k-1)$ wall $\mathcal{V}$. Suppose further that the walls have empty global intersection, and let $\sigma$ be the unique coorientation of walls such that $\sigma(\mathcal{W}_{i})\supset\mathcal{W}_{j}\cap\mathcal{W}_{\ell}$ for $i,j,k$ distinct. Then

$$\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{2})+\angle_{\mathcal{V},\sigma}(\mathcal{W}_{1},\mathcal{W}_{3})+\angle_{\mathcal{V},\sigma}(\mathcal{W}_{2},\mathcal{W}_{3})\leq\pi$$

###### Proof.

Let $Y\subset\mathcal{V}$ be the union $\mathcal{W}_{1}\cup\mathcal{W}_{2}\cup\mathcal{W}_{3}$, endowed with the intrinsic path metric. By [1]*Thm II.11.1, $Y$ is non-positively curved. Also, $Y$ has fundamental group $\mathbb{Z}$, generated by geodesic triangles with vertices in $\mathcal{W}_{i}\cap\mathcal{W}_{j}$. By [2], the action of $\mathbb{Z}$ on the universal cover $\widetilde{Y}$ is hyperbolic, and so there is a geodesic line in $\widetilde{Y}$ fixed by $\mathbb{Z}$. Projecting this line onto $Y$ yields a geodesic triangle $\Delta$ with edges $\gamma_{i}\subset\mathcal{W}_{i}$. Since $\tilde{Y}\to Y$ is a local isometry, $\gamma_{i}\cup\gamma_{j}$ is geodesic in $\mathcal{W}_{i}\cup\mathcal{W}_{j}$ for each $1\leq i,j\leq 3$. By Proposition 4.3, we thus have that $\angle_{\mathcal{V},\sigma}(\mathcal{W}_{i},\mathcal{W}_{j})\leq\angle(\gamma_{i},\gamma_{j})$. Since $\mathcal{V}$ is CAT(0), Proposition 2.2 yields

$$\sum_{i<j}\angle_{\mathcal{V},\sigma}(\mathcal{W}_{i},\mathcal{W}_{j})\leq\sum_{i<j}\angle(\gamma_{i},\gamma_{j})\leq\pi$$

∎

The angles between walls provide a method to easily calculate the combinatorial distance between a vertex and a given wall, generalizing [3]*Lem 1.7:

###### Proposition 4.6.

Let $u,v\in X^{(0)}$ be adjacent vertices separated by a wall $\mathcal{W}^{\prime}$, and let $\mathcal{W}$ be a wall intersecting $\mathcal{W}^{\prime}$. Take $\sigma$ to be the coorientation of $\mathcal{W}$ and $\mathcal{W}^{\prime}$ containing $u$. Then

$$d_{1}(u,\mathcal{W})=\begin{cases}d_{1}(v,\mathcal{W})+1&\text{if }\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})>\pi/2\\ d_{1}(v,\mathcal{W})&\text{if }\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})=\pi/2\\ d_{1}(v,\mathcal{W})-1&\text{if }\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})<\pi/2\\ \end{cases}$$

The idea of the proof of Proposition 4.6 is to show that a vertex of $\mathcal{W}$ close to the CAT(0) projection $\pi_{\mathcal{W}}(u)$ minimizes $d_{1}(u,\mathcal{W})$. More precisely, we choose a particular vertex $p$ lying in the same closed halfspaces as $\pi_{\mathcal{W}}(m)$, where $m$ is the midpoint of the edge $[u,v]$. Note that there are many choices for such $p$, specified by the choice of halfspaces of the walls containing $\pi_{\mathcal{W}}(m)$. We then use Proposition 4.3 to show that the halfspace of $\mathcal{W}^{\prime}$ containing $\pi_{\mathcal{W}}(m)$ is determined by $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})$ (Lemma 4.8). Finally, to compare $d_{1}(u,p)$ with $d_{1}(u,\mathcal{W})$, we introduce the notion of a reflection and show that each wall separating $u$ from $p$ has a reflection that does not separate $u$ from $p$, except possibly for $\mathcal{W}^{\prime}$ in the case where $\mathcal{W}^{\prime}$ is perpendicular to $\mathcal{W}$.

###### Definition 4.7.

Suppose that $\mathcal{V}$ and $\mathcal{W}$ are intersecting walls in a CAT(0) Coxeter cell complex $X$. Let $Z_{\Gamma}$ be a cell whose interior intersects $\mathcal{V}\cap\mathcal{W}$. Then the intersection of $\mathcal{V}$ and $\mathcal{W}$ with $Z_{\Gamma}$ are midcells in $Z_{\Gamma}$. Thus $\mathcal{W}\cap Z_{\Gamma}$ is the fixed point set of a (unique) reflection $r\in W_{\Gamma}$. The midcell $r\cdot(\mathcal{V}\cap Z_{\Gamma})$ is the cell of a new wall $\overline{\mathcal{V}}$ in $X$ called the reflection of $\mathcal{V}$ along $\mathcal{W}$. One may check that the wall obtained through this procedure does not depend on our choice of $Z$.

###### Lemma 4.8.

Let $x\in X$, let $\mathcal{W}$ be a wall that does not contain $x$, and let $p$ be a vertex of $\mathcal{W}$ lying in all the same closed halfspaces as $\pi_{\mathcal{W}}(x)$. Suppose $\mathcal{V}$ is a wall intersecting $\mathcal{W}$ that either

1.  separates $x$ from $p$, or

2.  contains $x$ but not $\pi_{\mathcal{W}}(x)$.

Then $\angle_{X,\sigma}(\mathcal{V},\mathcal{W})<\pi/2$, where $\sigma(\mathcal{W})$ is chosen to contain $x$ and $\sigma(\mathcal{V})$ is chosen to contain $p$. Furthermore, the reflection $\overline{\mathcal{V}}$ of $\mathcal{V}$ along $\mathcal{W}$ does not satisfy either of the conditions (1) and (2) above.

Figure 6: Proof of Lemma 4.8

###### Proof.

We distinguish two cases. If $\mathcal{V}$ does not contain $\pi_{\mathcal{W}}(x)$, then the segment $[x,\pi_{\mathcal{W}}(x)]$ intersects $\mathcal{V}$ at some point $x^{\prime}$ distinct from $\pi_{\mathcal{W}}(x)$. By the CAT(0) inequality for angles (Proposition 2.2), $\angle_{z}(x^{\prime},\pi_{\mathcal{W}}(x))<\pi/2$ for any $z\in\mathcal{V}\cap\mathcal{W}$. Picking $z\in\mathcal{V}\cap\mathcal{W}$ lying on the geodesic between $x^{\prime}$ and $\pi_{\mathcal{W}}(x)$ in $\mathcal{V}\cup\mathcal{W}$ (with the intrinsic path metric on $\mathcal{V}\cup\mathcal{W}$) and applying Proposition 4.3 then gives us that $\angle_{X,\sigma}(\mathcal{V},\mathcal{W})\leq\angle_{z}(x^{\prime},\pi_{\mathcal{W}}(x))<\pi/2$. Additionally, $p$ and $\pi_{\mathcal{W}}(x)$ lie in the same halfspace of $\mathcal{V}\cap\mathcal{W}=\overline{\mathcal{V}}\cap\mathcal{W}$ (as a codim-2 wall in $\mathcal{W}$), and therefore they lie in the same halfspace of $\overline{\mathcal{V}}$. So, if $\overline{\mathcal{V}}$ satisfied (1) or (2), then after choosing $\sigma(\overline{\mathcal{V}})$ to be the halfspace containing $p$, we would have that $\angle_{X,\sigma}(\overline{\mathcal{V}},\mathcal{W})=\pi-\angle_{X,\sigma}(\mathcal{V},\mathcal{W})<\pi/2$, which is a contradiction.

Now, if $\mathcal{V}$ contains $\pi_{\mathcal{W}}(x)$, then $\pi_{\mathcal{W}}(x)$ is contained in the interior of some cell $Z$, and $p$ is the midpoint of an edge of $Z$. We may assume without loss of generality that $x$ lies in $Z$. Choose $y\in\sigma(\mathcal{V})\cap\mathcal{W}$ so that the projection of $y$ onto $\mathcal{V}\cap\mathcal{W}$ is $\pi_{\mathcal{W}}(x)$. Then $\mathcal{V}$ separates $x$ from $y$, and so the segment $[x,y]$ intersects $\mathcal{V}$ at some point $x^{\prime}$. But then

$$\angle_{X,\sigma}(\mathcal{V},\mathcal{W})=\angle_{\pi_{\mathcal{W}}(x)}(x^{\prime},y)<\angle_{\pi_{\mathcal{W}}(x)}(x,y)=\pi/2$$

as desired. A similar argument as in the first case then shows that $\overline{\mathcal{V}}$ does not separate $x$ from $y$, and therefore does not separate $x$ from $p$. ∎

Figure 7: The three cases in Proposition 4.6.

###### Proof of Proposition 4.6.

Suppose that $p^{\prime}\in\mathcal{W}\cap X^{(1)}$ minimizes $d_{1}(u,\mathcal{W})$. Let $m\in\mathcal{W}^{\prime}$ be the midpoint of the edge $[u,v]$, and let $p\in\mathcal{W}\cap X^{(1)}$ be the vertex of $\mathcal{W}$ lying in the same closed halfspaces as $\pi_{\mathcal{W}}(m)$ and separated from $p^{\prime}$ by the walls containing $\pi_{\mathcal{W}}(m)$.

We claim that if $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})\neq\pi/2$, then $d_{1}(u,p)=d_{1}(u,\mathcal{W})$, and $d_{1}(u,p)=d_{1}(u,\mathcal{W})+1$ otherwise. Observe that to compare $d_{1}(u,p)$ with $d_{1}(u,\mathcal{W})$, it suffices to look at the walls in the symmetric difference $S(p,p^{\prime})=S(u,p)\operatorname{\triangle}S(u,p^{\prime})$. Furthermore, the only wall in $S(p,p^{\prime})$ that may contain both $m$ and $\pi_{\mathcal{W}}(m)$ is $\mathcal{W}^{\prime}$ in the special case where $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})=\pi/2$.

Case 1: $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})>\pi/2$. If $\mathcal{V}\in S(p,p^{\prime})$ separates $u$ from $p$, then it either separates $m$ from $p$ or equals $\mathcal{W}^{\prime}$. By Lemma 4.8, the reflection $\overline{\mathcal{V}}$ of $\mathcal{V}$ along $\mathcal{W}$ neither separates $m$ from $p$, nor does it contain $m$ and not $\pi_{\mathcal{W}}(m)$. Consequently, $\overline{\mathcal{V}}$ does not separate $u$ from $p$ and since $\overline{\mathcal{V}}\in S(u,p)\operatorname{\triangle}S(u,p^{\prime})$, $\overline{\mathcal{V}}$ separates $u$ from $p^{\prime}$. It follows that at least half of the walls in $S(p,p^{\prime})$ lie in $S(u,p)$, and thus $d_{1}(u,p)\leq d_{1}(u,p^{\prime})=d_{1}(u,\mathcal{W})$, giving us the desired claim.

Now, if $\sigma(\mathcal{W}^{\prime})$ contained $p$, then by Lemma 4.8, we would have $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})<\pi/2$, a contradiction. Therefore, $\mathcal{W}^{\prime}$ separates $p$ from $u$, and so

$$d_{1}(u,\mathcal{W})=d_{1}(u,p)=d_{1}(v,p)+1=d_{1}(v,\mathcal{W})+1.$$

Case 2: $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})=\pi/2$. Similarly to the previous case, any wall in $S(p,p^{\prime})\setminus\{\mathcal{W}^{\prime}\}$ separating $u$ from $p$ has a reflection that separates $u$ from $p^{\prime}$. Therefore, $d_{1}(u,p)=d_{1}(u,p^{\prime})+1$ if $\mathcal{W}^{\prime}$ separates $u$ from $p$ and $d_{1}(u,p)=d_{1}(u,p^{\prime})-1$ if $\mathcal{W}^{\prime}$ separates $u$ from $p^{\prime}$. But then by minimality of $p^{\prime}$, we must have $d_{1}(u,p)=d_{1}(u,p^{\prime})+1=d_{1}(u,\mathcal{W})+1$. Therefore, $\mathcal{W}^{\prime}$ separates $u$ from $p^{\prime}$ and

$$d_{1}(u,\mathcal{W})=d_{1}(u,p^{\prime})=d_{1}(u,p)-1=d_{1}(v,p)\geq d_{1}(v,\mathcal{W}).$$

The other inequality follows from interchanging $u$ and $v$, so $d_{1}(u,\mathcal{W})=d_{1}(v,\mathcal{W})$.

Finally, the remaining case where $\angle_{X,\sigma}(\mathcal{W},\mathcal{W}^{\prime})<\pi/2$ follows from the first case by interchanging $u$ and $v$ as well. ∎

## 5 Bipodality and the Parallel Wall theorem

Let $X$ be a CAT(0) Coxeter cell complex, and let $\mathcal{W},\mathcal{W}^{\prime}$ be distinct walls in $X$ sharing a common adjacent vertex $v$. The intersection of the halfspaces of $\mathcal{W},\mathcal{W}^{\prime}$ containing $v$ is called a sector of $X$ bounded by $\mathcal{W}$ and $\mathcal{W}^{\prime}$. A sector is said to be sharp-angled if its bounding walls are not perpendicular to one another.

###### Definition 5.1.

Let $x\in X^{(0)}$ and let $\mathcal{W}$ and $\mathcal{W}^{\prime}$ be two intersecting walls. Consider ${V}$, the set of all walls containing the codim-2 wall $\mathcal{W}\cap\mathcal{W}^{\prime}$, and choose $\sigma(\mathcal{V})$ to be the halfspace of $\mathcal{V}$ containing $x$ for every $\mathcal{V}\in{V}$. Then

$$D_{x}(\mathcal{W},\mathcal{W}^{\prime})=\bigcap_{\mathcal{V}\in{V}}\sigma(\mathcal{V})$$

is a sector containing $x$, called the canonical sector for $\mathcal{W},\mathcal{W}^{\prime}$ containing $x$.

###### Remark 5.2.

Note that $\mathcal{W},\mathcal{W}^{\prime}$ contain $\mathcal{V}\cap\mathcal{V}^{\prime}$ for all $\mathcal{V},\mathcal{V}^{\prime}\in{V}$, and that the size of ${V}$ is bounded by the largest number of sides of a polygon in $\operatorname{Shapes}(X)$. As such, the number of walls that may pair to give the same canonical sector is bounded by a constant depending only on $\operatorname{Shapes}(X)$.

###### Definition 5.3 ([6]*Def 4.14).

Fix a basepoint $x$. A set of walls ${W}$ is said to be bipodal if it satisfies the following: if $\mathcal{W}$ and $\mathcal{W}^{\prime}$ bound a sector containing $x$, and $\mathcal{V}\neq\mathcal{W},\mathcal{W}^{\prime}$ is a wall containing $\mathcal{W}\cap\mathcal{W}^{\prime}$, then $\mathcal{V}\in{W}$ implies that $\mathcal{W},\mathcal{W}^{\prime}\in{W}$.

Recall that a wall is $x$-elementary if it is is not separated from $x$ by another wall of $X$. The definition for bipodality of a CAT(0) Coxeter cell complex $X$ given in the introduction is equivalent to requiring that the set $\mathcal{E}_{x}$ of $x$-elementary walls is bipodal for any basepoint $x\in X^{(0)}$. Note that bipodality does not hold for arbitrary CAT(0) Coxeter cell complexes (see Fig. 8). The following is a slightly stronger version of Theorem 1.1:

Figure 8: $\mathcal{V}$ is $x$-elementary, but $\mathcal{W}$ and $\mathcal{W}^{\prime}$ are not.

###### Theorem 5.4.

Let $X$ be a $\mathrm{CAT(0)}$ Coxeter cell complex satisfying the Bounded Pairwise Intersection Property. Then there is a bound $C$, depending only on $X$, such that for any $x\in X^{(0)}$ with $\mathcal{E}_{x}$ bipodal, the walls in $\mathcal{E}_{x}$ are at distance $\leq C$ from $x$.

###### Proof.

Let $x\in X^{(0)}$ be such that $\mathcal{E}_{x}$ is bipodal, and let $\mathcal{W}$ be a wall. Fix a point $p\in\mathcal{W}\cap X^{(1)}$ minimizing $d_{1}(x,\mathcal{W})$, and assume that each wall in $S(x,p)$ intersects $\mathcal{W}$. Then for each wall in $\mathcal{V}\in S(x,p)$, we may consider the canonical sector containing $x$ for the pair of walls $\mathcal{V}$ and $\mathcal{W}$. Since $\mathcal{V}$ is not perpendicular to $\mathcal{W}$ by Proposition 4.6, the sectors we obtain are sharp-angled, and their bounding walls are distinct from $\mathcal{W}$. By Remark 5.2, the number of distinct sectors obtained this way increases as the size of $S(x,p)$ increases. Enumerate these sectors as $D_{1},\dots,D_{r}$. Note that one of the walls bounding $D_{i}$, say $\mathcal{V}_{i}$, separates $x$ from $p$.

Let $N$ be the bound on the number of pairwise intersecting walls in $X$, and choose $C\geq 0$ so that $r>N$ whenever $\#S(x,p)>C$. Then there is a pair of disjoint walls $\mathcal{V}_{i}$ and $\mathcal{V}_{j}$ such that $\mathcal{V}_{i}$ separates $x$ from $\mathcal{V}_{j}$. But then $\mathcal{V}_{j}\notin\mathcal{E}_{x}$, and since $\mathcal{W}$ contains the intersection of the two walls bounding $D_{j}$, we obtain under the assumption of bipodality that $\mathcal{W}\notin\mathcal{E}_{x}$. We therefore conclude that $\mathcal{W}\notin\mathcal{E}_{x}$ for any wall $\mathcal{W}$ with $d_{1}(x,\mathcal{W})>C$. ∎
