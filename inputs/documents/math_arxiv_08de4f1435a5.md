---
url: https://arxiv.org/abs/2611.06406v1
published: 2026-11-04T12:06:55+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Alexandrov's theorem in the anti-Gaussian space: A Reilly-formula approach

We give an alternative proof of Alexandrov’s theorem about constant weighted mean curvature hypersurfaces in the anti-Gaussian space, due to the authors [3] and Johne-Silini [12] independently, via a Reilly-type formula approach. Moreover, we establish a sharp Heintze-Karcher-type inequality for hypersurfaces in manifolds with a generalized substatic condition, together with its rigidity in Euclidean space with density.

## 1. Introduction

Alexandrov’s soap bubble theorem asserts that every closed, connected, embedded hypersurface of constant mean curvature in Euclidean space is a round sphere [1]. Alexandrov’s original proof uses his moving plane method. An alternative proof, which is based on the Heintze–Karcher inequality and the Minkowski formula, was later given by Reilly [20] and Ros [21]. The Heintze–Karcher inequality has been first established by Heintze-Karcher using the normal exponential map [10], while Reilly’s integral formula provides another approach through a boundary value problem [20, 21].

Heintze–Karcher’s inequality and Alexandrov’s theorem has been studied in other space forms [16, 13]. Moreover, Alexandrov’s theorem for a class of substatic warped product manifolds has been proved by Brendle [6], via establishment of Heintze–Karcher’s inequality by means of the normal exponential map with respect to a conformal metric. We recall the concept of sub-staticity. A Riemannian triple $(M,\overline{g},V)$ is called sub-static if $V\in C^{\infty}(M)$ such that $V\geq 0$ in $M$ with $V=0$ only on $\partial M$, and

$$\overline{\Delta}V\overline{g}-\overline{\nabla}^{2}V+V\overline{\rm Ric}\geq 0.$$

Li-Xia [14] (see also Qiu-Xia [19]) has established a generalized Reilly-type formula which fits perfectly for substatic manifolds and used it to generalize Brendle’s Heintze-Karcher inequality to general substatic manifolds. Later, Borghini-Fogagnolo-Pinamonti [5] further proved the rigidity for such inequality.

Manifolds with density attracts many attention in recent decades. Let $(M^{m+1},\bar{g})$ be a Riemannian manifold endowed with a smooth weighted measure $d\mu_{\phi}=e^{-\phi}\,d\mu_{\bar{g}},$ where $\phi\in C^{\infty}(M)$ is called the potential function. If $\Omega\subset M$ is a domain with boundary $\Sigma=\partial\Omega$, its weighted volume and the weighted area of $\Sigma$ are defined, respectively, by

$$\operatorname{Vol}_{\phi}(\Omega)=\int_{\Omega}d\mu_{\phi},\qquad\operatorname{Area}_{\phi}(\Sigma)=\int_{\Sigma}d\sigma_{\phi}=\int_{\Sigma}e^{-\phi}\,d\sigma.$$

A particularly important model is Euclidean space equipped with a radial log-convex density. Manifolds with density and their associated isoperimetric problems have been extensively investigated; see, for example, [17, 22]. In particular, the Log-Convex Density Conjecture, commonly attributed to Brakke (see [22]), has been resolved in full by Chambers [7], which asserts that balls centered at the origin are the only isoperimetric regions in $\mathbb{R}^{m+1}$ with radial log-convex density.

The stationary hypersurfaces for the isoperimetric problems in such spaces are given by constant weighted mean curvature hypersufaces

$$H_{\phi}=H-\langle\overline{\nabla}\phi,\nu\rangle=\lambda,$$

where $H$ is the sum of the principal curvatures, $\nu$ is the outward unit normal, $\lambda\in\mathbb{R}$. In an important special case $\phi=-|x|^{2}/4$, the constant weighted mean curvature hypersufaces satisify

$$H_{\phi}=H+\frac{1}{2}\langle x,\nu\rangle=\lambda,$$

It is also called the $\lambda$-self-expander equation, compare to the $\lambda$-self-shrinkers as stationary hypersurfaces in the Gaussian space.

We [3] and Johne-Silini [12] have independently proved the following Alexandrov-type theorem for $\lambda$-self-expanders.

###### Theorem 1.1 (Bai-Xia [3], Johne-Silini [12]).

Every closed, connected, embedded $\lambda$-self-expander in $\mathbb{R}^{m+1}$ is a sphere centered at the origin.

There are non-compact and immersed non-spherical $\lambda$-self-expander, [2, 18], and also several rigidity results of $\lambda$-self-expanders, see for example [2, 4, 9, 15].

The proof of Theorem 1.1 is based on the following Minkowski formula for $\lambda$-self-expanders

$$\int_{\Sigma}\left(m+\frac{|x|^{2}}{2}\right)e^{|x|^{2}/4}\,d\sigma=H_{\phi}\int_{\Omega}\left(m+1+\frac{|x|^{2}}{2}\right)e^{|x|^{2}/4}\,dx,$$

and the following sharp Heintze-Karcher-type inequality.

###### Theorem 1.2 (Bai-Xia [3], Johne-Silini [12]).

Let $\Omega\subset\mathbb{R}^{m+1}$ be a bounded domain with boundary $\Sigma=\partial\Omega$. If $H+\langle x,\nu\rangle/2>0$ on $\Sigma$, then

$$\int_{\Sigma}\frac{m+|x|^{2}/2}{H+\langle x,\nu\rangle/2}e^{|x|^{2}/4}\,d\sigma\geq\int_{\Omega}\left(m+1+\frac{|x|^{2}}{2}\right)e^{|x|^{2}/4}\,dx.$$

Equality holds if and only if $\Omega$ is a ball centered at the origin.

The proof of Theorem 1.2 is based on an adaption of Brendle’s idea by using normal flow with respect to the conformal metric $(m+|x|^{2}/2)^{-2}\overline{g}$. We remark that the approach also works in a large class of warped product manifolds with radial density satisfying a $\phi$-substatic assumption, see the details in [3].

In this paper, inspired by Li-Xia’s work [14], we find a Reilly-formula-approach to Theorem 1.2, and more generally, to Heintze-Karcher-type inequality in $\phi$-substatic manifolds (without warped product structure for metric and radial structure for density). To state our result, we introduce some notations. Let $\overline{\Delta}_{\phi}=\overline{\Delta}-\langle\overline{\nabla}\phi,\overline{\nabla}\rangle$ be the Witten-Laplacian and $\overline{\operatorname{Ric}}_{\phi}=\overline{\operatorname{Ric}}+\overline{\nabla}^{2}\phi$ be the Bakry-Emery-Ricci curvature. Denote

$$\overline{\operatorname{Ric}}^{V}_{\phi}:=\frac{\overline{\Delta}_{\phi}V}{V}\overline{g}-\frac{\overline{\nabla}^{2}V}{V}+\overline{\operatorname{Ric}}_{\phi},$$

and we call it $\phi$-static-Ricci tensor. Our main result is the following.

###### Theorem 1.3.

Let $(M^{m+1},\overline{g},e^{-\phi}d\mu_{\overline{g}})$ be a Riemannian manifold with density, and $\Omega\subset M$ be a bounded domain with boundary $\Sigma=\partial\Omega$ such that $H_{\phi}>0$. Let $V\in C^{\infty}(\overline{\Omega})$ and $\mathcal{N}\in C^{\infty}(\overline{\Omega})$ be such that $V>0$, $\mathcal{N}\geq m+1$ and

$$(\mathcal{N}-(m+1))\overline{\operatorname{Ric}}^{V}_{\phi}\geq\overline{\nabla}\phi\otimes\overline{\nabla}\phi.$$

At points where $\mathcal{N}=m+1$, assume in addition that $\overline{\nabla}\phi=0$ and $\overline{\operatorname{Ric}}^{V}_{\phi}\geq 0$. Then it holds that

$$\int_{\Sigma}\frac{V}{H_{\phi}}\,d\sigma_{\phi}\geq\int_{\Omega}\frac{\mathcal{N}}{\mathcal{N}-1}V\,d\mu_{\phi}.$$

###### Remark 1.4.

When $\phi\equiv 0$, we can choose $\mathcal{N}\equiv m+1$ and Theorem 1.3 reduces to Li-Xia’s [14] Heintze-Karcher inequality for substatic manifolds. For general $\phi$ and a constant $\mathcal{N}>m+1$, Theorem 1.3 reduces to Huang-Ma-Zhu [11].

The proof of Theorem 1.3 uses Li-Xia’s Reilly-type formula [14], see also Huang-Ma-Zhu [11]. For simplicity, we state here a special case when $f|_{\Sigma}=0$.

###### Proposition 1.5 (Li-Xia [14], Huang-Ma-Zhu [11]).

Let $f\in C^{\infty}(\overline{\Omega})$ be such that $f|_{\Sigma}=0$. Then

$$\displaystyle\int_{\Sigma}VH_{\phi}f_{\nu}^{2}\,d\sigma_{\phi}={} \displaystyle\int_{\Omega}V\biggl[\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right)^{2}-\left|\overline{\nabla}^{2}f-\frac{f}{V}\overline{\nabla}^{2}V\right|^{2}\biggr]\,d\mu_{\phi}$$

$$\displaystyle-\int_{\Omega}V\overline{\operatorname{Ric}}^{V}_{\phi}\left(\overline{\nabla}f-\frac{f}{V}\overline{\nabla}V,\overline{\nabla}f-\frac{f}{V}\overline{\nabla}V\right)\,d\mu_{\phi}.$$

Next we consider the rigidity for the Heintze-Karcher inequality (1.6) in Theorem 1.3. For this purpose, we need a slightly stronger condition (1.9) than (1.5). For simplicity, we only consider the case $M=\mathbb{R}^{m+1}$ and choose

$$\mathcal{N}=m+1-\langle x,\overline{\nabla}\phi\rangle,\qquad V=\mathcal{N}-1=m-\langle x,\overline{\nabla}\phi\rangle.$$

To ensure $\mathcal{N}\geq m+1$, we assume $\langle x,\overline{\nabla}\phi\rangle\leq 0$.

###### Theorem 1.6.

Let $\Omega\subset\mathbb{R}^{m+1}$ be a bounded connected smooth domain with density $d\mu_{\phi}=e^{-\phi}dx$ and boundary $\Sigma=\partial\Omega$ such that $H_{\phi}>0$. Choose $\mathcal{N}$ and $V$ as in (1.8). Assume that $\langle x,\overline{\nabla}\phi\rangle\leq 0$, and

$$\overline{\operatorname{Ric}}^{V}_{\phi}\geq\frac{|\overline{\nabla}\phi|^{2}}{\mathcal{N}-(m+1)}\overline{g},$$

where the quotient on the right hand side admits a smooth, strictly positive extension to $\overline{\Omega}$. Then (1.6) holds. Moreover, equality in (1.6) holds if and only if $\Omega=B_{R}(0)$ for some $R>0$ and $\phi$ is a radial function about the origin.

###### Remark 1.7.

Suppose that $\phi=\phi(r)$, where $r=|x|$. Since

$$\frac{|\overline{\nabla}\phi|^{2}}{\mathcal{N}-(m+1)}=-\frac{\phi^{\prime}(r)}{r},$$

condition (1.9) reduces to

$$\overline{\Delta}_{\phi}V\,\overline{g}-\overline{\nabla}^{2}V+V\overline{\operatorname{Ric}}_{\phi}+V\frac{\phi^{\prime}(r)}{r}\overline{g}\geq 0.$$

This is precisely the weighted substatic condition used in [3] for the Euclidean case $\lambda(r)=r$. In this case, together with the smooth positive extension assumption, this condition is stronger than radial log-convexity on a ball centered at the origin(cf. [12, Appendix B]).

We return to the case of the anti-Gaussian space, that is, $\phi=-\frac{|x|^{2}}{4}$. Then

$$V=m+\frac{|x|^{2}}{2},\qquad\mathcal{N}=m+1+\frac{|x|^{2}}{2}$$

and

$$(\mathcal{N}-(m+1))\overline{\operatorname{Ric}}^{V}_{\phi}=\frac{|x|^{2}}{4}\overline{g}=|\overline{\nabla}\phi|^{2}\overline{g}\geq\overline{\nabla}\phi\otimes\overline{\nabla}\phi.$$

Moreover,

$$\overline{\operatorname{Ric}}^{V}_{\phi}=\frac{1}{2}\overline{g}=\frac{|\overline{\nabla}\phi|^{2}}{\mathcal{N}-(m+1)}\overline{g},$$

where the quotient extends smoothly to the origin.

Hence, Theorem 1.2 can be viewed as a special case of Theorem 1.3 and Theorem 1.6.

Finally, we mention a related work by de Lima [8], where an Alexandrov-type theorem in the Gaussian half-space $(\mathbb{R}^{m+1}_{+},e^{-\frac{|x|^{2}}{4}}dx)$ has been proved via Qiu-Xia’s Reilly-type formula [19] with $\infty$-Bakry-Emery-Ricci. Compare to de Lima [8], the Alexandrov-type theorem in the anti-Gaussian space proved here uses Li-Xia’s Reilly-type formula [14] with $\phi$-static-Ricci and a special function $\mathcal{N}$.

The rest of the paper is organized as follows. In Section 2 we give a proof of Proposition 1.5 for convenience of reader and then prove Theorem 1.3. In Section 3, we prove Theorem 1.6.

### Acknowledgments

Li–Xia’s Reilly formula used in this paper was obtained while CX was a postdoctoral fellow at McGill University under the mentorship of Professor Pengfei Guan. CX is deeply grateful to Professor Pengfei Guan for his continued support.

## 2. A weighted Reilly formula and a Heintze–Karcher inequality

Throughout this section we use the notation of the introduction. The unbarred operators $\nabla$, $\Delta$, and $\operatorname{div}$ act on $\Sigma$, and for ambient vector fields $X$ we write

$$\overline{\operatorname{div}}_{\phi}X=\overline{\operatorname{div}}X-\langle\overline{\nabla}\phi,X\rangle.$$

Our convention is $\mathrm{II}(X,Z)=\langle\overline{\nabla}_{X}\nu,Z\rangle$ for $X,Z\in T\Sigma$, with $H=\operatorname{tr}_{\Sigma}\mathrm{II}$.

Related Reilly-type integral formulas were established by Qiu–Xia [19] and Li–Xia [14], and extended to manifolds with density by Huang–Ma–Zhu [11]. For completeness, we give a brief proof of Proposition 1.5.

###### Proof of Proposition 1.5.

Set

$$Y=\overline{\nabla}f-\frac{f}{V}\overline{\nabla}V=V\overline{\nabla}\left(\frac{f}{V}\right).$$

Direct differentiation gives

$$\displaystyle\overline{\operatorname{div}}_{\phi}(VY) \displaystyle=V\overline{\Delta}_{\phi}f-f\overline{\Delta}_{\phi}V,$$

$$\displaystyle\overline{\nabla}_{X}Y \displaystyle=\overline{\nabla}_{X}\overline{\nabla}f-\frac{f}{V}\overline{\nabla}_{X}\overline{\nabla}V-\frac{\langle X,Y\rangle}{V}\overline{\nabla}V.$$

It follows that

$$\displaystyle\overline{\operatorname{div}}_{\phi}\bigl((V\overline{\Delta}_{\phi}f-f\overline{\Delta}_{\phi}V)Y\bigr)$$

$$\displaystyle={} \displaystyle V\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right)^{2}+V\left\langle\overline{\nabla}\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right),Y\right\rangle.$$

To calculate the second divergence, use the weighted Bochner commutation formula

$$\overline{\operatorname{div}}_{\phi}(\overline{\nabla}^{2}h)(Z)=\langle\overline{\nabla}\overline{\Delta}_{\phi}h,Z\rangle+\overline{\operatorname{Ric}}_{\phi}(\overline{\nabla}h,Z),$$

where the divergence of a Hessian is taken in its first index. Applied to $f$ and $V$, this formula and (2.1) give

$$\displaystyle\overline{\operatorname{div}}_{\phi}\bigl(V\overline{\nabla}_{Y}\overline{\nabla}f-f\overline{\nabla}_{Y}\overline{\nabla}V\bigr)$$

$$\displaystyle={} \displaystyle V\langle\overline{\nabla}\overline{\Delta}_{\phi}f,Y\rangle-f\langle\overline{\nabla}\overline{\Delta}_{\phi}V,Y\rangle+V\overline{\operatorname{Ric}}_{\phi}(Y,Y)$$

$$\displaystyle+V\left|\overline{\nabla}^{2}f-\frac{f}{V}\overline{\nabla}^{2}V\right|^{2}-\overline{\nabla}^{2}V(Y,Y).$$

Since

$$\displaystyle V\langle\overline{\nabla}\overline{\Delta}_{\phi}f,Y\rangle-f\langle\overline{\nabla}\overline{\Delta}_{\phi}V,Y\rangle$$

$$\displaystyle={} \displaystyle V\left\langle\overline{\nabla}\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right),Y\right\rangle+(\overline{\Delta}_{\phi}V)|Y|^{2},$$

the definition of $\overline{\operatorname{Ric}}_{\phi}^{V}$ reduces this to

$$\displaystyle\overline{\operatorname{div}}_{\phi}\bigl(V\overline{\nabla}_{Y}\overline{\nabla}f-f\overline{\nabla}_{Y}\overline{\nabla}V\bigr)$$

$$\displaystyle={} \displaystyle V\left\langle\overline{\nabla}\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right),Y\right\rangle+V\left|\overline{\nabla}^{2}f-\frac{f}{V}\overline{\nabla}^{2}V\right|^{2}+V\overline{\operatorname{Ric}}_{\phi}^{V}(Y,Y).$$

Subtracting (2.3) from (2.2) and integrating gives the interior expression in (1.7). Its boundary term is

$$\displaystyle\big\langle \displaystyle(V\overline{\Delta}_{\phi}f-f\overline{\Delta}_{\phi}V)Y-V\overline{\nabla}_{Y}\overline{\nabla}f+f\overline{\nabla}_{Y}\overline{\nabla}V,\nu\big\rangle.$$

Because $f=0$ on $\Sigma$, we have $Y=\overline{\nabla}f=f_{\nu}\nu$. For tangent vectors $X,Z\in T\Sigma$, differentiating $Z(f)=0$ gives

$$\overline{\nabla}^{2}f(X,Z)=-f_{\nu}\langle\nu,\overline{\nabla}_{X}Z\rangle=f_{\nu}\mathrm{II}(X,Z).$$

Taking the tangential trace, and using the definition of $\overline{\Delta}_{\phi}$, yields

$$\overline{\Delta}_{\phi}f-\overline{\nabla}^{2}f(\nu,\nu)=\bigl(H-\langle\overline{\nabla}\phi,\nu\rangle\bigr)f_{\nu}=H_{\phi}f_{\nu}.$$

Thus the boundary integrand is $VH_{\phi}f_{\nu}^{2}$, and the weighted divergence theorem proves (1.7). ∎

###### Proof of Theorem 1.3.

Let $f$ be the solution to the Dirichlet problem:

$$\begin{cases}\displaystyle\overline{\Delta}_{\phi}f-\frac{\overline{\Delta}_{\phi}V}{V}f=\frac{\mathcal{N}}{\mathcal{N}-1}&\text{in }\Omega,\\[3.0pt] f=0&\text{on }\Sigma.\end{cases}$$

Writing $f=Vu$, we have

$$\overline{\Delta}_{\phi}(Vu)-u\overline{\Delta}_{\phi}V=\frac{1}{V}\overline{\operatorname{div}}_{\phi}(V^{2}\overline{\nabla}u),$$

so the equation can be written in divergence form:

$$\overline{\operatorname{div}}_{\phi}(V^{2}\overline{\nabla}u)=\frac{\mathcal{N}}{\mathcal{N}-1}V,\qquad u|_{\Sigma}=0.$$

By the weighted divergence theorem, we have

$$\int_{\Sigma}Vf_{\nu}\,d\sigma_{\phi}=\int_{\Omega}\frac{\mathcal{N}}{\mathcal{N}-1}V\,d\mu_{\phi}.$$

The vector field from Proposition 1.5 is

$$Y=\overline{\nabla}f-\frac{f}{V}\overline{\nabla}V.$$

The trace estimate for the Hessian difference is

$$\left|\overline{\nabla}^{2}f-\frac{f}{V}\overline{\nabla}^{2}V\right|^{2}\geq\frac{1}{m+1}\left(\overline{\Delta}f-\frac{f}{V}\overline{\Delta}V\right)^{2}.$$

At points where $\mathcal{N}>m+1$, the second tensor inequality in (1.5) gives

$$\overline{\operatorname{Ric}}^{V}_{\phi}(Y,Y)\geq\frac{1}{\mathcal{N}-(m+1)}\langle\overline{\nabla}\phi,Y\rangle^{2}.$$

Combining the two estimates with the scalar Cauchy–Schwarz inequality yields

$$\displaystyle\left|\overline{\nabla}^{2}f-\frac{f}{V}\overline{\nabla}^{2}V\right|^{2}+\overline{\operatorname{Ric}}^{V}_{\phi}(Y,Y)$$

$$\displaystyle\geq \displaystyle\frac{1}{m+1}\left(\overline{\Delta}f-\frac{f}{V}\overline{\Delta}V\right)^{2}+\frac{1}{\mathcal{N}-(m+1)}\langle\overline{\nabla}\phi,Y\rangle^{2}$$

$$\displaystyle\geq \displaystyle\frac{1}{\mathcal{N}}\left(\overline{\Delta}f-\frac{f}{V}\overline{\Delta}V-\langle\overline{\nabla}\phi,Y\rangle\right)^{2}$$

$$\displaystyle= \displaystyle\frac{1}{\mathcal{N}}\left(\overline{\Delta}_{\phi}f-\frac{f}{V}\overline{\Delta}_{\phi}V\right)^{2}.$$

Since $\overline{\nabla}\phi=0$ and $\overline{\operatorname{Ric}}^{V}_{\phi}\geq 0$ at points where $\mathcal{N}=m+1$, we also have (2.6). Inserting the pointwise bound into the Reilly identity of Proposition 1.5, and using (2.4), yields

$$\displaystyle\int_{\Sigma}VH_{\phi}f_{\nu}^{2}\,d\sigma_{\phi} \displaystyle\leq\int_{\Omega}V\left(1-\frac{1}{\mathcal{N}}\right)\left(\overline{\Delta}_{\phi}f-\frac{\overline{\Delta}_{\phi}V}{V}f\right)^{2}d\mu_{\phi}$$

$$\displaystyle=\int_{\Omega}\frac{\mathcal{N}}{\mathcal{N}-1}V\,d\mu_{\phi}.$$

On $\Sigma$, (2.5) and Cauchy–Schwarz give

$$\displaystyle\left(\int_{\Omega}\frac{\mathcal{N}}{\mathcal{N}-1}V\,d\mu_{\phi}\right)^{2} \displaystyle=\left(\int_{\Sigma}Vf_{\nu}\,d\sigma_{\phi}\right)^{2}$$

$$\displaystyle\leq\left(\int_{\Sigma}\frac{V}{H_{\phi}}\,d\sigma_{\phi}\right)\left(\int_{\Sigma}VH_{\phi}f_{\nu}^{2}\,d\sigma_{\phi}\right).$$

Therefore, (2.7) and (2.8) yields (1.6). ∎

## 3. Rigidity for Heintze-Karcher inequality

###### Proof of Theorem 1.6.

Since $\mathcal{N}=V+1$, the curvature condition (1.9) and the smooth positive extension of $|\overline{\nabla}\phi|^{2}/(V-m)$ ensure that all the assumptions of Theorem 1.3 are satisfied, including at $V=m$. Thus (1.6) follows.

Suppose equality holds, and take the solution $f$ of (2.4). As before, write

$$u=\frac{f}{V},\qquad Y=\overline{\nabla}f-u\overline{\nabla}V=V\overline{\nabla}u.$$

Since $\mathcal{N}=V+1$, the Dirichlet equation gives

$$\overline{\Delta}_{\phi}f-u\overline{\Delta}_{\phi}V=\frac{V+1}{V}.$$

By the definition of the weighted Laplacian,

$$\overline{\Delta}f-u\overline{\Delta}V=\frac{V+1}{V}+\langle\overline{\nabla}\phi,Y\rangle.$$

At points where $V>m$, the trace inequality and (1.9) yield

$$\displaystyle\left|\overline{\nabla}^{2}f-u\overline{\nabla}^{2}V\right|^{2}+\overline{\operatorname{Ric}}_{\phi}^{V}(Y,Y)$$

$$\displaystyle\geq \displaystyle\frac{(\overline{\Delta}f-u\overline{\Delta}V)^{2}}{m+1}+\frac{|\overline{\nabla}\phi|^{2}}{V-m}|Y|^{2}$$

$$\displaystyle\geq \displaystyle\frac{(\overline{\Delta}f-u\overline{\Delta}V)^{2}}{m+1}+\frac{\langle\overline{\nabla}\phi,Y\rangle^{2}}{V-m}$$

$$\displaystyle\geq \displaystyle\frac{1}{V+1}\bigl(\overline{\Delta}f-u\overline{\Delta}V-\langle\overline{\nabla}\phi,Y\rangle\bigr)^{2}$$

$$\displaystyle= \displaystyle\frac{V+1}{V^{2}}.$$

The second and third inequalities follow from the vector and scalar Cauchy–Schwarz inequalities, respectively. As in the proof of Theorem 1.3, equality in (1.6) forces equality in these pointwise estimates and in the boundary Cauchy–Schwarz inequality.

Equality in the scalar Cauchy–Schwarz inequality gives

$$\frac{\overline{\Delta}f-u\overline{\Delta}V}{m+1}=-\frac{\langle\overline{\nabla}\phi,Y\rangle}{V-m}.$$

Together with (3.1), this yields

$$\displaystyle\frac{V+1}{V} \displaystyle=\overline{\Delta}f-u\overline{\Delta}V-\langle\overline{\nabla}\phi,Y\rangle$$

$$\displaystyle=\left(1+\frac{V-m}{m+1}\right)(\overline{\Delta}f-u\overline{\Delta}V)$$

$$\displaystyle=\frac{V+1}{m+1}(\overline{\Delta}f-u\overline{\Delta}V).$$

Consequently,

$$\overline{\Delta}f-u\overline{\Delta}V=\frac{m+1}{V},\qquad\langle\overline{\nabla}\phi,Y\rangle=-\frac{V-m}{V}.$$

Equality in the trace inequality and (3.2) give

$$\overline{\nabla}^{2}f-u\overline{\nabla}^{2}V=\frac{1}{V}\overline{g}.$$

Equality in the vector Cauchy–Schwarz inequality makes $\overline{\nabla}\phi$ and $Y$ linearly dependent. Using the second identity in (3.2), we obtain

$$\overline{\nabla}\phi=-\frac{|\overline{\nabla}\phi|^{2}}{V-m}\,VY.$$

At points where $V=m$, the smooth positive extension of the quotient gives $\overline{\nabla}\phi=0$, and (1.9) implies $\overline{\operatorname{Ric}}_{\phi}^{V}>0$. In this case (3.1) gives $\overline{\Delta}f-u\overline{\Delta}V=(m+1)/m$, so

$$\displaystyle\left|\overline{\nabla}^{2}f-u\overline{\nabla}^{2}V\right|^{2}+\overline{\operatorname{Ric}}_{\phi}^{V}(Y,Y)$$

$$\displaystyle\geq\frac{m+1}{m^{2}}+\overline{\operatorname{Ric}}_{\phi}^{V}(Y,Y)\geq\frac{m+1}{m^{2}}.$$

Equality forces $Y=0$ and equality in the trace inequality, hence the two interior identities remain valid at these points as well, with the quotient understood as its smooth extension.

Finally, equality in the boundary Cauchy–Schwarz inequality implies that $H_{\phi}f_{\nu}$ is constant on $\Sigma$. By (2.8) and equality in (1.6), this constant is $1$. We have therefore obtained

$$\begin{gathered}\overline{\nabla}^{2}f-u\overline{\nabla}^{2}V=\frac{1}{V}\overline{g},\\ \overline{\nabla}\phi=-\frac{|\overline{\nabla}\phi|^{2}}{V-m}\,VY\qquad\text{in }\Omega,\\ f_{\nu}=\frac{1}{H_{\phi}}\qquad\text{on }\Sigma.\end{gathered}$$

We now prove that $\Omega$ is a ball centered at the origin. Differentiating $Y=\overline{\nabla}f-u\overline{\nabla}V$ and using the first identity in (3.3), we get

$$\overline{\nabla}_{X}Y=\frac{1}{V}X-X(u)\overline{\nabla}V$$

for every vector field $X$. Since $Y=V\overline{\nabla}u$ and $\overline{\nabla}_{X}x=X$,

$$\displaystyle\overline{\nabla}_{X}(VY-x) \displaystyle=X(V)Y+V\overline{\nabla}_{X}Y-X$$

$$\displaystyle=\langle\overline{\nabla}V,X\rangle Y-\langle Y,X\rangle\overline{\nabla}V.$$

For any vector fields $X,Z$, the preceding identity gives

$$\langle\overline{\nabla}_{X}(VY-x),Z\rangle+\langle\overline{\nabla}_{Z}(VY-x),X\rangle=0.$$

Thus $VY-x$ is a Euclidean Killing vector field.

By (2.4) and $\mathcal{N}=V+1$,

$$\overline{\operatorname{div}}_{\phi}(V^{2}\overline{\nabla}u)=V+1>0,\qquad u|_{\Sigma}=0.$$

The maximum principle gives $u<0$ in $\Omega$. Thus $u$ attains an interior minimum at some $x_{0}\in\Omega$, where $Y(x_{0})=V\overline{\nabla}u(x_{0})=0$. The preceding formula then implies $\overline{\nabla}_{X}(VY-x)(x_{0})=0$ for every $X$. Every Euclidean Killing vector field has the form $Ax+b$, where $A$ is a constant skew-symmetric matrix and $b$ is a constant vector. Since its derivative vanishes at $x_{0}$, we have $A=0$. Evaluating at $x_{0}$, where $Y(x_{0})=0$, gives $b=-x_{0}$. Consequently,

$$VY=x-x_{0}\qquad\text{in }\Omega.$$

Substituting (3.4) into the second identity in (3.3), we find

$$\overline{\nabla}\phi=-\frac{|\overline{\nabla}\phi|^{2}}{V-m}(x-x_{0}).$$

In particular, $\overline{\nabla}\phi(x_{0})=0$, so (1.8) gives $V(x_{0})=m$. As $V\geq m$, the function $V$ attains its minimum at $x_{0}$ and hence $\overline{\nabla}V(x_{0})=0$. By (1.8),

$$V-m=\frac{|\overline{\nabla}\phi|^{2}}{V-m}\langle x,x-x_{0}\rangle.$$

Since $\overline{\nabla}\langle x,x-x_{0}\rangle=2x-x_{0}$, differentiating gives

$$\displaystyle\overline{\nabla}V={}\langle x,x-x_{0}\rangle\,\overline{\nabla}\left(\frac{|\overline{\nabla}\phi|^{2}}{V-m}\right)+\frac{|\overline{\nabla}\phi|^{2}}{V-m}(2x-x_{0}).$$

At $x=x_{0}$, the first term vanishes, so

$$0=\overline{\nabla}V(x_{0})=\left.\frac{|\overline{\nabla}\phi|^{2}}{V-m}\right|_{x_{0}}x_{0}.$$

The quotient has a strictly positive smooth extension, which forces $x_{0}=0$. Hence

$$VY=x\qquad\text{in }\Omega.$$

On $\Sigma$, we have $u=0$, and the third identity in (3.3) gives $Y=f_{\nu}\nu=\nu/H_{\phi}$. Hence (3.5) yields

$$x=\frac{V}{H_{\phi}}\nu\qquad\text{on }\Sigma.$$

For every tangent vector $X\in T\Sigma$,

$$X(|x|^{2})=2\langle x,X\rangle=2\frac{V}{H_{\phi}}\langle\nu,X\rangle=0.$$

Thus $|x|$ is constant on each connected boundary component, which is therefore a sphere centered at the origin. Since $V/H_{\phi}>0$, the outward normal is $\nu=x/|x|$, excluding inner boundary components. As $\Omega$ is bounded and connected, we conclude that $\Omega=B_{R}(0)$ for some $R>0$.

Furthermore, (3.5) and the second identity in (3.3) give

$$\overline{\nabla}\phi=-\frac{|\overline{\nabla}\phi|^{2}}{V-m}\,x.$$

Thus $\phi$ is constant on every sphere centered at the origin, and therefore radial throughout $\Omega$. By (1.8), $V$ is radial as well.

Conversely, suppose $\Omega=B_{R}(0)$. Since $x=R\nu$ on $\Sigma$, (1.8) gives $V=RH_{\phi}$ there. Moreover,

$$\overline{\operatorname{div}}_{\phi}x=m+1-\langle x,\overline{\nabla}\phi\rangle=V+1=\mathcal{N},\qquad\frac{\mathcal{N}}{\mathcal{N}-1}V=\mathcal{N}.$$

The weighted divergence theorem yields

$$\displaystyle\int_{\Sigma}\frac{V}{H_{\phi}}\,d\sigma_{\phi} \displaystyle=R\int_{\Sigma}d\sigma_{\phi}=\int_{\Sigma}\langle x,\nu\rangle\,d\sigma_{\phi}$$

$$\displaystyle=\int_{\Omega}\mathcal{N}\,d\mu_{\phi}=\int_{\Omega}\frac{\mathcal{N}}{\mathcal{N}-1}V\,d\mu_{\phi}.$$

Thus equality holds in (1.6). ∎
