import { blocks as src } from "./unit4.mjs";
import { build, P, H, RL, FG, EX, NEW } from "./theory_lib.mjs";
const r = String.raw;
export const meta = {
  noIndex: true,
  compact: true,
  eyebrow: "Unit 4 · Vector Calculus",
  title: "Differential Calculus: Unit 4, Theory Guide",
  subtitle: "Vector-valued functions, arc length, gradient, divergence and curl, tangent and normal vectors, curvature, velocity and acceleration, explained in plain words with two practice examples after each topic.",
  foot: "Adani University · Semester 1 · Dr Ankit Sharma's course",
  header: "Differential Calculus · Unit 4 · Theory",
};
export const blocks = build(src, [
  // 1 vector-valued functions
  [
    P(r`A **vector-valued function** $\vec r(t)=\langle x(t),y(t),z(t)\rangle$ takes a number $t$ (think of it as time) and gives a **point in space**. As $t$ runs, the point moves and traces a **curve**. Everything is done **component by component**: the limit of $\vec r$ is the vector of the limits, and $\vec r$ is continuous when $x,y,z$ all are.`),
    RL("Limit and continuity"),
    P(r`**Length of the curve.** Over a tiny time $dt$ the point moves a distance $|\vec r'(t)|\,dt$ (speed times time). Adding all these pieces gives $L=\int_a^b|\vec r'(t)|\,dt$. Remember: use the length of the **derivative**, not of $\vec r$ itself.`),
    RL("Length of a curve"),
    NEW({ level: "Easy", q: r`Find the length of the helix $\vec r(t)=\langle\cos t,\sin t,t\rangle$ for $0\le t\le2\pi$.`,
      steps: [r`$\vec r'=\langle-\sin t,\cos t,1\rangle$, so $|\vec r'|=\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$ (constant).`, r`$L=\displaystyle\int_0^{2\pi}\sqrt2\,dt=2\pi\sqrt2$.`],
      answer: r`$L=2\sqrt2\,\pi\approx8.89$`, formula: [r`$L=\int_a^b|\vec r'|\,dt$`] }),
    EX(2),
  ],
  // 2 arc length function
  [
    P(r`The **arc-length function** $s(t)$ is the distance travelled along the curve from the starting parameter $t=0$ up to time $t$: $s(t)=\int_0^t|\vec r'(u)|\,du$. Differentiating, $\dfrac{ds}{dt}=|\vec r'(t)|$, which says that the rate of change of distance is the **speed**. Use a dummy letter $u$ inside the integral so it does not clash with the limit $t$.`),
    RL("Arc-length function"),
    NEW({ level: "Easy", q: r`Find the arc-length function of $\vec r(t)=\langle3\cos t,\ 3\sin t,\ 4t\rangle$.`,
      steps: [r`$\vec r'=\langle-3\sin t,3\cos t,4\rangle$, $|\vec r'|=\sqrt{9+16}=5$.`, r`$s(t)=\displaystyle\int_0^t5\,du=5t$.`],
      answer: r`$s(t)=5t$`, formula: [r`$s(t)=\int_0^t|\vec r'|\,du$`] }),
    EX(8),
  ],
  // 3 derivative
  [
    P(r`The derivative $\vec r'(t)=\langle x',y',z'\rangle$ is again a vector. It is **tangent** to the curve and points in the direction of motion. Differentiate each component. The usual rules carry over, and for products you must keep the order for cross products.`),
    FG("The tangent"),
    RL("Differentiation rules"),
    NEW({ level: "Easy", q: r`For $\vec r(t)=\langle t,\ t^2,\ t^3\rangle$ find $\vec r'(1)$, $\vec r''(1)$ and the unit tangent at $t=1$.`,
      steps: [r`$\vec r'=\langle1,2t,3t^2\rangle\Rightarrow\vec r'(1)=\langle1,2,3\rangle$; $\ \vec r''=\langle0,2,6t\rangle\Rightarrow\vec r''(1)=\langle0,2,6\rangle$.`, r`$|\vec r'(1)|=\sqrt{14}$.`],
      answer: r`$\vec r'(1)=\langle1,2,3\rangle$, $\vec r''(1)=\langle0,2,6\rangle$, $\vec T(1)=\dfrac1{\sqrt{14}}\langle1,2,3\rangle$`, formula: [r`$\vec T=\vec r'/|\vec r'|$`] }),
    EX(9),
  ],
  // 4 gradient
  [
    P(r`For a function $f(x,y,z)$ the **gradient** $\nabla f=\langle f_x,f_y,f_z\rangle$ is a vector that points in the direction in which $f$ **increases fastest**. Its length $|\nabla f|$ is that fastest rate. It is always **perpendicular to the level surface** $f=\text{const}$.`),
    P(r`To find the rate of change in some other direction, take the **dot product** with a **unit** direction vector: $D_{\hat u}f=\nabla f\cdot\hat u$. If the direction is given as $\vec v$, first make it a unit vector, $\hat u=\vec v/|\vec v|$.`),
    RL("Gradient and directional derivative"),
    FG("$\\nabla f$"),
    EX(12),
    EX(13),
  ],
  // 5 tangent plane
  [
    P(r`A surface given as $F(x,y,z)=c$ has $\nabla F$ perpendicular to it. At a point $P$, that vector is the **normal** to the tangent plane. So the tangent plane through $P(x_0,y_0,z_0)$ is $F_x(x-x_0)+F_y(y-y_0)+F_z(z-z_0)=0$, with the partials evaluated at $P$. The **normal line** passes through $P$ and runs along $\nabla F$.`),
    FG("$\\nabla F(P)$"),
    RL("Tangent plane and normal line"),
    NEW({ level: "Easy", q: r`Find the tangent plane to the sphere $x^2+y^2+z^2=14$ at $(1,2,3)$.`,
      steps: [r`$F=x^2+y^2+z^2-14$, $\nabla F=\langle2x,2y,2z\rangle\to\langle2,4,6\rangle$ at $P$.`, r`$2(x-1)+4(y-2)+6(z-3)=0$, divide by $2$.`],
      answer: r`$x+2y+3z=14$; normal line $\dfrac{x-1}1=\dfrac{y-2}2=\dfrac{z-3}3$`, formula: [r`$\nabla F(P)\cdot(\vec x-\vec x_0)=0$`] }),
    EX(17),
  ],
  // 6 div and curl
  [
    P(r`A **vector field** $\vec F=P\,\mathbf i+Q\,\mathbf j+R\,\mathbf k$ gives a vector at every point (like the wind). Two quantities describe it.`),
    H("Divergence"),
    P(r`$\operatorname{div}\vec F=P_x+Q_y+R_z$ is a **number**: it measures how much the field *spreads out* from a point (a source) or *flows into* it (a sink). If $\operatorname{div}\vec F=0$ everywhere, the field is **solenoidal** (no sources or sinks).`),
    RL("Divergence and curl"),
    EX(21),
    EX(18),
    H("Curl"),
    P(r`$\operatorname{curl}\vec F=\nabla\times\vec F$ is a **vector**: it measures how much the field *spins* around a point. Compute it as the $3\times3$ determinant and mind the minus sign on the $\mathbf j$ part. If $\operatorname{curl}\vec F=\vec0$ everywhere, the field is **irrotational**. Every gradient field $\nabla f$ is irrotational.`),
    EX(23),
    EX(20),
  ],
  // 7 T and N
  [
    P(r`Two directions describe a moving point: the **unit tangent** $\vec T=\dfrac{\vec r'}{|\vec r'|}$, the direction the curve is heading, and the **unit normal** $\vec N=\dfrac{\vec T'}{|\vec T'|}$, the direction the curve is **turning towards**. They are always perpendicular. For a straight line, $\vec T$ never changes, so $\vec T'=\vec0$ and $\vec N$ does not exist.`),
    RL("Unit tangent and unit normal"),
    EX(30),
    EX(26),
  ],
  // 8 curvature
  [
    P(r`**Curvature** $\kappa$ tells how sharply a curve bends: $\kappa=0$ for a straight line, large for a tight turn. Its reciprocal $\rho=1/\kappa$ is the **radius of curvature**, the radius of the circle that best fits the curve at that point (the osculating circle). A circle of radius $R$ has $\kappa=1/R$ everywhere.`),
    FG("Osculating"),
    RL("Curvature formulas"),
    NEW({ level: "Easy", q: r`Find the curvature of the parabola $y=x^2$ at $x=1$.`,
      steps: [r`$f'=2x=2$ and $f''=2$ at $x=1$.`, r`$\kappa=\dfrac{|f''|}{(1+f'^2)^{3/2}}=\dfrac{2}{(1+4)^{3/2}}$.`],
      answer: r`$\kappa=\dfrac2{5\sqrt5}\approx0.179$, $\ \rho=\dfrac{5\sqrt5}2$`, formula: [r`$\kappa=\dfrac{|f''|}{(1+f'^2)^{3/2}}$`] }),
    EX(31),
  ],
  // 9 motion
  [
    P(r`If $\vec r(t)$ is the position of a particle at time $t$, then **velocity** is the first derivative $\vec v=\vec r'$ (it is tangent to the path), **speed** is the length $|\vec v|$ (a plain number), and **acceleration** is the second derivative $\vec a=\vec r''$. Differentiate each component twice, then substitute the time asked for.`),
    FG("Velocity"),
    RL("Motion in space"),
    EX(39),
    EX(34),
  ],
]);
