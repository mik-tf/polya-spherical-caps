---
title: "The Sharp Pólya Radius for Geodesic Caps: Dirichlet and Neumann on the Two-Sphere, Dirichlet on the Three-Sphere"
description: "Pólya's inequality for spherical caps: Dirichlet and Neumann on S^2 hold exactly up to the hemisphere; Dirichlet on S^3 holds exactly up to an explicit radius near 83.19 degrees."
author: "Michaël Perreault"
date: "2026-12-23"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Pólya radius for spherical caps"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Let $B_R$ be the geodesic cap of radius $R\in(0,\pi)$ on a round unit sphere. On $S^2$ we prove that Pólya's inequality for the Dirichlet eigenvalues of $B_R$ holds if and only if $R\le\pi/2$, with the explicit improvement $N_D(\lambda)\le\tfrac{1-\cos R}{2}\lambda-\tfrac{\cos R}{8}$ whenever $N_D(\lambda)\ge1$. The proof uses no computation. We prove that Pólya's inequality for the Neumann eigenvalues on $S^2$ also holds if and only if $R\le\pi/2$; here a bounded range of energies is checked in interval arithmetic. On $S^3$ the Dirichlet inequality holds if and only if $R\le T^*$, where $T^*=1.4519803178\ldots$ (that is $83.19234415\ldots$ degrees) is the unique radius at which the first eigenvalue meets the Weyl bound; again a bounded range is checked in interval arithmetic. All three proofs combine sharp phase bounds for Ferrers functions with a count of shifted lattice points under a convex curve.

**Keywords.** Pólya's conjecture; spherical cap; Laplace-Beltrami operator; eigenvalue counting function; Ferrers functions; lattice points; interval arithmetic.

**MSC 2020.** 35P15, 35P20, 58J50, 33C45, 11P21.

*Version 1.0.1, 2026-12-23. DOI: [10.5281/zenodo.25571365](https://doi.org/10.5281/zenodo.25571365). CC BY 4.0; the accompanying code is MIT-licensed.*

# Introduction {#sec.intro}

For a bounded domain $\Omega$ in a Riemannian $n$-manifold let $N_D(\lambda)$ and $N_N(\lambda)$ be the numbers of Dirichlet and Neumann eigenvalues of $-\Delta$ that are at most $\lambda$, with multiplicity. Pólya's inequalities are
$$N_D(\lambda)\le W(\lambda)\le N_N(\lambda),\qquad W(\lambda)=\frac{\omega_n|\Omega|}{(2\pi)^n}\lambda^{n/2},\qquad \lambda\ge0,$$
where $\omega_n$ is the volume of the Euclidean unit ball. By right continuity of $N_N$, the second inequality for all $\lambda$ is the same as the usual form $W(\mu_k)\le k$ for $0=\mu_0<\mu_1\le\mu_2\le\dots$. Pólya conjectured both for Euclidean domains. On a sphere they cannot hold for every domain, so one asks for which domains they do.

We answer this for caps $B_R$, writing $c=\cos R$ and $s=\sin R$ throughout. For $S^2$, $W(\lambda)=\tfrac{1-c}{2}\lambda$. For $S^3$, $W(\lambda)=\tfrac{V(R)}{6\pi}\lambda^{3/2}$ with $V(T)=2T-\sin2T$.

```{=latex}
\begin{theorem}[Dirichlet, $S^2$]\label{thm:1}
```
Pólya's inequality $N_D\le W$ holds on $B_R\subset S^2$ if and only if $R\le\pi/2$. If $R\le\pi/2$ and $N_D(\lambda)\ge1$, then
$$N_D(\lambda)\le W(\lambda)-\frac{\cos R}{8},\qquad\text{equivalently}\qquad \lambda_k\ge\frac{2k+\frac14\cos R}{1-\cos R}\quad(k\ge1).$$

```{=latex}
\end{theorem}
```

<!-- statement
id: T1
label: PROVED
-->

```{=latex}
\begin{theorem}[Neumann, $S^2$]\label{thm:2}
```
Pólya's inequality $N_N\ge W$ holds on $B_R\subset S^2$ if and only if $R\le\pi/2$.

```{=latex}
\end{theorem}
```

<!-- statement
id: T2
label: PROVED
certificate: code/cert_s2_neumann.txt
-->

```{=latex}
\begin{theorem}[Dirichlet, $S^3$]\label{thm:3}
```
Let $T^*\in(0,\pi)$ be the unique root of $\big((\pi/T)^2-1\big)^{3/2}(2T-\sin 2T)=6\pi$. Pólya's inequality $N_D\le W$ holds on $B_T\subset S^3$ if and only if $T\le T^*$. Moreover $T^*=1.45198031787072860934\ldots$ radians, or $83.192344150056448\ldots$ degrees.

```{=latex}
\end{theorem}
```

<!-- statement
id: T3
label: PROVED
certificate: code/cert_s3_dirichlet.txt, code/cert_constants.txt
-->

On the hemisphere of $S^2$ the Dirichlet inequality is an equality at every eigenvalue: $\lambda=l(l+1)$ gives $N_D=l(l+1)/2=W$. So the term $\tfrac18\cos R$, which vanishes there, cannot be replaced by one that stays positive at $R=\pi/2$. For $S^3$ the obstruction is $\lambda_1$ alone.

**What was known.** The hemisphere cases are not new. For $S^2$ they go back to Bérard and Besson [BB], as [FMS] records. Freitas, Mao and Salavessa [FMS] treat hemispheres in all dimensions: Neumann holds in each, Dirichlet holds for $n=2$ and fails for $n>2$. For the whole sphere $S^n$ the analogous inequality fails in general, as Coleman [Col] shows. Buoso, Luzzini, Provenzano and Stubbe [BLPS] remark, just before their Theorem 3.2.4, that for a cap of radius $\pi/2+\varepsilon$ in $S^2$ the Dirichlet inequality already fails for $\lambda_1$. Filonov, Levitin, Polterovich and Sher [FLPS] proved the conjecture for Euclidean balls (Dirichlet) and the disk (Neumann), and Li [Li] treats the Neumann case for balls in every dimension; see also [GMWZ] for improved bounds. Dai and Zhao [DZ] prove a strict shifted Dirichlet inequality for hyperbolic balls in every dimension $d\ge2$. Our strategy, a phase bound followed by a lattice count, is the strategy of [FLPS] and [DZ]. Baginski [Bag1, Bag2] and Langford and Laugesen [LL] prove bounds and monotonicity for individual eigenvalues of caps, and first-eigenvalue cases of the statements above may follow from such work.

**What is new.** A search of arXiv, OpenAlex, Crossref and Zenodo (22 December 2026) found no earlier statement of the following: the Pólya inequalities for all eigenvalues of all caps with $R<\pi/2$ on $S^2$, the term $\tfrac18\cos R$, and the exact radius on $S^3$. On $S^3$ only the Dirichlet problem is considered; the Neumann case there is not treated.

# Failure beyond the critical radius {#sec.failure}

**Dirichlet, $S^2$, $c<0$.** The function $\cos r-c$ has Rayleigh quotient
$$\frac{\int_c^1(1-x^2)\,dx}{\int_c^1(x-c)^2\,dx}=\frac{2+c}{1-c}<\frac{2}{1-c},$$
so $W(\lambda_1)<1=N_D(\lambda_1)$ at least, and the inequality fails.

**Neumann, $S^2$, $-1<c<0$.** Let $Lw=w''+\cot r\,w'-w/\sin^2r$ be the radial operator for angular momentum 1. Then $L\sin r=-2\sin r$ and $L\tan\tfrac r2=0$. Put $a=-c(1+c)>0$ and $w=\sin r+a\tan\tfrac r2$. Then $w'(R)=c+\tfrac{a}{1+c}=0$ and
$$\frac{w}{\sin r}=1+\frac{a}{1+\cos r}\quad\text{increases on }(0,R]\text{ to }1-c.$$
Hence $-Lw=2\sin r\ge\tfrac{2}{1-c}w$, strictly for $r<R$. Integrating against the positive first Neumann eigenfunction for angular momentum 1, with weight $\sin r$, gives $\mu_{1,1}>\tfrac2{1-c}$ for its eigenvalue. The first nonzero radial Neumann eigenvalue is the first Dirichlet eigenvalue for angular momentum 1 (differentiate the eigenfunction), so it is larger than $\mu_{1,1}$. Angular momenta $m\ge2$ give larger values too. So for $\tfrac{2}{1-c}<\lambda<\mu_{1,1}$ we have $N_N(\lambda)=1<W(\lambda)$.

**Dirichlet, $S^3$.** The first eigenvalue of $B_T$ is $(\pi/T)^2-1$, with eigenfunction $\sin(\pi r/T)/\sin r$. Let $\omega(T)=\tfrac{1}{6\pi}\big((\pi/T)^2-1\big)^{3/2}V(T)=W(\lambda_1)$. Then
$$\frac{\omega'}{\omega}=\frac{4\sin^2T}{V}-\frac{3\pi^2}{T(\pi^2-T^2)}\le\frac{4\sin^2T}{V}-\frac3T=\frac{4T\sin^2T-3V}{TV}<0,$$
because $3V-4T\sin^2T$ vanishes at $0$ and has derivative $8\sin T(\sin T-T\cos T)>0$ on $(0,\pi)$. Since $V(T)=\tfrac43T^3+O(T^5)$, $\omega\to\tfrac{2\pi^2}9>1$ at $0$. Also $\omega\to0$ at $\pi$. So there is exactly one $T^*$ with $\omega(T^*)=1$, and for $T\in(T^*,\pi)$ the inequality fails at $\lambda_1$. An interval bisection gives the digits in Theorem 3.

```{=latex}
\floatplacement{figure}{H}
```

![The Weyl term $W(\lambda_1)$ at the first Dirichlet eigenvalue against the radius of the cap, on $S^2$ (solid) and $S^3$ (dashed). Pólya's inequality at $\lambda_1$ asks for $W(\lambda_1)\ge1$. Drawn in floating point; no proof uses it.](figures/fig1_first_eigenvalue.pdf){width=70%}

<!-- audio-description
Here in Figure {number} we see two decreasing curves of the Weyl term at the first Dirichlet eigenvalue plotted against the radius of the cap, a solid curve for the two-dimensional sphere and a dashed curve for the three-dimensional sphere. A horizontal level at one marks what Polya's inequality asks for: the inequality holds at the first eigenvalue while a curve stays on or above that level. The solid curve reaches the level at radius pi over two, and the dashed curve reaches it slightly earlier, near 83 degrees.
-->

The two curves meet the level one at the critical radii of Theorems 1 and 3. The figure shows the first eigenvalue only; the theorems concern the whole spectrum, and Sections 3 to 7 give the inequalities below that radius. From now on $R\le\pi/2$, so $0\le c<1$.

# Notation {#sec.notation}

Put $\lambda=q^2-\tfrac14$ with $q\ge\tfrac12$ on $S^2$, and $\lambda=q^2-1$ on $S^3$. For $0\le z<q$ let
$$P_z(r)=q^2-\frac{z^2}{\sin^2r},\qquad \Theta_z(r)=\int_{r_z}^r\sqrt{P_z},\quad \sin r_z=\frac zq,$$
with $\Theta_z(r)=0$ for $r\le r_z$. Let $b=qs$ and $g(z)=\tfrac1\pi\Theta_z(R)$ for $0\le z\le b$, $g=0$ for $z\ge b$. Integrating in polar form,
$$\int_0^b g\,dz=\frac{q^2(1-c)}{4},\qquad \int_0^b2z\,g\,dz=\frac{q^3V(R)}{6\pi}.\tag{3.1}$$
With $\rho=\sqrt{b^2-z^2}$ one has the closed form, for $c<1$,
$$\pi g(z)=\frac bs\mathrm{atan2}(s\rho,bc)-z\mathrm{atan2}(\rho,zc).\tag{3.2}$$
Also
$$-g'(z)=\gamma(z)=\frac{\pi-2v}{2\pi},\qquad \tan v=\frac{zc}{\rho},\qquad \sin v=\frac{zc}{\sqrt{b^2-z^2s^2}},\qquad v\in[0,\tfrac\pi2).\tag{3.3}$$
Here $v$ increases with $z$, so $g$ is decreasing and convex. Let $Y=g(0)=qR/\pi$ and let $G:[0,Y]\to[0,b]$ be the inverse of $g$. Then $G$ is convex, $G(Y)=0$, and
$$-G'(y)=2+\eta(y),\qquad \eta=\frac{4v}{\pi-2v}\ge0\ \text{ at } z=G(y).$$
So $\eta$ is decreasing in $y$. Put $E(y)=\int_y^Y\eta$; then $G(y)=2(Y-y)+E(y)$. From (3.1), on $S^2$,
$$2\int_0^bg=2\int_0^YG=2Y^2+2\int_0^Yy\,\eta\,dy=W+\frac{1-c}{8}.\tag{3.4}$$
At fixed $b$, $g(z)$ is nonincreasing in $c$ (by (3.3), since $g(z)=\int_z^b\gamma$). It increases with $b$ at fixed $c$. The limit $c\to1$ at fixed $b$ is the disk profile $\pi g=\rho-z\arccos(z/b)$.

# Phase bounds {#sec.phase}

Separate variables. For angular order $m$ let $N_m$ be the number of radial eigenvalues at most $\lambda$. On $S^2$, $m\in\mathbb Z$ and only $|m|$ matters. On $S^3$ put $m=l+\tfrac12$, $l\ge0$, with multiplicity $2l+1$. Let $u$ be the radial factor on $S^2$, and $\sqrt{\sin r}$ times the radial factor on $S^3$. In both cases $f=\sqrt{\sin r}\,u$ satisfies
$$f''+\Big[P_m+\frac1{4\sin^2r}\Big]f=0.\tag{4.1}$$
The regular solution is $u=P^{-m}_\nu(\cos r)$ with $\nu=q-\tfrac12$. Here $P$ and $Q$ are the Ferrers functions of [DLMF, Chapter 14].

**Proposition 4.1 (Dirichlet).** *For $R\le\pi/2$ and $m\in\tfrac12\mathbb Z_{\ge0}$, $N_m\le\lfloor g(m)+\tfrac14\rfloor$, with equality at $R=\pi/2$.*

*Proof.* If $q\le m$ then $u$ has no zero on $(0,\pi/2]$, because $\sin r\,(\sin r\,u')'=(m^2-\lambda\sin^2 r)u$ with $\lambda<m^2$ and $u$ starts positive and increasing. So let $q>m$.

*Step 1: phase.* Take the Ferrers pair $A=P^{-m}_\nu(\cos r)$, $B=\tfrac2\pi Q^{-m}_\nu(\cos r)$ and write $A=M\cos\varphi$, $B=-M\sin\varphi$. As $r\to0$, $B/|A|\to+\infty$ [DLMF, 14.8.1, 14.8.3, 14.8.6], so we may fix $\varphi(0+)=-\tfrac\pi2$; the Wronskian [DLMF, 14.2.4, 14.2.6] shows that $\varphi$ is increasing. The reflection formulas for $x\mapsto-x$ [DLMF, 14.9.8, 14.9.10] say that $(A,B)(\pi-r)$ is obtained from $(A,B)(r)$ by the orthogonal reflection
$$\begin{pmatrix}\cos\alpha&-\sin\alpha\\-\sin\alpha&-\cos\alpha\end{pmatrix},\qquad\alpha=\pi(\nu-m).$$
So $M$ is even about $\pi/2$, and $(A,B)(\pi/2)$ is a fixed vector, which gives $\varphi(\pi/2)\equiv\alpha/2$ mod $\pi$. The multiple of $\pi$ does not depend on $\nu>m-\tfrac12$ by continuity, and at $\nu=m$, where $A$ is a positive multiple of $\sin^mr$, it is $0$. Since $\Theta_m(\pi/2)=\tfrac\pi2(q-m)$,
$$\varphi(\tfrac\pi2)=\tfrac\pi2(\nu-m)=\Theta_m(\tfrac\pi2)-\tfrac\pi4.\tag{4.2}$$
By Sturm's theorem $N_m$ is the number of zeros of $A$ in $(0,R]$, that is $\lfloor\varphi(R)/\pi+\tfrac12\rfloor$. It remains to show
$$\varphi(r)\le\Theta_m(r)-\tfrac\pi4\quad\text{on }(r_m,\tfrac\pi2].\tag{4.3}$$
Then $\varphi\le-\tfrac\pi4$ at and before $r_m$, so there is no zero there, and the count follows. By (4.2), (4.3) follows from $\varphi'\ge\Theta_m'$ on $(r_m,\pi/2)$.

*Step 2: amplitude equation.* Let $\rho=(\sqrt{P_m}/\varphi')^{1/2}$. We need $\rho\le1$. Use $\tau=\Theta_m(\pi/2)-\Theta_m(r)$ as variable. The Liouville transformation of (4.1) gives
$$\ddot\rho+(1+\varepsilon)\rho=\rho^{-3},\qquad \varepsilon=\frac{(1+y)(Q^2+4Qky+2Qk+3k^2y)}{4(Q-ky)^3},\tag{4.4}$$
where $y=\cot^2r$, $k=m^2$, $Q=q^2-m^2$. Here $Q-ky=P_m>0$, so $\varepsilon$ is positive and increasing in $y$, that is, in $\tau$. Since $M$ is even, $\dot\rho(0)=0$.

*Step 3: barrier.* Let $\rho_0=\rho(0)$ and $\varepsilon_0=\varepsilon|_{y=0}$. Suppose
$$\frac1{1+\varepsilon_0}<\rho_0^2<1.\tag{4.5}$$
Let $F=\dot\rho^2+(1+\varepsilon)\rho^2+\rho^{-2}$, so $\dot F=\dot\varepsilon\rho^2$. If $\rho$ first returned to $1$ at $\tau_1$, then $F(\tau_1)-F(0)\le\varepsilon(\tau_1)-\varepsilon_0$, which rearranges to
$$\dot\rho(\tau_1)^2\le(1-\rho_0^2)\Big(\frac1{\rho_0^2}-1-\varepsilon_0\Big)<0,$$
a contradiction. So $\rho<1$ throughout.

*Step 4: (4.5).* From the values of Ferrers functions and their derivatives at $0$ [DLMF, 14.5.1 to 14.5.4],
$$\varphi'(\tfrac\pi2)=2\prod_{\pm}\frac{\Gamma(x_\pm+\frac34)}{\Gamma(x_\pm+\frac14)},\quad x_\pm=\frac{q\pm m}2,\qquad\text{so}\quad \rho_0^2=\Phi(x_+)\Phi(x_-),\quad\Phi(x)=\frac{\sqrt x\,\Gamma(x+\frac14)}{\Gamma(x+\frac34)}.$$
We have $\Phi(x)\to1$ as $x\to\infty$, and
$$\frac{\Phi(x+1)^2}{\Phi(x)^2}=\frac{(x+1)(x+\frac14)^2}{x(x+\frac34)^2}>1,$$
since numerator minus denominator is $\tfrac1{16}$. So $\Phi<1$. Let $H(x)=\Phi(x)^2\big(1+\tfrac1{16x^2}\big)$, which also tends to $1$. Here
$$\frac{H(x+1)}{H(x)}=\frac{x(4x+1)^2(16(x+1)^2+1)}{(x+1)(4x+3)^2(16x^2+1)}<1,$$
since denominator minus numerator is $16x^2+16x+9$. So $H>1$. Finally $\varepsilon_0=\tfrac{Q+2k}{4Q^2}=\tfrac1{32}(x_+^{-2}+x_-^{-2})$, and the arithmetic-geometric mean inequality gives
$$(1+\varepsilon_0)^2\rho_0^4\ge\Big(1+\frac1{16x_+^2}\Big)\Big(1+\frac1{16x_-^2}\Big)\Phi(x_+)^2\Phi(x_-)^2=H(x_+)H(x_-)>1.$$
This is (4.5). Equality at $R=\pi/2$ is (4.2). $\square$

**Proposition 4.2 (Neumann, $S^2$).** *For $R\le\pi/2$, $\lambda\ge0$ and integers $m\ge0$, the number of radial Neumann eigenvalues at most $\lambda$ for angular order $m$ is at least $\lfloor g(m)+\tfrac34\rfloor$.*

*Proof.* Let $v=\sin r\,u'$ and $p=\sin r\,(\lambda-m^2/\sin^2r)$. Then $v'=-pu$. Let $L=\lambda-m^2=Q-\tfrac14$.

*Case $\lambda\le m^2$.* Then $q-m\le\tfrac12$, so $\Theta_m(R)\le\tfrac\pi2(q-m)\le\tfrac\pi4$, strictly if $m\ge1$, and the claimed bound is $0$. If $m=0$ then $\lambda=0$, $g(0)=\tfrac{R}{2\pi}\le\tfrac14$, and the bound is at most $1$, which the zero eigenvalue supplies.

*Case $\lambda>m^2$.* Let $r_m'$ satisfy $\sin r_m'=m/\sqrt\lambda$; then $p>0$ on $(r_m',\pi/2]$ and $r_m'\ge r_m$. Define the phase $\psi$ of $v$ from the pair $(\sin r\,A',\sin r\,B')$ as $\varphi$ was defined from $(A,B)$, with $0<\psi-\varphi<\pi$. The Wronskian gives $\psi'>0$ where $p>0$. Since $M'(\pi/2)=0$, $\psi(\tfrac\pi2)=\varphi(\tfrac\pi2)+\tfrac\pi2=\Theta_m(\tfrac\pi2)+\tfrac\pi4$. We claim
$$\psi(r)\ge\Theta_m(r)+\tfrac\pi4\quad\text{on }(r_m',\tfrac\pi2].\tag{4.6}$$
Let $\rho=(\sqrt{P_m}/\psi')^{1/2}$; we need $\rho\ge1$. The function $h=v/\sqrt p$ satisfies $h''+\big[\tfrac{p}{\sin r}+\tfrac{p''}{2p}-\tfrac34\tfrac{p'^2}{p^2}\big]h=0$, so $\rho$ satisfies (4.4) with $\varepsilon$ replaced by $\varepsilon_N$. With $t=L-ky>0$ a direct computation gives
$$\varepsilon_N=-\frac{(1+y)\,a(t,k,y)}{t^2(4t+1)^3},$$
$$\begin{aligned}a={}&3t^2(4t+1)^2+4kt(2t+1)(4t+1)\\&+y\big[8kt(4t+1)(5t+2)+4k^2(28t^2+24t+3)\big]+4k^2y^2(28t^2+24t+3).\end{aligned}$$
So $\varepsilon_N<0$. Differentiating at fixed $L,k$, $-\partial_y\varepsilon_N=\tfrac{\beta(t,k,y)}{t^3(4t+1)^4}$ where $\beta$ is a polynomial with positive coefficients only, so $\varepsilon_N$ is decreasing in $\tau$. If $\rho_0^2>1$ and $(1+\varepsilon_{N,0})\rho_0^2<1$, the argument of Step 3 applies with the inequalities reversed: at a first return to $1$ from above, $\dot F=\dot\varepsilon_N\rho^2\le\dot\varepsilon_N$ and again $\dot\rho^2\le(1-\rho_0^2)(\rho_0^{-2}-1-\varepsilon_{N,0})<0$.

*Initial conditions.* At $\pi/2$ the Wronskians give $\psi'=L/\varphi'$, so $\rho_0^2=\tfrac{Q}{L\,\rho_{D,0}^2}$, where $\rho_{D,0}$ is the Dirichlet value. By (4.5), $1<\tfrac QL<\rho_0^2<\tfrac QL(1+\varepsilon_{D,0})$. If $1+\varepsilon_{N,0}\le0$ we are done. Otherwise it suffices that $(1+\varepsilon_{N,0})\tfrac QL(1+\varepsilon_{D,0})<1$, and indeed
$$1-(1+\varepsilon_{N,0})\frac QL(1+\varepsilon_{D,0})=\frac{16L^4+24L^3+48kL^2+9L^2+16k^2L+20kL+L+8k^2+2k}{L^2(4L+1)^3}>0.$$
This proves (4.6).

*Counting.* Let $m\ge1$. Then $u$ is positive and increasing up to $r_m'$, so $v>0$ there and $\psi(r_m')\in(-\tfrac\pi2,\tfrac\pi2)$. After that $\psi$ increases, so the number of zeros of $v$ in $(0,R]$ is $\lfloor\psi(R)/\pi+\tfrac12\rfloor$ if $R>r_m'$; by (4.6) this is at least $\lfloor g(m)+\tfrac34\rfloor$. If $R\le r_m'$, letting $r\downarrow r_m'$ in (4.6) gives $\Theta_m(r_m')\le\psi(r_m')-\tfrac\pi4<\tfrac\pi4$, so $g(m)<\tfrac14$ and the bound is $0$. Let $m=0$. Then $\psi(0+)=\tfrac\pi2$, and $v$ has $\lfloor\psi(R)/\pi-\tfrac12\rfloor$ zeros in $(0,R]$; adding the zero eigenvalue gives $\lfloor\psi(R)/\pi+\tfrac12\rfloor\ge\lfloor g(0)+\tfrac34\rfloor$. By Sturm's theorem these zeros count eigenvalues. $\square$

# Proof of Theorem 1 {#sec.proof-one}

By Proposition 4.1, counting pairs $(m,n)$ with $n\ge1$ and $g(|m|)\ge n-\tfrac14$,
$$N_D(\lambda)\le N:=\sum_{n=1}^K\big(2\lfloor x_n\rfloor+1\big),\qquad x_n=G(n-\tfrac14),\quad K=\lfloor Y+\tfrac14\rfloor.$$

**Proposition 5.1.** *If $K\ge1$ then $N\le2\int_0^bg-\tfrac18$.*

*Proof.* Only the following properties of $G$ are used: $-G'=2+\eta$ with $\eta\ge0$ decreasing, and $G(Y)=0$. Let $e=Y-K\in[-\tfrac14,\tfrac34)$. Since $\sum_{n\le K}E(n-\tfrac14)=\int_0^Y\eta\,\lfloor y+\tfrac14\rfloor dy$,
$$2\int_0^bg-\sum_{n=1}^K(2x_n+1)=2e^2+2I,\qquad I=\int_0^Y\eta\,\chi\,dy,\quad\chi(y)=y-\lfloor y+\tfrac14\rfloor.\tag{5.1}$$
The integrals $\int_0^t\chi$ are nonnegative: they reach $\tfrac9{32}$ at $t=\tfrac34$, and afterwards $\int_{3/4}^t\chi\ge-\tfrac1{32}$. As $\eta$ is decreasing, $I\ge0$, and if $Y\ge\tfrac34$,
$$I\ge\eta(\tfrac34)\big(\tfrac9{32}-\tfrac1{32}\big)=\tfrac14\eta(\tfrac34).\tag{5.2}$$

(i) If $|e|\ge\tfrac14$, then $2e^2\ge\tfrac18$ and (5.1) suffices.

(ii) If $|e|<\tfrac14$ and $x_K<1$, the last term of $N$ is $1$, not $2x_K+1$. This saves $2x_K\ge4(e+\tfrac14)$, and $2e^2+4e+1\ge\tfrac18$ on $[-\tfrac14,\tfrac14]$.

(iii) If $|e|<\tfrac14$ and $x_K\ge1$, then $x_K=2(e+\tfrac14)+E(K-\tfrac14)$ gives $E(K-\tfrac14)\ge2(\tfrac14-e)$. This is an integral of $\eta$ over an interval of length $e+\tfrac14$, so
$$\eta(\tfrac34)\ge\eta(K-\tfrac14)\ge\frac{2(\frac14-e)}{\frac14+e}.$$
By (5.2), $2I\ge\tfrac{1/4-e}{1/4+e}\ge2(\tfrac14-e)(\tfrac14+e)=\tfrac18-2e^2$, where we used $2(\tfrac14+e)^2\le\tfrac12$. $\square$

With (3.4), $N_D\le W+\tfrac{1-c}8-\tfrac18=W-\tfrac c8$ when $K\ge1$. If $K=0$ then $N_D=0$. Together with Section 2 this proves Theorem 1. $\square$

The only input on energies is analytic; no finite list of eigenvalues is checked.

# Proof of Theorem 2 {#sec.proof-two}

By Proposition 4.2, $N_N(\lambda)\ge N_{\rm lat}:=\sum_{|m|\le b}\lfloor g(|m|)+\tfrac34\rfloor$. We show $N_N\ge W$ in three ranges.

**6.1. $W\le3$.** If $W\le1$, the zero eigenvalue suffices. The two functions $\sin r\cos\theta$, $\sin r\sin\theta$ are orthogonal to constants and to each other, and so are their gradients. Each has Rayleigh quotient
$$\frac{4+c+c^2}{(1-c)(2+c)}\le\frac{2}{1-c},$$
because $c^2\le c$. So $\mu_2\le\tfrac2{1-c}$, and $N_N\ge3$ as soon as $W\ge1$.

**6.2. $b\ge20$.** Let $x_n=G(n+\tfrac14)$ and $\bar N=\lfloor Y+\tfrac34\rfloor$. Then $N_{\rm lat}=\sum_{n=0}^{\bar N-1}(2\lfloor x_n\rfloor+1)$ and each term exceeds $2x_n-1$. Let $t=2Y-\tfrac12-2\bar N\in[-2,0)$. As in (5.1),
$$\sum_{n<\bar N}(2x_n-1)-W=-\frac{t(t+1)}2+2S-\frac c8,\qquad S=\int_0^Y\eta\,\omega\,dy,\quad\omega(y)=\lfloor y+\tfrac34\rfloor-y.\tag{6.1}$$
If $t\ge-1$ the first term is nonnegative. If $t<-1$ let $a=-1-t\in(0,1]$. The last point is $x_{\bar N-1}=1-a+E_1$ with $E_1=E(\bar N-\tfrac34)\le E^*:=E(Y-\tfrac12)$. Its term is at least $1$, so we gain $2(a-E_1)_+$ over $2x-1$. For $0<a\le1$, $-\tfrac{a(1+a)}2+2(a-E_1)_+\ge-\tfrac12E_1(1+E_1)$, with the minimum at $a=E_1$. In all cases
$$N_{\rm lat}-W\ge2S-\frac c8-\frac12E^*(1+E^*).\tag{6.2}$$

*Monotonicity of $y\eta(y)$.* We show that $y\eta(y)$ is nondecreasing for $y\le\tfrac34$. With $z=G(y)$, $\zeta=z/b$, this is $\tfrac{\pi v'(z)}{v(\pi-2v)}\le\tfrac{\gamma}{g}$. As $\gamma$ is decreasing, $g\le(b-z)\gamma$. As $v'=\sin v\cos v\tfrac{b^2}{z(b^2-z^2)}$, it suffices that
$$\frac1{\zeta(1+\zeta)}\le\frac{v(\pi-2v)}{\pi\sin v\cos v}.$$
The right side is at least $\tfrac\pi4$, by $\sin x\le\tfrac{4x(\pi-x)}{\pi^2}$ at $x=2v$. So $\zeta^2+\zeta\ge\tfrac4\pi$ is enough, and $\zeta\ge0.7342$ ensures it. Since $g$ is smallest for $c=1$ and $b=20$, and there $g(0.7342\,b)\ge0.8339>\tfrac34$, every $y\le\tfrac34$ has $\zeta\ge0.7342$.

*Lower bound for $S$.* Let $\eta_1=\eta(\tfrac14)$. On $[0,\tfrac14]$, $\omega=-y$ and $y\eta\le\tfrac14\eta_1$, so the loss is at most $\tfrac1{16}\eta_1$. On $[\tfrac14,\tfrac34]$, $\omega=1-y$ and $\eta\ge\tfrac{\eta_1}{4y}$, so the gain is at least $\tfrac14(\ln3-\tfrac12)\eta_1$. Beyond $\tfrac34$ the integrals $\int_{3/4}^t\omega$ are nonnegative and $\eta$ decreases, so the contribution is nonnegative. Thus $S\ge\big(\tfrac{\ln3}4-\tfrac3{16}\big)\eta_1\ge0.08715\,\eta_1$. Next, $\eta\ge\tfrac4\pi v$, and $v=\arctan\big(c\tfrac{z}{\rho}\big)\ge c\arcsin\tfrac zb$ by concavity. For $z=G(\tfrac14)$, $\tfrac zb\ge0.8783$, again from the disk profile at $b=20$. So $\eta_1\ge1.36528\,c$.

*Upper bound for $E^*$.* Let $z^*=G(Y-\tfrac12)$. Since $\int_0^{1.1}\gamma\,dz\ge\tfrac12$ in the worst case $c=1$, $b=20$, we have $z^*\le1.1$. Changing variables, $E^*=\int_0^{z^*}\tfrac{2v}\pi dz\le\tfrac{c\,z^{*2}}{\pi\sqrt{400-z^{*2}}}\le0.01929\,c$.

Inserting these in (6.2) gives $N_{\rm lat}-W\ge0.1031\,c\ge0$.

**6.3. $b\le20$, $W\ge3$.** Then $W\le200$. Let $b=B_K(c)$ be the value at which $W=K$, that is $B_K(c)^2=2(1+c)\big(K+\tfrac{1-c}8\big)$. $N_{\rm lat}$ is nondecreasing in $b$, so it suffices that
$$N_{\rm lat}(B_K(c),c)\ge K+1\qquad\text{for all }c\in[0,1]\text{ and integers }3\le K\le200,\tag{6.3}$$
because then $N_{\rm lat}\ge K+1\ge W$ while $K\le W\le K+1$. We verified (6.3) for $3\le K\le240$ in interval arithmetic. On a box $[c_1,c_2]$ the value $g(z;B_K(c),c)$ is at least $g(z;B_K(c_1),c_2)$, by the monotonicity in Section 3.

*The degenerate corner.* When $K=\tfrac{l(l+1)}2$ and $c=0$, the pair $m=\pm l$ sits exactly at the threshold $g=\tfrac14$, so no box containing $c=0$ can be settled by enclosure. (The pairs $m=\pm(l-2),\pm(l-4),\dots$ sit exactly at thresholds too. Counting all of them at the lower value still leaves $K$, and the pair $m=\pm l$ adds $2$, so only that pair needs an argument.) On $0\le c\le2^{-9}$ we use $h(c)=g(l;B_K(c),c)-\tfrac14$ instead. Here $h(0)=0$ and, with $q^2=\tfrac14+\tfrac{2K}{1-c}$, $q'=\tfrac{K}{q(1-c)^2}$,
$$\pi h'(c)=q'\arccos\frac{qc}{\sqrt{q^2-l^2}}-\frac1s\sqrt{q^2-\frac{l^2}{s^2}},\tag{6.4}$$
and the certificate verifies $h'>0$ on the whole interval.

Sections 2 and 6.1 to 6.3 prove Theorem 2. $\square$

# Proof of Theorem 3 {#sec.proof-three}

Write $\kappa=q=\sqrt{\lambda+1}$ and $T=R\le T^*<\tfrac\pi2$. By Proposition 4.1 with $m=l+\tfrac12$ and $\sum_{l<j}(2l+1)=j^2$,
$$N_D\le\sum_{k=1}^K\big\lfloor x_k+\tfrac12\big\rfloor^2,\qquad x_k=G(k-\tfrac14),\quad K=\lfloor Y+\tfrac14\rfloor,\quad Y=\frac{\kappa T}\pi.$$
By (3.1), $\int_0^YG^2dy=\tfrac{\kappa^3V}{6\pi}$.

**Lemma 7.1.** *With $d_k=\int_{k-1/2}^{k-1/4}\eta\,dy$ (and $\eta$ evaluated as in Section 3),*
$$N_D\le\frac{\kappa^3V}{6\pi}-\frac Y3+\frac1{9\sqrt3}-2\sum_{k=1}^Kd_kx_k.$$

*Proof.* Let $a_k=G(k-\tfrac12)$. Then $x_k+\tfrac12=a_k-d_k$ and $(a_k-d_k)^2=a_k^2-d_k(2a_k-d_k)\le a_k^2-2d_kx_k$, since $2a_k-d_k=2x_k+1+d_k$.

*Full blocks $[k-1,k]$, $k\le Y$.* Put $p=G(k-\tfrac12-u)$ and $p_1=G(k-\tfrac12+u)$. Convexity and $-G'\ge2$ give $p+p_1\ge2a_k$ and $p-p_1\ge4u$, so $p^2+p_1^2\ge2a_k^2+8u^2$, and $\int_{k-1}^kG^2\ge a_k^2+\tfrac13$.

*If $K>Y$*, the last block $[K-1,Y]$ has length $w\in[\tfrac34,1)$. Let $\delta=w-\tfrac12$ and $a=a_K\ge2\delta$. For $0\le u\le\delta$ the chord gives $p_1\le a(1-\tfrac u\delta)$ and convexity gives $p\ge2a-p_1$; $(2a-p_1)^2+p_1^2$ decreases in $p_1\le a$. For $u>\delta$ the extended chord gives $p\ge a(1+\tfrac u\delta)$. So
$$\int_{K-1}^YG^2\ge a^2\int_{-1/2}^\delta\Big(1-\frac u\delta\Big)^2du=\frac{a^2w^3}{3\delta^2}=\sigma^2\cdot\frac43w^3,\qquad\sigma=\frac a{2\delta}\ge1.$$
Since $\tfrac43w^3-4\delta^2-\tfrac w3=\tfrac43(w-\tfrac12)(w-1)(w-\tfrac32)\ge0$ and $\sigma\ge1$, this is at least $4\delta^2\sigma^2+\tfrac w3=a^2+\tfrac w3$.

*If $K\le Y$*, there remains $[K,Y]$ of length $w<\tfrac34$, with $\int G^2\ge\tfrac43w^3\ge\tfrac w3-\tfrac1{9\sqrt3}$.

Adding up, $\int_0^YG^2\ge\sum a_k^2+\tfrac Y3-\tfrac1{9\sqrt3}$. $\square$

Since $W=\tfrac{V}{6\pi}(\kappa^2-1)^{3/2}\ge\tfrac V{6\pi}\big(\kappa^3-\tfrac32\kappa\big)$, the inequality $N_D\le W$ follows from
$$2\sum_{k=1}^Kd_kx_k+\frac\kappa\pi\Big(\frac{\sin2T}4-\frac T6\Big)\ge\frac1{9\sqrt3}.\tag{7.1}$$

**7.1. $T\le0.99$.** If $\kappa<\pi/T$ then $N_D=0$. If $\kappa\ge\pi/T$, the second term of (7.1) is at least $\tfrac{\sin2T}{4T}-\tfrac16$, which decreases in $T$ and at $T=0.99$ exceeds $\tfrac1{9\sqrt3}$ by more than $0.00085$. No finite check is needed.

**7.2. $0.99\le T\le T^*$, $\kappa\ge11$.** Since $\eta\ge\tfrac4\pi v\ge\tfrac4\pi\sin v\ge\tfrac{4zc}{\pi b}$ and $\eta$ decreases in $y$, $d_k\ge\tfrac{c\,x_k}{\pi b}$. Also $x_k\ge2(Y-k+\tfrac14)$, so comparing a sum with an integral, $\sum x_k^2\ge\tfrac43(Y-\tfrac34)^3$. Hence the left side of (7.1) minus the right side is at least
$$F(\kappa,T)=\frac{8c}{3\pi\kappa s}\Big(\frac{\kappa T}\pi-\frac34\Big)^3+\frac\kappa\pi\Big(\frac{\sin2T}4-\frac T6\Big)-\frac1{9\sqrt3},\qquad c=\cos T,\ s=\sin T.$$
For $\kappa\ge11$, $F/\kappa$ is increasing in $\kappa$, so $F(11,T)>0$ suffices. Interval arithmetic gives $F(11,T)\ge0.0424$ on $[0.99,T^*]$.

**7.3. $0.99\le T\le T^*$, $\kappa\le11$.** Then $W<187$. Let $\kappa_K(T)$ be the value at which $W=K$. It suffices that the lattice bound for $N_D$ is at most $K-1$ just below $\kappa_K(T)$, for each $K$ with $1\le K\le187$: then $N_D\le K-1\le W$ while $K-1\le W<K$. For $K=1$ this is $W(\lambda_1)\ge1$, that is $T\le T^*$. In the lattice bound the term $l=0$ is counted exactly, and the upper bound for $g$ is used only for $l\ge1$. For $2\le K\le188$ we verified it in interval arithmetic for all $T\in[0.99,1.45198032]$, using that $\kappa_K$ decreases in $T$ while $g$ increases in $\kappa$ and in $T$.

With Section 2, this proves Theorem 3. $\square$

# Computer-assisted steps {#sec.computer}

The programs are in `code/` and use the interval type of mpmath 1.2.1 at 80 or 100 bits. Floating point chooses the boxes; interval arithmetic decides every accepted inequality.

The interval functions `atan2`, `exp` and `log` of this mpmath version are not rounded strictly outward: in random tests an enclosure sometimes missed the true value by about one unit in the last place. The programs therefore call them through `ivsafe.py`, which widens each endpoint by a relative $2^{16}$ units in the last place. We found no such miss for the four operations, integer powers, square root, sine or cosine, which are used as shipped. The programs also refuse to run under `python -O`, which would remove their checks.

| Script | Role in the proof | Result |
|---|---|---|
| `symbolic_identities.py` | exact algebra behind (4.4), Prop. 4.2, Step 4 and Lemma 7.1 (sympy) | all identities verified |
| `cert_constants.py` | constants in 6.2 and 7.1 | all certified |
| `cert_s2_neumann.py` | (6.3) for $3\le K\le240$, all $c\in[0,1]$ | certified, 4470 boxes |
| `cert_s3_dirichlet.py` | digits of $T^*$; $F(11,T)>0$; 7.3 for $2\le K\le188$ | certified, 1303 boxes |

: The programs on which the proofs rest.

Each runs in under ten seconds on one core. Theorem 1 uses only identities that can be checked by hand. Theorem 2 depends on `cert_s2_neumann.py` for $b\le20$, and Theorem 3 on `cert_s3_dirichlet.py` for $T\ge0.99$. The trusted base is Python, sympy, mpmath's interval arithmetic with the widening above, and these scripts. In particular we assume, and do not prove, that the errors of `atan2`, `exp` and `log` stay below the widening.

Two further scripts are floating-point tests and form no part of the proof. `rayleigh_ritz_check.py` computes eigenvalues by a Rayleigh-Ritz method that uses none of the formulas above, and compares the counts with $W$ on both sides of each critical radius. `component_checks.py` tests (3.1), (3.2), the phase bounds and the two lattice inequalities separately, and tests the interval functions for misses. Both are independent checks by other means, not a second interval implementation: the published code has one, the one described above, and no part of the proofs is formalized in a proof assistant.

# Concluding remarks {#sec.conclusion}

The proof of Theorem 2 gives a margin in part of the Neumann case: for $q\sin R\ge20$ it shows that $N_N\ge W+0.103\cos R$. We do not claim that the constant $0.103$ is the best possible.

Theorem 1 also has a Euclidean limit. Letting $R\to0$ with $q\sin R=\Lambda$ fixed gives $N\le\tfrac{\Lambda^2}4-\tfrac18$ for the unit disk whenever $N\ge1$. Bounds of this kind are known; see [FLPS, GMWZ].

Two natural directions are not treated here: the Neumann problem for caps on $S^3$, including whether it has a sharp radius, and caps on spheres of dimension four and higher.

# Code and data {#sec.code .unnumbered}

The programs of Section 8 are in the folder `code/` published with this paper. They need Python 3, mpmath and sympy, take no input data, and print the values quoted here. The code and data are archived at https://github.com/mik-tf/polya-spherical-caps (DOI: 10.5281/zenodo.25571365).

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

[Bag1] F. E. Baginski, "Ordering the zeroes of Legendre functions $P_\nu^m(z_0)$ when considered as a function of $\nu$", J. Math. Anal. Appl. 147 (1990), 296-308. <https://doi.org/10.1016/0022-247X(90)90400-A>

[Bag2] F. E. Baginski, "Upper and lower bounds for eigenvalues of the Laplacian on a spherical cap", Quart. Appl. Math. 48 (1990), 569-573, <https://doi.org/10.1090/qam/1074972>; Errata, 49 (1991), 399, <https://doi.org/10.1090/qam/1106400>

[BB] P. Bérard, G. Besson, "Spectres et groupes cristallographiques. II : domaines sphériques", Ann. Inst. Fourier 30 (1980), no. 3, 237-248. <https://doi.org/10.5802/aif.800>

[BLPS] D. Buoso, P. Luzzini, L. Provenzano, J. Stubbe, "Semiclassical estimates for eigenvalue means of Laplacians on spheres", 2022. <https://arxiv.org/abs/2205.14537>

[Col] N. Coleman, "Pólya's eigenvalue conjecture is false for spheres", 2022. <https://arxiv.org/abs/2209.12671>

[DLMF] NIST Digital Library of Mathematical Functions, Chapter 14, "Legendre and Related Functions". <https://dlmf.nist.gov/14>

[DZ] G. Dai, L. Zhao, "Pólya's conjecture for hyperbolic balls and Berezin-Li-Yau type inequalities", 2026. <https://arxiv.org/abs/2611.13910>

[FLPS] N. Filonov, M. Levitin, I. Polterovich, D. A. Sher, "Pólya's conjecture for Euclidean balls", Invent. Math. 234 (2023), no. 1, 129-169. <https://doi.org/10.1007/s00222-023-01198-1>

[FMS] P. Freitas, J. Mao, I. Salavessa, "Pólya-type inequalities on spheres and hemispheres", Ann. Inst. Fourier 75 (2025), no. 3, 979-1051. <https://doi.org/10.5802/aif.3657>

[GMWZ] J. Guo, C. Miao, W. Wang, G. Zhan, "Improvement of Pólya's conjecture for balls and cylinders", 2025. <https://arxiv.org/abs/2511.17050>

[Li] Y. Li, "Pólya's Conjecture for the Neumann Eigenvalues on Euclidean Balls", 2026. <https://arxiv.org/abs/2607.25958>

[LL] J. J. Langford, R. S. Laugesen, "Scaling inequalities for spherical and hyperbolic eigenvalues", J. Spectr. Theory 13 (2023), no. 1, 263-296. <https://doi.org/10.4171/JST/447>
