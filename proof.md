# The time cost of limiting peak stirring speed

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
*Incompressible transport. New question and supporting results for review.*

## 1. Two bounds on the same flow

Fill the unit square torus with equal amounts of two fluids. Initially the scalar is $+1$ for $|x|<1/4$ and $-1$ elsewhere, where $x$ is the horizontal coordinate modulo one, centered at zero. Ignore null sets. The fluid is stirred without molecular diffusion:
$$
 \theta_t+u\cdot\nabla\theta=0,\quad \nabla\cdot u=0,\qquad
 \int_{\mathbb T^2}|u(t)|^2\le1,\quad |u(t,x,y)|\le B .
 \tag{1}
$$
We require $u\in C^\infty([0,T)\times\mathbb T^2)$, periodic in space. Use the scalar transported by its classical flow. No derivative bound is imposed as $t\uparrow T$. The endpoint requirement is **perfect mixing**:
$$
 \theta(t)\rightharpoonup0\ \text{in }L^2\quad (t\uparrow T).
$$
Equivalently the mean-zero $\dot H^{-1}$ norm tends to zero: test fixed Fourier modes and bound the high-frequency tail by the uniform $L^2$ bound.

Write $T(B)$ for the infimum of such times; $T(\infty)$ drops the pointwise cap. Think of the root mean square speed as a kinetic energy budget. Concentrating motion into a very thin region can make peak speeds large even at fixed energy. How much faster does that allow the mixing to be?

**Question.** Does the following limit exist, and if so what is its value?
$$
 \lim_{B\to\infty} B^3\left(T(B)-\frac{\pi}{8\sqrt6}\right).
 \tag{2}
$$

\newpage

## 2. What is known and what we prove here

The starting point is Gebhard [G]. In the normalization (1) his energy-only lower bound for the translated half stripes is
$$
 T_0=\frac{\pi}{8\sqrt6}.
$$
He builds a path attaining the bound for one-dimensional averages and proves sharpness in a class of distributional solutions by convex integration. Section 1.6 of [G] explicitly asks about approaching the bound with smooth stirring. Distributional solutions alone need not transport the initial colors by a classical flow.

**Results for review.** We obtain
$$
 \begin{gathered}
 T(\infty)=T_0,\qquad T(B)=1/(4B)\quad(0<B\le1),\\[3pt]
 \frac1{6\sqrt3}
 \ \le\ \liminf_{B\to\infty} B^3(T(B)-T_0)\\
 \le\ \limsup_{B\to\infty} B^3(T(B)-T_0)
 \ <\ \frac{53}{200}.
 \end{gathered} \tag{3}
$$
These are statements about infima. The first equality would settle the smooth approximation question in [G] for the unit square torus. The construction lifts to higher dimensions by ignoring extra coordinates, with the same energy-only lower bound by [G] on unit tori.

Sections 3–9 identify a convex problem in one space dimension with exactly the same infimum at every finite $B>0$. The recovery argument first produces arbitrarily fine approximate mixing by smooth fields. It then finishes the mixing in arbitrarily little time. Both steps are needed.

Sections 10–11 derive a positive delay from the early motion of the color fronts. Sections 12–16 modify the averaged solution of [G] near startup. Simply slowing that solution down gives an upper coefficient of $1/2$. Reshaping the front before it reaches its energy-limited speed is substantially better.

\newpage

## 3. A one-dimensional problem with two constraints

Put $c=1/4$. Let $W_0$ be odd and periodic, equal to $c-|x-c|$ on $[0,2c]$. Thus $W_0'$ is the initial color. Consider Lipschitz paths $W(t,x)$, odd and periodic in $x$, with
$$
 W(0)=W_0,\qquad W(T)=0,\qquad \rho=W_x,\quad m=-W_t.
$$
Require almost everywhere
$$
 |\rho|\le1,\qquad |m|\le B(1-|\rho|),\qquad
 \int_{\mathbb T}\frac{m^2}{1-\rho^2}\,dx\le1,
 \tag{4}
$$
using zero for $0/0$. In particular $\rho_t+m_x=0$. The energy is convex in the pair, as its integrand is
$$
 \frac{m^2}{2(1+\rho)}+\frac{m^2}{2(1-\rho)} .
$$
Let $D(B)$ be the infimum of the durations of these paths.

**Reduction.** For every $0<B<\infty$, $D(B)=T(B)$.

For the lower direction, average the physical flow in $y$ and also with its reflection across $x=0$. At each $x$ take an equally weighted mixture of the laws at $x$ and $-x$, reversing the horizontal velocity in the reflected law. Write $\Theta$ for color and $U$ for horizontal velocity in this mixture. Its mean velocity is zero: the vertical integral of horizontal velocity is spatially constant by incompressibility. Take
$$
 \rho=\mathbb E\Theta,\qquad m=\mathbb E[\Theta U].
$$
Then $\rho$ is even, $m$ odd, and averaging the conservation equation with these signs gives $\rho_t+m_x=0$.

\newpage

## 4. Necessity and the recovery target

The probabilities of the two colors are $(1\pm\rho)/2$, with respective horizontal fluxes $\pm m/2$. The speed cap on each gives the middle inequality of (4). Conditional Jensen gives the integrand in (4) as a lower bound on $\mathbb E[U^2]$. These statements also hold when a color is absent, since then $m=0$.

Take the periodic, mean-zero primitive $W$ of $\rho$. It is odd. The conservation equation gives $W_t=-m$ without a spatial constant because $m$ is odd. The uniform bounds give a Lipschitz representative up to the endpoints. The initial trace follows from the physical transport; perfect mixing forces $\rho$ weakly to zero and hence $W(T)=0$. This proves $D(B)\le T(B)$.

**Two steps in the opposite direction.** Write $\ell=1/M$ and split the torus into $M^2$ squares of side $\ell$. For a balanced binary coloring let
$$
 b_M=\sum_Q\left|\,|Q\cap\{\theta=1\}|-\tfrac12|Q|\,\right|.
$$
Here $|\cdot|$ of a set denotes area. We prove:

1. Given a path in (4), a fixed grid and any positive time allowance, a smooth flow satisfying (1) reaches arbitrarily small $b_M$ from the true initial colors within that allowance beyond the path duration. It can start and finish at rest on open time intervals.
2. For $b_M<\ell^2/100$ a smooth continuation achieves perfect mixing in at most $C\ell/\min(1,B)$ time, for an absolute $C$.

Choose $M$ large first, then make the approximation accurate enough for that grid. In particular a succession of near-optimal flows that only have small negative norm at their respective stopping times would not by itself prove this reduction.

\newpage

## 5. Smooth averages and moving layers

Stretch the path in time by a factor $\lambda>1$ arbitrarily close to one. Extend it constantly to earlier and later times. Convolve in space and time with a smooth nonnegative compactly supported unit kernel (even in space); include short stationary intervals beyond the kernel radius at each end. Finally multiply $W$ by $1-\eta$, $0<\eta<1$. By convexity, the energy bound in (4) is now at most $\lambda^{-2}$, the speed parameter at most $B/\lambda$. Both colors have fractions uniformly bounded away from zero. All added time can be made smaller than the prescribed allowance.

Use the new derivatives and set
$$
 p=(1+\rho)/2,\qquad j=m/2,\qquad p_t+j_x=0.
$$
The starting fraction is arbitrarily close in $L^1(dx)$ to the true indicator, by spatial mollification and small $\eta$. The ending fraction is exactly $1/2$.

Divide the vertical circle into identical cells of height $h=1/K$, where $K$ is a multiple of $M$. In each, with $Y$ the height above its bottom, mark the bottom fraction $p(t,x)$ positive, the rest negative. Consider the continuous periodic streamfunction
$$
 \psi(t,x,Y)=
 \begin{cases}
 Y j/p,&0\le Y\le hp,\\
 (h-Y)j/(1-p),&hp\le Y\le h.
 \end{cases}
$$
On the internal interface both formulas give $hj$; at cell boundaries the value is zero. Thus $(\psi_y,-\psi_x)$ is distributionally incompressible and bounded. It has horizontal velocities $j/p$ and $-j/(1-p)$; its vertical speed is at most $C_1 h$, with $C_1$ finite after regularizing the averages and independent of $K$.

\newpage

## 6. Physical transport and smoothing

Integrating the squared horizontal velocity in $y$ gives
$$
 j^2/p+j^2/(1-p)=m^2/(1-\rho^2).
$$
The horizontal speed is bounded by $B/\lambda$. Take $K$ so large that the vertical component fits both strict margins in the squared bounds. The stationary intervals have zero velocity.

Inside the lower layer let $v=j/p$. Then
$$
 (\partial_t+v\partial_x)p=-p v_x,\qquad
 \dot x=v,\quad\dot Y=-Y v_x.
$$
Thus $Y/(hp)$ is constant along the path. In the upper layer use $1-p,-j,h-Y$ in place of $p,j,Y$. Every interior particle stays away from the moving edges for this entire finite interval: the initial fractional coordinate lies strictly between zero and one, and both thicknesses have a positive minimum. The maps on the two open regions are smooth bijections onto their corresponding regions by the same backwards argument, and preserve area by zero divergence.

Convolve this velocity spatially on the torus with smooth nonnegative unit kernels of shrinking radius. The result is smooth also in time: in the convolution integral split at the smooth graph $hp(t,x)$ and the fixed cell boundaries. The bounds persist by Jensen, and the field stays at rest on the stationary intervals.

For each interior initial point the fields converge smoothly in a tube around its original path. Ordinary continuous dependence, up to first exit from that tube, gives uniform convergence of the trajectories there for sufficiently small radii. Almost every initial point is interior and its endpoint lies off the boundaries of the final layers. Dominated convergence and area preservation therefore give vanishing area of color mismatch at the end, starting from the layered coloring. With the true starting colors the additional mismatch is bounded by the initial $L^1$ error of the fractions. The ideal final layers have $b_M=0$. This proves step 1.

\newpage

## 7. A local rearrangement with bounded speed

We need a simple fact on a square or a double square of short side $\ell$. Two measurable binary patterns of the same positive area in this rectangle can be matched up to arbitrarily small area error by a smooth incompressible motion supported in its interior. Speed at most one and time at most $C_2\ell$ suffice, uniformly in the patterns and accuracy. The motion may rest near both ends.

**An approximate adjacent swap.** On two adjacent small squares of side $a$ one can exchange them, except on arbitrarily small area, in time $C_3 a$. Here are details to keep the speed independent of accuracy. Center the rectangle, normalize the coordinates $s,t$ by their respective half widths, and put
$$
 R=(s^{2k}+t^{2k})^{1/(2k)},\qquad H=R^2,\qquad k\ge1\text{ an integer}.
$$
The physical area $A$ enclosed by $R=1$ is at most $2a^2$. On $0<R<1$ the Hamiltonian flow of $H$ has period $A$: the area inside $H=b$ is $Ab$, and differentiating in $b$ integrates $1/|\nabla H|$ along the orbit. Central symmetry gives central inversion in time $A/2$.

Replace $H$ by a smooth function of $H$ with derivative one on $[\delta,1-\delta]$, zero near zero and for $H\ge1-\delta/2$, and between zero and one elsewhere. The resulting vector field extends smoothly by zero, since it vanishes near the center and the boundary. On $R\le1$ both normalized partial derivatives of $H$ have magnitude at most two. Physical speed is thus at most $C_4/a$. Use a smooth nonnegative time multiplier, supported away from the endpoints, with integral $A/2$ and maximum at most $a/C_4$ on an interval of length $C_3a$. Let $k$ grow and $\delta$ shrink to make the omitted area arbitrarily small.

\newpage

## 8. From swaps to arbitrary patterns

Tile the rectangle by squares of side $a=\ell/n$. Any permutation of these tiles needs only $O(n)$ rounds of simultaneous disjoint adjacent swaps. We give the argument for at most $2n$ rows and columns.

Make a bipartite multigraph of starting and destination rows, one edge per tile. It is regular of degree equal to the column count. Repeatedly remove perfect matchings: edge counting gives Hall's condition at every step. Assign a different intermediate column to each matching. First permute each row so every tile enters its intermediate column, then permute each column to the destination rows, finally permute within those rows.

On a line of length $b$, compare and swap inverted neighbors on alternating odd and even bonds in parallel. This sorts in at most $2b$ rounds. Indeed, thresholding values commutes with comparisons, so it suffices to sort zeros and ones. Label the ones from the right and the zeros from the left, preserving order within each type. An initially inverted pair with indices $i,j$ crosses by round $2(i+j)$: any intervening one must first cross that zero and has smaller index, and any intervening zero must first cross that one and has smaller index. No new inverted pair is created. Induct on $i+j$ and allow two rounds for adjacent particles to cross. Here $i+j\le b$.

Each pattern can be approximated in area by whole tiles with the **same** number of positive tiles: round the cell fractions by majority, then correct the count to the nearest integer to the common positive area divided by $a^2$. The majority error tends to zero by differentiation, and the extra area changed is at most that error plus $a^2$. Permute tiles matching these two rounded patterns.

Section 7 realizes each round in time $C_3a$. The exceptional areas add at worst by area preservation; their sum can be arbitrarily small for this finite list. Tile inversions need only move tile labels, not preserve their orientations. This proves the local fact.

\newpage

## 9. A smooth tail, not just a sequence of endpoints

For each grid square write its excess positive area over half as $d_Q$. These numbers sum to zero. Use a spanning tree of the ordinary grid graph. Send the signed sum of each subtree's excesses from child to parent along its edge. Reverse negative transfers. Net outgoing transfer at each node is its excess and each edge transfers at most $b_M$.

Group edges by horizontal or vertical direction and parity of their starting grid index, ignoring wraps; these are four matchings. Process each matching in parallel. On each pair of squares prescribe a new coloring of their union transferring exactly the scheduled amount of positive area, with the opposite transfer of negative area. This is feasible: even allowing total accumulated area errors less than $\ell^2/100$, the imbalance during the schedule at any node is bounded by
$$
 b_M+4b_M+\ell^2/100< 6\ell^2/100 .
$$
Use the *actual* current areas for these transfers. Section 7–8 approximations make the sum of absolute residual imbalances arbitrarily small. They need not vanish.

Now rearrange independently inside each square, targeting the same positive fraction as its actual fraction in each of its four children. Up to arbitrarily small additional area error this preserves the sum of absolute imbalances on passing to the finer grid. Choose all errors so $b_{2M}<(\ell/2)^2/100$. Repeat forever, halving the grid size each time. At speed $\min(1,B)$ the durations are bounded by a geometric series of sum at most $C\ell/\min(1,B)$. Use fixed positive stage slots proportional to the side length, with rest near joins. This gives smoothness at every time before their sum.

For any smooth test function the integral at stage starts tends to zero by the imbalance bounds and cell oscillations. At intervening times displacement from the stage start is $O(\ell)$ at that stage's scale. Hence the same limit holds throughout, and density gives weak $L^2$ convergence. This proves step 2 and the reduction.

\newpage

## 10. A bound from the initial interface

For a path satisfying (4),
$$
 W_t\ge -B+B|W_x|.
$$
Consequently $W(t,x)\ge W_0(z)-Bt$ for every $z$ within distance $Bt$ of $x$. Indeed integrate along straight segments at speed at most $B$, first mollifying on interior time intervals to justify the inequality along every segment (the differential constraints are convex), then pass to the endpoints by continuity. In particular $T\ge c/B$.

Write $\delta=Bt<c$. Taking the best such starting point on the positive tent gives
$$
 W(t,x)\ge\min(c-|x-c|,c-\delta),\qquad 0\le x\le2c.
 \tag{5}
$$
Oddness controls the other half. For $B\le1$ this clipped tent, extended oddly, is itself feasible up to $T=c/B$. Its flat parts have $W_x=0$, $|W_t|=B$; the rest are stationary. This proves the small-cap assertion by the reduction.

For larger caps we shall use (5) just at a short initial time. The mean-zero primitive realizes the homogeneous negative Sobolev norm of the derivative. Thus, writing $h(t)=\|W(t)\|_2$ and $H=\|W_0\|_2=1/\sqrt{48}$, we get
$$
 \begin{aligned}
 H^2-h(t)^2
 &\le 4\int_0^\delta\big[(c-r)^2-(c-\delta)^2\big]\,dr\\
 &=\delta^2-\tfrac83\delta^3\le \delta^2 .
 \end{aligned} \tag{6}
$$
Here the factor four counts both sides of both interfaces. No single-front assumption on the actual evolution was used.

\newpage

## 11. Lost time under the energy budget

The rest of the path is an admissible one-dimensional subsolution in [G, Definition 2.5], taking $e=m^2/(1-\rho^2)$ with the convention in (4). Its initial derivative is bounded by one, has mean zero and has negative norm $h(t)$. At the terminal time the norm tends to zero. Thus [G, Propositions 2.22–2.23] give $h(t)\le H$ and
$$
 T-t\ \ge\ A\int_0^{\sqrt{1-D}}\sqrt{1-a^2}\,da,\quad
 A=\sqrt2 H,\qquad D=\sqrt{1-h(t)^2/H^2}.
 \tag{7}
$$
At time zero this is $T_0=A\pi/4$. For unrestricted physical speeds the same lower bound follows directly from [G, Theorem 1.3].

By (6), $D\le\sqrt{48}\,\delta$. The most that could have been saved in (7) satisfies
$$
 T_0-(T-t)\le \frac A2\int_0^D\frac{\sqrt v}{\sqrt{1-v}}\,dv
 \le K\delta^{3/2}+O(\delta^{5/2}),\qquad
 K=\frac{A\,48^{3/4}}{3}.
$$
The error is uniform for small $\delta$. Take $t=z/B^3$ for fixed $z>0$. This is before any admissible endpoint for all sufficiently large $B$. Since $\delta=z/B^2$,
$$
 \liminf_{B\to\infty} B^3(T(B)-T_0)
 \ge z-Kz^{3/2}.
$$
The right side is maximized at $z=4/(9K^2)=1/(2\sqrt3)$ and equals $1/(6\sqrt3)$ there. The cone estimate and the energy estimate need not both be sharp along the same flow.

\newpage

## 12. The energy-optimal path and its clock

Parameterize an averaged shape by a growing half-width $0<r<c$. On the positive tent put $s=|x-c|$. Leave $W=c-s$ unchanged outside $s<r$. Inside, use the shape in [G, Section 3.1], in our coordinates,
$$
 D=r/c,\quad \alpha=\sqrt{1-D},\quad z=s/r,\quad
 S=1-D z^2,\qquad W=c\alpha\sqrt S .
 \tag{8}
$$
Extend oddly. The endpoints $r=0,c$ are $W_0,0$ by continuity. Here $D$ refers to the path parameter. With $a=1-z^2$, differentiation at fixed spatial position gives
$$
 -W_r=\frac{a}{2\alpha\sqrt S},\qquad
 -W_s=\frac{\alpha z}{\sqrt S},\qquad
 1-W_s^2=\frac{a}{S}.
$$
The pieces match in value and slope along $s=r$.

For a general such path write
$$
 E_r=\left(4r\int_0^1\frac{W_r^2}{1-W_s^2}\,dz\right)^{1/2},
 \qquad P_r=\sup_{0\le z<1}\frac{|W_r|}{1-|W_s|}.
$$
These are time per unit increase of $r$ required by the energy bound and by a unit speed cap. Use the clock
$$
 \frac{dt}{dr}=\max(E_r,P_r/B). \tag{9}
$$
It enforces both bounds, with degeneracies outside the active region interpreted as in (4). For (8) one finds
$$
 E_r=\frac{\sqrt{2r/3}}{\alpha},\qquad
 P_r=\sup_{0\le z<1}\frac{\sqrt S+\alpha z}{2\alpha}\le\frac1\alpha .
 \tag{10}
$$

\newpage

## 13. Why change the shape?

In the energy clock alone, (8) has total time
$$
 \int_0^c E_r\,dr
 =2c\sqrt{2c/3}\int_0^1\sqrt{1-\alpha^2}\,d\alpha=T_0 .
$$
By (10), the peak constraint cannot increase this clock for $R=B^2r\ge3/2$. For fixed $R$ and $B\to\infty$, $B E_r\to\sqrt{2R/3}$ whereas $P_r\to1$. Thus (9) on this path gives delay coefficient
$$
 \int_0^{3/2}(1-\sqrt{2R/3})\,dR=1/2
$$
by dominated convergence. This already shows $T(\infty)=T_0$ using the smooth recovery and the energy-only lower bound.

**Faster start.** For $B\ge 8$ use (8) except that on $R\le4$, $s<r$, we replace it by
$$
 W=c\alpha\sqrt S-\frac r4\,g\,a^2,\qquad
 g=1-R/4,\qquad a=1-z^2 .
 \tag{11}
$$
This preserves matching at $z=1$ and joins (8) continuously at $R=4$. At fixed $s$ the new derivatives satisfy
$$
 \begin{aligned}
 -W_s &= z\left(\frac{\alpha}{\sqrt S}-g a\right)=:V,\\
 -W_r &=a\left[\frac1{2\alpha\sqrt S}
                +\frac14\big((2g-1)a+4g z^2\big)\right]=:a Q .
 \end{aligned} \tag{12}
$$
In particular $0\le V<1$ for $z<1$, since $\alpha\ge1-4R/B^2\ge g$ and the undeformed slope has magnitude below one. Also $Q\ge1/4$. There is no cap check to discard on the minority side of the interface.

\newpage

## 14. Cancellation at the edge

For the modified region define
$$
 \begin{aligned}
 J &=\frac{1-V}{a}
   =\frac1{\sqrt S(\sqrt S+\alpha z)}+g z,\\
 F &=\frac{1-V^2}{a}
   =\frac1S+\frac{2\alpha g z^2}{\sqrt S}-g^2 z^2 a .
 \end{aligned}
$$
The right sides extend to $z=1$, with $F=(1+V)J$ and $J\ge1/2$. In particular
$$
 P_r=\max_{0\le z\le1}\frac{Q}{J},\qquad
 (B E_r)^2=4R\int_0^1\frac{a Q^2}{F}\,dz .
 \tag{13}
$$
This removes the vanishing denominators before taking a limit. All functions on the right have uniform limits on $[0,4]\times[0,1]$ as $B\to\infty$, using the modified side at $R=4$. The values at $R=0$ are understood as limits with $z$ fixed.

These calculations also justify using (9) for Lipschitz paths in (4). The densities of time are positive and integrable, including the inverse square root near $r=c$. At fixed $x$ the shapes are continuous and piecewise absolutely continuous in $r$, with integrable derivatives through the endpoints. Since $|W_r|\le B\,dt/dr$, differences are bounded by $B$ times elapsed time, and the spatial slopes are bounded by one. On each open piece the clock has positive continuous derivative. The usual chain rule gives (4) almost everywhere. The single change of formula at $R=4$ contributes no jump to $W$.

\newpage

## 15. A certified upper coefficient

In the modified region the limits are
$$
 Q_\infty=\tfrac14(1+2g)(1+z^2),\quad J_\infty=\frac1{1+z}+gz,\quad
 F_\infty=1+g(2-g)z^2+g^2z^4 .
$$
We have $Q_\infty\le J_\infty$. Both sides are affine in $g$, so multiply the difference by $4(1+z)$ and check the endpoints. At zero it is $4-(1+z)(1+z^2)$; at one it is $1+z+z^2-3z^3$. Both are nonnegative, with equality at $z=1$. Thus $P_r\to1$ uniformly on this scale, and $(B E_r)^2$ tends to
$$
 \mathcal E(R)=
 \frac{R}{4}(3-R/2)^2
 \int_0^1\frac{(1-z^2)(1+z^2)^2}{1+g(2-g)z^2+g^2 z^4}\,dz .
$$
Subtract the **unmodified** energy clock on the same interval. Beyond $R=4$ there is no change at all. Equations (9)–(13), with $dr=dR/B^2$, yield
$$
 \begin{aligned}
 \limsup_{B\to\infty} B^3(T(B)-T_0)
 &\le C_{\rm trial}\\
 &:=\int_0^4\max(1,\sqrt{\mathcal E(R)})\,dR
             -\sqrt{512/27}.
 \end{aligned}
$$
Here the last term is $\int_0^4\sqrt{2R/3}\,dR$. This construction is only an upper bound, even if its clock is optimal for the chosen path. The shape was selected to exploit unused kinetic energy before the crossover. Section 16 certifies $C_{\rm trial}<0.265$.

\newpage

## 16. An integer check on the integral

The calculation in **bounds.py** uses $m=2048$ equal cells in $R/4$ and $n=1024$ in $z$. The prefactor $q(3-2q)^2$, $q=R/4$, has its interior turning point at $q=1/2$, a grid boundary. Its extrema on each cell are at the ends. The denominator in $\mathcal E$ is nondecreasing in both $g=1-q$ and $z$. Use the respective endpoints for upper and lower bounds. Integrate the numerator weight exactly with primitive
$$
 z+z^3/3-z^5/5-z^7/7 .
$$
It has total mass $104/105$. No regularity of a crossing of $\mathcal E=1$ is required.

For clarity, let $A_k$ be the integer numerator of a weight increment over denominator $105 n^7$. At the chosen endpoints $g=G/m$, $z=L/n$, the denominator function is $D_{GL}/(m^2n^4)$ where
$$
 D_{GL}=m^2 n^4+G(2m-G)L^2n^2+G^2 L^4 .
$$
With $S_*=10^{14}$ use the integer part of $A_k m^2 S_*/D_{GL}$, adding one for upper bounds. Summing and dividing by $105 n^3 S_*$ encloses the inner integral. Multiply by the appropriate prefactor, take square roots rounded out in units $1/S_*$ by integer square root, and impose the floor one on the clock. Use opposite rounding on the subtracted constant. This gives
$$
 \frac{67200821315093}{256000000000000}
 \le C_{\rm trial}\le
 \frac{847814696794713}{3200000000000000}<\frac{53}{200}.
$$
This finite computation is used only for the improved numerical bound. The elementary $1/2$ upper coefficient and the lower coefficient do not rely on it.

\newpage

## 17. Literature and scope

**[G]** B. Gebhard, [On the energy-constrained optimal mixing problem for one-dimensional initial configurations](https://arxiv.org/abs/2409.16886v1), [Nonlinearity (2025)](https://doi.org/10.1088/1361-6544/adffd9). Numbering here follows the preprint. See Definitions 1.1–1.2, (1.13)–(1.14), Theorems 1.3 and 1.7, Section 1.6 and Section 3.1. The energy lower bound, averaged problem without the cap, energy-optimal shape and question of smooth sharpness are due to Gebhard.

For context see Z. Lin, J.-L. Thiffeault and C. R. Doering, [Optimal stirring strategies for passive scalar mixing](https://arxiv.org/abs/1009.0834), Section 3, and B. Protas, [Extreme flows](https://arxiv.org/abs/2608.04859), Section 5.1. Molecular diffusion, as in C. J. Miles and C. R. Doering, [Diffusion-limited mixing by incompressible flows](https://arxiv.org/abs/1712.07187), changes the experiment. [PC-90014](https://openrsi.foundation/openrsi-physics/commons/p/PC-090014/) scores a discretized, diffusive protocol with an enstrophy constraint.

For discrete rearrangements see M. Zizza, [An alternative approach to the discrete Shnirelman's inequality](https://arxiv.org/abs/2407.09377), and S. Schiffer and M. Zizza, [On incompressible flows in discrete networks](https://arxiv.org/abs/2410.01576). Our elementary local argument asks for approximate color matching. It does not control the distance to a prescribed smooth diffeomorphism.

Question (2) is proposed here. We did not find its resolution in the literature checked. Recovery uses unconstrained spatial derivatives and arbitrarily small scales. No solution of a momentum equation, or uniform regularity through the terminal time, is claimed.
