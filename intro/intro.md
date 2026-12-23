---
title: "How large can a cap on a sphere be before its tones come too early? An introduction to Pólya's inequality on spherical caps"
description: "A plain-language companion introduction to The Sharp Pólya Radius for Geodesic Caps: Dirichlet and Neumann on the Two-Sphere, Dirichlet on the Three-Sphere."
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
header_title: "How large can a cap be?"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** This companion introduction explains the ideas behind *The Sharp Pólya Radius for Geodesic Caps: Dirichlet and Neumann on the Two-Sphere, Dirichlet on the Three-Sphere*: why a simple ceiling on the number of tones of a drum can fail on a sphere, why it fails for caps beyond an exact size, how the proof covers every cap up to that size and every tone, and which parts rest on a computer.

**Keywords.** Pólya's inequality; spherical cap; drum eigenvalues; Weyl's law; hemisphere; lattice points; interval arithmetic.

*Version 1.0.1, 2026-12-23. DOI: [10.5281/zenodo.25571365](https://doi.org/10.5281/zenodo.25571365). This text is licensed under CC BY 4.0.*

# The question {#sec.question}

Strike a drum and it sounds a lowest tone and a ladder of higher ones. In mathematics the drum is a region $\Omega$, and the squares of its frequencies are the eigenvalues $\lambda_1\le\lambda_2\le\lambda_3\le\cdots$ of the Laplacian. If the edge is clamped, they are the *Dirichlet* eigenvalues. If the edge is free, they are the *Neumann* eigenvalues, and the ladder starts at $0$.

Let $N_D(\lambda)$ and $N_N(\lambda)$ be the numbers of Dirichlet and Neumann eigenvalues up to $\lambda$. Weyl's law says that for large $\lambda$ both counts are close to one simple expression $W(\lambda)$, which depends on the region only through its size. For a flat region of area $A$,
$$W(\lambda)=\frac{A}{4\pi}\,\lambda .$$

Pólya conjectured that for flat regions this estimate always lies between the two counts:
$$N_D(\lambda)\le W(\lambda)\le N_N(\lambda)\qquad\text{for every }\lambda\ge0.$$
Filonov, Levitin, Polterovich and Sher proved the clamped half for balls in every dimension, and the free half for the flat disk [FLPS]. For general regions the conjecture is open.

On a sphere the same two inequalities make sense, but they cannot hold for every region. Take a clamped cap and let it grow until it covers almost the whole sphere. Its lowest tone falls towards zero, and so does $W$ at that tone. The count there is $1$, so the count is above the estimate. The question is therefore: up to what size do the inequalities hold?

# The shapes {#sec.shapes}

A *cap* of radius $R$ is the set of points of the sphere within distance $R$ of a pole, where distance is measured along the surface. On a sphere of radius $1$ this distance is the angle seen from the centre, so a cap can be described in degrees.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\linewidth]{figures/fig1_caps.pdf}
\caption{Three caps on the ordinary sphere, seen from the side.}
\end{figure}

The figure shows caps of radius $45^\circ$, $90^\circ$ and $120^\circ$, each with its rim drawn as an ellipse and its radius marked as an angle at the centre. The middle one is the hemisphere. The first two are blue because both inequalities hold for them. The last is red because both fail.

The paper also treats the three-dimensional sphere $S^3$: the set of points at distance $1$ from the origin in four-dimensional space. It cannot be drawn in the same way, but a cap is defined in the same way, and it is a solid, three-dimensional region. The ordinary sphere is called $S^2$.

# The result {#sec.result}

The paper proves three statements.

1. **Clamped caps on $S^2$.** The inequality $N_D\le W$ holds for every $\lambda$ exactly when $R\le90^\circ$. Below $90^\circ$ there is room to spare: once there is at least one tone, the count stays below $W$ by at least $\tfrac18\cos R$.
2. **Free caps on $S^2$.** The inequality $W\le N_N$ holds for every $\lambda$ exactly when $R\le90^\circ$.
3. **Clamped caps on $S^3$.** The inequality $N_D\le W$ holds for every $\lambda$ exactly when $R\le T^*$, where $T^*=83.19234415\ldots$ degrees.

On $S^3$ the paper treats clamped caps only; free caps on $S^3$ are not treated.

The hemisphere cases were known before. Those on $S^2$ go back to Bérard and Besson [BB], and Freitas, Mao and Salavessa treated hemispheres in every dimension [FMS]. That the clamped inequality fails just beyond the hemisphere of $S^2$ was also known [BLPS]. A search of arXiv, OpenAlex, Crossref and Zenodo (22 December 2026) found no earlier statement of the result for all smaller caps on $S^2$, or of the exact radius on $S^3$.

**Why the hemisphere of $S^2$ is special.** Its clamped tones can be written down. The eigenvalues are $2,6,12,20,\ldots$, that is $l(l+1)$ for $l=1,2,3,\ldots$, and the value $l(l+1)$ occurs $l$ times. So the count at $l(l+1)$ is
$$1+2+\cdots+l=\frac{l(l+1)}2 .$$
For the hemisphere $W(\lambda)=\lambda/2$, which is the same number. The count touches the estimate at every single tone, and there is no room at all.

**Why the radius on $S^3$ is not $90^\circ$.** On $S^3$ the lowest tone decides. For a clamped cap of radius $T$, in radians, it is $\lambda_1=(\pi/T)^2-1$. The count there is $1$, so the inequality needs $W(\lambda_1)\ge1$. That condition reads
$$\Big(\frac{\pi^2}{T^2}-1\Big)^{3/2}\,(2T-\sin2T)\ \ge\ 6\pi .$$
The left side falls as $T$ grows, and it equals $6\pi$ at one radius only, $T^*$. At the hemisphere, $\lambda_1=3$ and $W(3)=\tfrac{\sqrt3}2\approx0.87$, which is too small.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\linewidth]{figures/fig2_first_tone.pdf}
\caption{Weyl's estimate at the lowest clamped tone, against the radius of the cap.}
\end{figure}

The figure plots $W(\lambda_1)$ against the radius, from $20^\circ$ to $120^\circ$. The solid blue curve is for $S^2$ and the dashed red curve is for $S^3$. Both fall as the cap grows. Where a curve is below the horizontal line at height $1$, the inequality fails at the lowest tone. The blue curve meets the line at $90^\circ$ and the red one at $83.19^\circ$.

So failure beyond the critical radius is the easy half. The hard half is that nothing else goes wrong before it: for every smaller cap, all the infinitely many higher tones obey the inequality too.

# How the proof works {#sec.proof}

**One number for each spin.** A cap is symmetric about its pole, so its tones can be sorted by how often the pattern repeats around the pole. Call that number $m$. For each $m$ what remains is a problem in one variable, the distance to the pole.

**A phase that counts.** In that one-variable problem the solution oscillates like a wave. Each time its phase passes another half turn, the solution gains a zero, and one more tone of that $m$ lies below the energy we are looking at. Counting tones thus becomes measuring a phase. The paper compares the true phase with a simpler one, given by an explicit formula, and shows that after one fixed shift the true phase is always on the side of it that the inequality needs. This holds for every cap up to the hemisphere.

**Counting dots under a curve.** After this step the number of tones is bounded by the number of dots of a regular grid, slightly shifted, that lie under an explicit curve. The area under the curve is what gives Weyl's estimate. Because the curve is convex, the number of dots can be compared with the area by elementary geometry, and the difference has the right sign.

For clamped caps on $S^2$ this is the entire proof, and no computer is needed. In the other two cases the geometry is enough when the energy is high, or, on $S^3$, when the cap is not too close to the critical radius. What is left is a bounded range of energies and radii.

The general plan, a phase bound followed by a count of dots, is not ours. It was used for flat balls in [FLPS] and for hyperbolic balls in [DZ].

# Trusting the numbers {#sec.trust}

A bounded range of energies and radii still contains infinitely many cases, so testing examples would prove nothing. The programs use *interval arithmetic* instead. They cut the range into small boxes and, for each box, compute an interval that must contain every value taken there. If the whole interval has the right sign, the inequality is proved for the whole box. The free case on $S^2$ took 4470 boxes and the case on $S^3$ took 1303. Each run takes under ten seconds.

Two points need care. A few functions of the interval library sometimes return an interval that misses the true value by about one unit in the last digit kept, so the programs widen those intervals by 65536 such units. And one way of starting Python silently switches off the checks, so the programs refuse to run that way.

What is still taken on trust is stated in the paper: Python, the libraries, and the assumption that the library's errors stay below that widening. A separate program computes the tones by an unrelated method and compares the counts with $W$ on both sides of each critical radius. It agrees with the theorems, but it is only a test. There is no proof checked by a proof assistant.

# Code and data {#sec.code .unnumbered}

The programs are in the folder `code/`. The code and data are archived at https://github.com/mik-tf/polya-spherical-caps; the archived DOI is added in version 1.0.1.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full argument is in the accompanying research paper, *The Sharp Pólya Radius for Geodesic Caps: Dirichlet and Neumann on the Two-Sphere, Dirichlet on the Three-Sphere*.

# References {#sec.refs .unnumbered}

[BB] P. Bérard, G. Besson, "Spectres et groupes cristallographiques. II : domaines sphériques", Ann. Inst. Fourier 30 (1980), no. 3, 237-248. <https://doi.org/10.5802/aif.800>

[BLPS] D. Buoso, P. Luzzini, L. Provenzano, J. Stubbe, "Semiclassical estimates for eigenvalue means of Laplacians on spheres", 2022. <https://arxiv.org/abs/2205.14537>

[DZ] G. Dai, L. Zhao, "Pólya's conjecture for hyperbolic balls and Berezin-Li-Yau type inequalities", 2026. <https://arxiv.org/abs/2611.13910>

[FLPS] N. Filonov, M. Levitin, I. Polterovich, D. A. Sher, "Pólya's conjecture for Euclidean balls", Invent. Math. 234 (2023), no. 1, 129-169. <https://doi.org/10.1007/s00222-023-01198-1>

[FMS] P. Freitas, J. Mao, I. Salavessa, "Pólya-type inequalities on spheres and hemispheres", Ann. Inst. Fourier 75 (2025), no. 3, 979-1051. <https://doi.org/10.5802/aif.3657>

