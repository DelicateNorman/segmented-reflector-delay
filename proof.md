# A narrow receiver and the cost of mirror blocking

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. Newly posed problem in geometrical optics. Partial results for review.

## 1. Arrival times

A uniform sheet of parallel rays is launched at once. In a planar section a segmented reflector sends the rays forward and to the right, to a receiver of short horizontal extent. How much mean travel time must be spent avoiding interception by later mirrors?

Let $J_N(b)$ denote the least mean excess length in the sense of infimum, for at most $N$ curved facets and receiver width $b$, as specified in §2. We ask for the limiting function
$$
                     F(\lambda)=\lim_{N\to\infty} J_N(\lambda/N),
                       \qquad 0<\lambda<\infty ,
$$
including whether the limit always exists.

We find that a point receiver and an arbitrarily short fixed receiver give **different** limiting costs. In our units they are approximately
$$
                     J_* = 0.193113,\qquad J_g = 0.190995 .
$$
The first cost comes from a packing constraint on viewing angles; the second is the bound from separate shortest paths. We give bounds of matching order on the gap above $J_g$ for the full two-parameter problem. These identify a transition when width is comparable to the inverse number of facets, but leave its profile undetermined.

The model is in vacuum, at unit light speed, in the ray limit. A facet can be very steep. Neither diffraction nor mirror thickness is included. The objective is the first moment of arrival time, not image quality or pulse width.

\newpage

## 2. Admissible optics

Use dimensionless coordinates $(x,y)$ and launch from $(x,0)$, $0\le x\le1$, vertically upwards. Partition $[0,1]$ into at most $N$ nondegenerate intervals. On each closed interval place a $C^2$ mirror graph $y=f(x)$ with $0<f<6$, including one-sided data at endpoints. Different heights at a partition point are allowed. There are no vertical connecting walls.

Only incident rays at the finitely many partition points are disregarded. Every other ray must reflect specularly once, then reach
$$
                      [2,2+b]\times\{6\},\qquad 0\le b\le1/4 ,
$$
without further contact with **any** mirror, including endpoints. Crossings between light rays are allowed. No order of arrival or of hitting the receiver is prescribed. All interiors must be served, with no unilluminated gaps.

Write $(2+u(x),6)$ for the arrival point. With $d=2-x$, the excess over the vertical reference length six is
$$
             a(x)=\sqrt{(d+u)^2+(6-f)^2}-(6-f).
$$
Thus the objective is $J=\int_0^1 a(x)\,dx$ with $J_N(b)$ its infimum. Increasing either $N$ or $b$ cannot increase this value. A single facet suffices for feasibility (§6).

Choosing $f=u=0$ in the formula gives a pointwise lower bound even when those choices do not obey the optics. Its integral is
$$
                    J_g=\int_1^2(\sqrt{36+d^2}-6)\,dd .
$$
The open question concerns the precise model above, with the aperture width as length unit and fixed transverse offset and propagation height.

\newpage

## 3. Results in the note

Define
$$
 R_N(b)=\min\left\{1,\max\left(N^{-1/2},(Nb)^{-1}\right)\right\}
$$
with the infinite reciprocal convention at zero. We obtain
$$
       10^{-11} R_N(b)\ \le\ J_N(b)-J_g\ \le\ 10^5 R_N(b).
$$
The constants are deliberately loose. For a point receiver we obtain the exact limit
$$
          J_*=\lim_{N\to\infty}J_N(0)
              =\frac{7}{3(\sqrt{37}+6)}>J_g .
$$
In fact with $T=\log 2$,
$$
             J_N(b)\ \ge\ e^{-(N+2)bT}J_* .
$$
Consequently the same point limit holds when $Nb\to0$, whereas $Nb\to\infty$ gives the geometric limit $J_g$. For $b=\lambda/N$, taking $N$ large enough that $b\le1/4$, we have for example
$$
 \begin{aligned}
 \liminf J_N(b)&\ge
 \max\left\{2^{-\lambda}J_*,\
               J_g+10^{-11}\min(1,1/\lambda)\right\},\\
 \limsup J_N(b)&\le \min\left\{J_*,\ J_g+10^5/\lambda\right\}.
 \end{aligned}
$$
Neither bound implies convergence at fixed positive $\lambda$. In particular monotonicity in the separate parameters is not monotonicity along the specified sequence.

Sections 4–8 give the lower bounds. Sections 9–15 construct layouts. Sections 16–18 concern checks and background.

\newpage

## 4. Coordinates for blocking

Put
$$
 t=\log(2/d),\quad 0\le t\le T,\qquad
 s=\operatorname{arsinh}((6-y)/d),\qquad S(t)=\operatorname{arsinh}(6/d).
$$
At a fixed abscissa larger $s$ means smaller height. We have $dx=d\,dt$, $0<s<S(t)$ on the mirrors, and
$$
       0.94< S'(t)=\frac6{\sqrt{36+d^2}}<0.987.
$$
Use $s(t)$ also for the coordinate of a reflecting point. Write $m=(6-f)/(d+u)>0$ for the reflected slope in the physical plane, and $r=\operatorname{arsinh}m$. A tangent of slope $p$ reflects $(0,1)$ into $(2p,p^2-1)/(1+p^2)$, so
$$
           f'=m+\sqrt{1+m^2}=e^r,\qquad
           a=(d+u)e^{-r}.
$$
In particular $u$ is continuous in each facet interior. Differentiating $s$ along a mirror gives
$$
 \frac{ds}{dt}=\frac{\sinh s-e^r}{\cosh s},
 \qquad 0\le 1+\frac{ds}{dt}
             =\frac{e^s-e^r}{\cosh s}\le2u .
$$
Indeed $0\le s-r\le\log(1+u/d)\le u$, by integrating the derivative of $\operatorname{arsinh}$ in logarithmic argument. Thus $s$ decreases strictly on each facet with speed between $1-2u$ and one, with no bound needed on the derivative of $u$.

\newpage

## 5. A packing inequality

For an individual outgoing ray the coordinate at a later aperture parameter $v$ is
$$
 \sigma(v)=\operatorname{arsinh}\!\big(m(1+u/d(v))\big),
 \qquad
 \sigma'(v)=\frac{u}{d(v)+u}\tanh\sigma(v)\in[0,u] .
$$
In particular $\sigma(t)=s(t)$ at emission. It cannot hit its own facet again because that facet has decreasing coordinate. For different facets $i<j$ the sign of
$\sigma_t(v)-s(v)$, with the subscript indicating the emitting parameter, is fixed on the product of the two open intervals. This follows by continuity, connectedness and the prohibition on contact.

In any time bin of width $w$ retain arbitrary subsets of the facet interiors on which $u\le\eta$. For each nonempty one take the closed interval spanned by its $s$ values. For each earlier and later pair, one of two alternatives holds:

* the earlier interval lies above the later in $s$ except for a possible overlap of length at most $\eta w$;
* the earlier interval lies wholly below the later, possibly touching.

More precisely, writing $[l_i,h_i]$ for these intervals, either $h_j\le l_i+\eta w$ or $h_i\le l_j$. This follows by comparing with the earlier ray and using its drift bound. Therefore removing length $\eta w$ from the **upper** end of each interval, discarding short intervals, gives disjoint interiors.

The use of spans here permits retained sets with many components. A facet that changes its aiming point rapidly still counts only once in a bin. Subsequent estimates are insensitive to the values at finitely many seams.

\newpage

## 6. Point focusing and the small-width limit

For $b=0$, the coordinate along a ray stays constant, and each facet has $s'=-1$. Consider $t$ with Lebesgue measure on $[0,T]$. For $0\le z\le S(T)$ the length of the set where $s>z$ is at most $S(T)-z$: the images are disjoint in their interiors.

For nonzero $b$ use §5 with one bin and retain points above $z$. Since $|s'|\ge1-2b$ along every facet, the sum of span lengths is at least the measure of the selected set minus $2bT$. Trimming loses at most $NbT$. Thus in both cases
$$
     |\{s>z\}|\le S(T)-z+L,\qquad L=(N+2)bT .
$$
The increasing rearrangement satisfies $s^\uparrow(t)\le S(T)-T+t+L$ almost everywhere. This follows by taking the right side as the threshold $z$ when it is below $S(T)$.

In §4 we have $a\ge de^{-s}$. The weight $d^2$ decreases, so arranging $s$ increasingly minimizes the weighted integral of $e^{-s}$: by layer cake place the largest levels of $e^{-s}$ at the smallest weights. Hence
$$
      J\ge\int_0^T d^2 e^{-s^\uparrow(t)}dt
       \ge e^{-L}\int_1^2\frac{d^2}{\sqrt{37}+6}\,dd=e^{-L}J_* .
$$
This exceeds the geometric integral at $L=0$ by pointwise comparison away from $d=1$.

For feasibility $s(t)=1.5-t$ is a single point-aimed facet by §4, with $0<s<S$ and $a=2e^{-1.5}<1$. It gives an upper bound for every width.

\newpage

## 7. Approaching the point value

Divide $[0,T]$ into $N$ bins of equal width $w=T/N$. In bin $[t_i,t_i+w]$ prescribe
$$
              s(t)=S(T)-T+t_i-w-(t-t_i)-i_0 ,
$$
where $i_0>0$ is a small common slack, say $w^2$. These values stay below $S(t)$ since $S(T)-T+t\le S(t)$ by §4. They are positive for all sufficiently large $N$. The relation $s'=-1$ gives exactly the required reflection to $(2,6)$ by reversing the computation of §4. Each successive coordinate interval begins at the preceding upper endpoint when read in increasing $s$ order. Thus the interiors are disjoint; emitted rays from facet interiors also avoid all other endpoints. The point cost tends to $J_*$ by uniform convergence to $S(T)-T+t$ away from seam choices.

For the lower estimate at arbitrary width let $E=J-J_g$. The derivatives of the excess $a$ with respect to height and offset are respectively
$$
  1-\frac{6-f}{\sqrt{(6-f)^2+(d+u)^2}},\quad
   \frac{d+u}{\sqrt{(6-f)^2+(d+u)^2}}.
$$
Both are at least $1/74$ and at most one in our range. Here $1-6/\sqrt{37}>1/74$. In particular
$$
         \int_0^T (f+u)\,dt\le74E
$$
since $d\ge1$. Also $0\le S(t)-s(t)\le f$.

The following local use of packing measures how often the height and offset can both be small.

\newpage

## 8. Local packing gives the two scales

Write $R=R_N(b)$, $h=10^{-3}R$. Use $M=\lceil T/h\rceil$ equal bins of width $w=T/M$, so $h/2\le w\le h$. Put $q=10^{-3}w$ and $\eta=\min(q,b)$. Retain points where $f+u\le q$. Their total measure is at least $T-74E/q$.

Within a bin the retained coordinates lie in an interval of length at most $0.987w+q$ by the bound on $S'$ and §7. The sum of their facet spans before trimming is at least $1-2\eta$ times the retained measure in that bin, by monotonicity and the derivative bound on the retained set. This uses only the change of variables on a single monotone facet.

Across all bins there are at most $N+M$ nonempty facet-bin intersections. Applying §5 and summing yields
$$
 (1-2\eta)(T-74E/q)
       \le 0.988T+(N+M)\eta w .
$$
Now $M\eta w\le0.001T$ and $N\eta w\le0.001$. For the latter, if $R=N^{-1/2}$ use $\eta\le w$; otherwise use $\eta\le b$ and $NbR\le1$. Hence
$$
   74E/q\ge (1-0.002-0.988-0.001)T-0.001>0.005 .
$$
Since $q\ge R/(2\cdot10^6)$ this proves the stated lower estimate.

The two scales come from limiting the drift in two ways. Even if the receiver permits a large drift, a nearly optimal family cannot use a large offset on much of the aperture because that itself costs travel time.

\newpage

## 9. Construction: reuse a range of viewing angles

We build a layout for $b>0$. In each short block of the $t$ axis the mirrors will occupy an $s$ range shorter than the block length. For a point target this is impossible by §5. With a little extra width we can send the early rays through a row of intermediate foci, leaving gaps in which to put the last mirrors. These rays continue beyond their foci without any additional interaction.

Take $B$ equal blocks of width $w=T/B\le0.01$. In every block use local time $v=t-t_0\in[0,w]$, where $t_0$ is its left endpoint. Define
$$
 \begin{aligned}
 L&=S(t_0)-0.91w,\qquad \eta=\min(b,w),\\
 K&=\lceil100/\eta\rceil,\qquad
 \ell=0.45w/K,\qquad L_i=L+1.03i\ell,\quad 0\le i<K .
 \end{aligned}
$$
Thus $\ell/w\le0.0045\eta\le0.000045$. Use the following three groups.

1. On $[0,0.45w]$ put $K$ facets of duration $\ell$. Facet $i$ starts at coordinate $L_i+\ell$ and aims at the interior point of the aperture strip with coordinates
$$
       t=t_0+0.925w,\qquad s=L_i+1.05\ell .
$$
2. On $[0.45w,0.85w]$ put a single facet decreasing from $L+0.90w$ to $L+0.50w$ with derivative $-1$.
3. On $[0.85w,w]$ put $K$ facets in index order with derivative $-1$, each starting at $L_i+0.72\ell$ and lasting $\ell/3$.

The last two groups aim at $(2,6)$. The first group requires justification.

\newpage

## 10. Existence of the early facets

Write $(t_*,s_*)$ for the intended focus of one early facet and $(X,Y)$ for its physical coordinates. At $(t,s)$ on this facet, a ray through the focus has physical slope
$$
       m=\frac{d(t)\sinh s-d(t_*)\sinh s_*}{d(t)-d(t_*)}.
$$
We want $m>0$ and $u=d(t)(\sinh s/m-1)$ small and positive.

Consider the entire box $L_i\le s\le L_i+\ell$ over this facet's time interval. Then $s>1$, $0<s_*-s\le1.05\ell$ and
$$
  1-d(t_*)/d(t)=1-e^{-(t_*-t)}\ge1-e^{-0.475w}>0.46w .
$$
The logarithmic derivative of $\sinh$ is less than two here, so $\sinh s_*/\sinh s\le1+3(1.05)\ell$ by $e^x\le1/(1-x)$ for small positive $x$. Thus
$$
     1>\frac{m}{\sinh s}\ge
     1-\frac{3(1.05)}{0.46}\frac{\ell}{w}>0 .
$$
Using $d(t)\le2$ gives $0<u\le30\ell/w\le0.135\eta<b$. Section 4 now gives a smooth differential equation for $s$ on the box: substitute this slope $m$ into the expression for $s'$. The derivative is between $-1$ and zero. The solution from the prescribed top left point therefore exists to the right edge and stays in the box. This also proves that each forward ray reaches its focus, not just the extended line through that point.

\newpage

## 11. Where the early rays travel

Along each early ray, the positive derivative of $\sigma$ from §5 obeys
$$
 0\le\frac{d}{dv}\log\sigma'(v)
   =\frac{d(v)}{d(v)+u}
      +\frac{u}{d(v)+u}\operatorname{sech}^2\sigma(v)\le 2
$$
using absolute $t$ time as the variable $v$ in this display. The change in $\sigma$ between emission and the focus is at most $1.05\ell$ over an interval of length at least $0.475w$. Throughout the remainder of the same block, starting at emission, the derivative is consequently bounded by
$$
        e^{2w}\frac{1.05\ell}{0.475w}<2.4\ell/w .
$$
This compares the maximum with the average over the approach to the focus. It holds on either side of the focus, including after the rays cross.

Throughout the last group the time difference from the focus is at most $0.075w$. Hence every ray of early facet $i$ stays between
$$
                  L_i+0.87\ell\quad\text{and}\quad L_i+1.23\ell
$$
there. In contrast the last facet with index $i$ lies between $L_i+(0.72-1/3)\ell$ and $L_i+0.72\ell$. The preceding early bundle reaches at most $L_i+0.20\ell$, and the present one starts above the last facet's upper end. Thus **all** early bundles avoid every last facet, endpoints included.

Aiming through a focus saves angle range because it narrows the bundle precisely while it traverses the last group. It is not necessary to keep it narrow throughout the flight.

\newpage

## 12. All remaining clearance checks

During the early group, a ray from index $i$ cannot meet a later early facet of index $i+j$, $j\ge1$. At that facet the coordinate of the ray is at most
$$
        L_i+\ell+2.4(j+1)\ell^2/w < L_i+1.03j\ell
$$
by the small ratio $\ell/w$. This is below the whole later interval in $s$. Nor can any of these rays hit the middle facet: throughout this block they stay below
$$
             L+1.03(0.45w)+(1+2.4)\ell<L+0.50w .
$$
The middle facet sends out rays at constant coordinate at least $L+0.50w$, strictly above the last group in this coordinate. Last-group rays stay constant in disjoint coordinate slots. Same-facet encounters are excluded by §5.

All mirror coordinates in the block lie in $[L,L+0.90w]$, inside $(0,S(t))$ because $S$ is increasing and $S(0)>1.8$. The block therefore respects the physical height bounds. The $s$ bases of blocks $j$ blocks apart differ by at least $0.94jw$. At a later block a ray from the first one has coordinate at most
$$
             L+0.90w+0.002(j+1)w<L+0.94jw,\qquad j\ge1 ,
$$
since the global drift per unit time is at most $u\le0.135\eta<0.002$. It cannot touch any later mirror. After $x=1$ the path to the receiver is unobstructed. All comparisons between different facets have strict clearance and do not rely on an endpoint averaging convention.

This completes the check of single reflection for all incident rays except the stipulated seams.

\newpage

## 13. Cost and facet count

The coordinate deficit satisfies $0<S(t)-s(t)\le1.91w$. Since $d\cosh S=\sqrt{36+d^2}\le\sqrt{40}$, the height obeys
$$
          f=d(\sinh S-\sinh s)\le1.91\sqrt{40}\,w<13w.
$$
We also have $u\le w$, so §7 gives $E\le14w$. No postselection of incident rays enters the cost. The facet count is
$$
        B(2K+1)\le\frac{203}{w\min(b,w)}
$$
by $B=T/w$, $T<1$, and rounding $K$ upwards.

Suppose $R=R_N(b)\le10^{-5}$. Then $b>0$ and we can take
$$
       B=\left\lfloor\frac{T}{500R}\right\rfloor,
       \qquad 500R\le w\le1000R\le0.01 .
$$
In this regime $R\ge N^{-1/2}$ and $R\ge1/(Nb)$. Thus $Nw^2\ge500^2$ and $Nwb\ge500$. The count is at most $N$ and $E\le14000 R$.

For $R>10^{-5}$ the single feasible facet of §6 gives $E<1\le10^5R$. This proves the remaining uniform estimate of §3. Rounding and the coarse single-facet regime are why the stated constants are not intended for precise device performance.

For any fixed $b>0$, the large-$N$ order is $N^{-1/2}$. For $1/N\ll b\ll1/\sqrt N$ it is $1/(Nb)$. The proof uses no upper bound on curvature or restriction on how fast the target offset changes within an admissible facet.

\newpage

## 14. A physical description of the facets

For a ray from the upward beam reaching a fixed focus $(X,Y)$ from a mirror below and to the left, let the excess for travel **to the focus** be $a_0>0$. The parabolic graph
$$
    f(x)=Y+\frac{a_0^2-(X-x)^2}{2a_0}
$$
has exactly this excess. Given the initial point $(x_0,y_0)$ of a facet, its parameter is
$$
 a_0=\sqrt{(X-x_0)^2+(Y-y_0)^2}-(Y-y_0).
$$
While $f<Y$, the tangent slope $p=(X-x)/a_0>1$ gives reflected slope
$$
       \frac{p^2-1}{2p}=\frac{Y-f(x)}{X-x}.
$$
This is exactly the differential equation used for the facet in §10. Conversely the excess is constant by differentiation on any facet obeying that equation. Hence the entire construction uses parabolic arcs. No differential equation solver is needed to produce a layout.

For the early mirrors $a_0$ is generally different from the excess to the **receiver**. The ray continues past its intermediate focus. Its receiver offset is
$$
               u=X-2+(6-Y)/m ,
$$
where $m$ denotes the reflected physical slope. The middle and last mirrors focus directly at the left end of the receiver and have $u=0$.

These formulas also provide an independent audit in ordinary $x,y$ coordinates. We give a finite layout next. Its dimensions were chosen for ease of inspection rather than for a small upper bound on the optimum.

\newpage

## 15. A finite layout

Use §9 with one block $w=\log 2$ and $K=128$, replacing the asymptotic small-block and count prescriptions **only for this example**. The resulting 257 arcs pass the physical-coordinate test of §16 at $b=0.011$. The greatest offset, understood as a supremum over facet interiors, lies between 0.01062 and 0.01063. This is a feasibility and clearance check, not the proof of the large-$N$ bound.

\begin{center}
\includegraphics[width=\linewidth]{rays.png}
\end{center}

In A, the green facets send light through intermediate foci; navy and rust denote the middle and last groups. Incoming light travels upward. Horizontal and vertical scales differ. At this scale many distinct facets appear contiguous, and the illuminated part of the receiver appears pointlike.

B uses the coordinates of §4 for a close view of some late facets. Its horizontal axis is $(t-0.925w)/(\ell/3)$ and its vertical axis is $(s-L_{64})/\ell$ with indices starting at zero. The fine green bundles fit between successive rust arcs as they cross the last group. The compression occurs before the final flight to the receiver. This rendering samples rays for illustration only.

\newpage

## 16. Verifying every ray in the finite example

The program **physical.py** constructs each facet from its start, end abscissa and focus using §14. The partition identities follow directly from the specification; endpoint overlaps in the program are consistency checks. Positive parameter and final slope above one suffice for all intermediate slopes since $p$ decreases with $x$. The height increases and $m=(p-1/p)/2$ decreases. Thus the two endpoint angles bound every receiver offset. The incident ray starts below the mirror and the outgoing line cannot hit its own arc again: the next intersection of the focus line with the full parabola is beyond the focus abscissa. Equivalently apply §5.

For any earlier facet and any later one, the two endpoint rays of the former bound every outgoing ray in height at every later abscissa: they share a focus and their slopes bracket all intermediate slopes. On a later interval $[u,v]$, subtract the later parabola of parameter $a_0$ from either line. The exact difference $D$ is a quadratic with Bernstein coefficients
$$
       D(u),\qquad \frac{D(u)+D(v)}2-\frac{(v-u)^2}{4a_0},
       \qquad D(v).
$$
This follows by expanding in $1-\xi,\xi$ with $\xi=(x-u)/(v-u)$. If all six coefficients have the same strict sign then no ray hits that facet. The program obtains such certificates for all 32,896 ordered-by-position pairs, using 144-bit ball arithmetic.

Shortening the receiver to 0.010 fails the offset test. In another control, replace $0.72$ by $1.12$ in the last group. The midpoint ray from early facet 64 and the graph of late facet 64 have opposite signed height differences at its two endpoints. This proves a forbidden intersection, independently of the loss of a sufficient certificate.

\newpage

## 17. Numerical checks and limits of the argument

The auxiliary script **bounds.py** checks rational inequalities in the packing estimate and the construction. It tests the margins between angular slots and the effect of taking the maximum block size. Three deliberately bad choices fail its checks. It also evaluates the two limiting integrals. Using the primitive
$$
   \frac{d\sqrt{36+d^2}+36\operatorname{arsinh}(d/6)}2
$$
for the square root gives
$$
 \begin{aligned}
 J_g&=0.1909948546108797\ldots,\\
 J_*&=0.1931125706958459\ldots,\\
 J_*-J_g&=0.0021177160849661\ldots .
 \end{aligned}
$$
A second check uses convexity in $d$: the composite midpoint sum with 512 panels lies below $J_g$ and the trapezoid sum above it, with gap below $10^{-7}$.

For the open problem the bounds do imply that any limiting profile would be nonincreasing and have limits $J_*$ and $J_g$ at zero and infinity respectively. They do not identify the optimum use of a small angular drift budget across a macroscopic fraction of the aperture. In particular the construction's intervals need not have optimal relative lengths, and §5 may discard clearance shared across several later facets.

A proposed limit formula should come with layouts satisfying the continuum no-contact constraint and a matching lower bound allowing the aim to vary across each facet. Conversely, showing different subsequential optima would require an actual separation of bounds, not just two constructions with different costs.

\newpage

## 18. Background and scope

This is a newly posed mathematical optics question. We distinguish the following ingredients from the proposed optimization.

* R. Grena, [Geometrical Aspects of the Optics of Linear Fresnel Concentrators: A Review](https://doi.org/10.3390/en17143564) (2024), especially §4.1.3, discusses how reflected radiation can be intercepted by other mirrors. See also V. Sharma, J. K. Nayak and S. B. Kedare, [Effects of shading and blocking in linear Fresnel reflector field](https://doi.org/10.1016/j.solener.2014.12.026) (2015). The forward geometry here is idealized; the collection constraint is exact and includes obstruction by nonadjacent mirrors.
* A. Plakhov, [Plane sets invisible in finitely many directions](https://arxiv.org/abs/1510.06079v1), [Nonlinearity (2018)](https://doi.org/10.1088/1361-6544/aac63b), pp. 5–6 of the preprint, discusses compression of reflected flows, including confocal parabolic mirrors. Our output can spread over a segment and we permit only one reflection. We do not require the outgoing light to resume its original line.
* J. C. Halimeh and M. Wegener, [Time-of-flight imaging of invisibility cloaks](https://arxiv.org/abs/1110.3291) (2011), illustrate why propagation times are distinct observables in ray optics. Here each unit of aperture carries equal weight and travel is at constant speed.

The receiver does not impose a prescribed flux density or output direction. Different rays may hit one point; intermediate ray crossings are also allowed. These freedoms are used in the construction. A finite source angular spread, a prohibition on caustics, a bound on mirror tilt or a clearance constraint on physical supports could change the optimization.

No claim is made that a literature result requires the proposed width scaling. It arises from the bounds for this specific problem.
