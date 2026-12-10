import { blocks as src } from "./unit2.mjs";
import { build, P, H, RL, FG, EX, NEW } from "./theory_lib.mjs";
const r = String.raw;
export const meta = {
  noIndex: true,
  compact: true,
  eyebrow: "Unit 2 · Functions of Several Variables",
  title: "Differential Calculus: Unit 2, Theory Guide",
  subtitle: "Limits and continuity in two variables, partial derivatives, chain rule, extrema, Lagrange multipliers, tangent planes, Jacobians and errors, explained in plain words with two practice examples after each topic.",
  foot: "Adani University · Semester 1 · Dr Ankit Sharma's course",
  header: "Differential Calculus · Unit 2 · Theory",
};
export const blocks = build(src, [
  // 1 limits and continuity
  [
    P(r`A function of two variables $f(x,y)$ gives one output for each **point** $(x,y)$ of the plane. Its **domain** is the set of points where the formula makes sense: no zero denominators, no negative numbers under even roots, positive numbers inside logs. The domain is usually a region of the plane, such as the inside of a circle or the area above a parabola.`),
    H("Limit in two variables"),
    P(r`On a line you can approach a point from only two sides. In the plane there are **infinitely many paths** to $(a,b)$: straight lines, parabolas, curves. The limit exists only if **every path gives the same value**. So there are two jobs: *finding* a limit (substitute, simplify, or use polar form) and *disproving* one (find two paths with different answers).`),
    RL("Limit tests"),
    EX(1),
    EX(4),
    H("Continuity in two variables"),
    P(r`The idea is the same as in one variable: no breaks. $f$ is continuous at $(a,b)$ when the value exists, the limit exists, and they are equal. Polynomials, $\sin$, $\cos$, $e^{x+y}$ and sums, products and compositions of them are continuous everywhere. A fraction is continuous wherever its denominator is not zero. For a function defined separately at the origin, you must test the limit at the origin yourself.`),
    RL("Continuity at a point"),
    EX(7),
    EX(9),
  ],
  // 2 partial differentiation
  [
    P(r`A **partial derivative** measures how fast $f$ changes when you move in **one** direction only. To find $f_x$, differentiate with respect to $x$ and treat $y$ as a **constant**. To find $f_y$, do the opposite. So $\frac{\partial}{\partial x}(3x^2y)=6xy$, because $3y$ is just a number sitting next to $x^2$.`),
    P(r`Differentiating again gives second-order partials: $f_{xx},\ f_{yy}$ and the mixed ones $f_{xy},\ f_{yx}$. For all the functions in this course the mixed ones are **equal**, $f_{xy}=f_{yx}$, so you can differentiate in either order.`),
    RL("Partial derivatives"),
    EX(10),
    EX(12),
  ],
  // 3 chain rule
  [
    P(r`If $z$ depends on $x$ and $y$, and $x,y$ themselves depend on $t$, then $z$ depends on $t$ through two routes. Draw a **tree**: $z$ at the top, branches to $x$ and $y$, each branch ending at $t$. Along each route, **multiply** the derivatives; then **add** the routes. When $x,y$ depend on two letters $u,v$, write one such sum for $\frac{\partial z}{\partial u}$ and another for $\frac{\partial z}{\partial v}$.`),
    RL("Chain rule"),
    EX(16),
    EX(20),
  ],
  // 4 total differential
  [
    P(r`The **total differential** $dz=f_x\,dx+f_y\,dy$ tells you how much $z$ changes when $x$ and $y$ change by tiny amounts $dx$, $dy$. Each term is "slope in that direction $\times$ small step in that direction". For small steps, $dz$ is a very good estimate of the true change $\Delta z$, which makes it useful for **approximations**.`),
    RL("Total differential"),
    EX(22),
    EX(23),
  ],
  // 5 implicit
  [
    P(r`Sometimes $y$ is hidden in an equation like $x^3+y^3=6xy$ and cannot be solved for. Move everything to one side, $F(x,y)=0$, and use the formula $\dfrac{dy}{dx}=-\dfrac{F_x}{F_y}$. With three variables, $F(x,y,z)=0$ gives $\dfrac{\partial z}{\partial x}=-\dfrac{F_x}{F_z}$. This is just the chain rule applied to $F=0$.`),
    RL("Implicit differentiation"),
    NEW({ level: "Easy", q: r`If $x^2+y^2=25$, find $\dfrac{dy}{dx}$ and its value at $(3,4)$.`,
      steps: [r`Let $F=x^2+y^2-25$. Then $F_x=2x$, $F_y=2y$.`, r`$\dfrac{dy}{dx}=-\dfrac{F_x}{F_y}=-\dfrac xy$. At $(3,4)$ this is $-\dfrac34$.`],
      answer: r`$\dfrac{dy}{dx}=-\dfrac xy$, and at $(3,4)$ it equals $-\dfrac34$.`, formula: [r`$\dfrac{dy}{dx}=-\dfrac{F_x}{F_y}$`] }),
    EX(25),
  ],
  // 6 Euler
  [
    P(r`A function is **homogeneous** of degree $n$ when every term has the same total degree $n$. Test: replace $x\to tx$, $y\to ty$; if the result is $t^n$ times the original, it is homogeneous. For example $x^3+y^3$ has degree $3$, and $\dfrac{x}{y}$ has degree $0$.`),
    RL("Homogeneous function"),
    P(r`**Euler's theorem** is a shortcut: for such a function, $x\,U_x+y\,U_y=n\,U$. So instead of differentiating, you only need to find the degree $n$. If $U$ is not itself homogeneous but some function $f(U)$ is, use the **modified** version.`),
    RL("Euler's theorem"),
    RL("Modified Euler theorem"),
    EX(28),
    EX(29),
  ],
  // 7 maxima minima
  [
    P(r`A **local maximum** is a hilltop, a **local minimum** is the bottom of a bowl, and a **saddle point** is like a mountain pass: it goes up in one direction and down in another. At all of these the surface is flat, so $f_x=0$ and $f_y=0$. These points are called **critical points**.`),
    P(r`To tell them apart, use the second-derivative test at each critical point. Write $r=f_{xx}$, $s=f_{xy}$, $t=f_{yy}$ and $D=rt-s^2$.`),
    RL("Working rule"),
    FG("Saddle"),
    EX(36),
    EX(37),
  ],
  // 8 Lagrange
  [
    P(r`Sometimes you must find the largest or smallest value of $f$ **while staying on a curve or surface** $g=\text{const}$. At the best point, the level curve of $f$ just touches the constraint, so the two gradients point the same way: $\nabla f=\lambda\nabla g$. The number $\lambda$ is called the **Lagrange multiplier**. Solve these equations together with the constraint itself.`),
    RL("Lagrange method"),
    EX(43),
    EX(45),
  ],
  // 9 tangent plane
  [
    P(r`For a surface $F(x,y,z)=c$, the gradient $\nabla F$ at a point $P$ is **perpendicular to the surface** there. So it is the *normal vector* of the tangent plane. The tangent plane is all points $(x,y,z)$ with $\nabla F\cdot(x-x_0,\,y-y_0,\,z-z_0)=0$, and the normal line goes through $P$ in the direction $\nabla F$.`),
    RL("Plane and line"),
    FG("Tangent plane"),
    EX(50),
    EX(51),
  ],
  // 10 Jacobian
  [
    P(r`When we change variables from $(u,v)$ to $(x,y)$, small areas get stretched or shrunk. The **Jacobian** $J=\dfrac{\partial(x,y)}{\partial(u,v)}$ is the determinant of the four partial derivatives and measures that stretch factor. If $J=0$ for all points, the new variables are **not independent** (functionally dependent): one is a function of the other.`),
    RL("Jacobian"),
    EX(55),
    EX(57),
  ],
  // 11 errors
  [
    P(r`If a measured quantity has a small error, the computed answer inherits an error. Treat the errors $dx$, $dy$ as the small steps in the total differential. The **absolute error** is $df$, the **relative error** is $\dfrac{df}{f}$, and the **percentage error** is $\dfrac{df}{f}\times100$. For the *maximum* possible error add the absolute sizes of the terms.`),
    RL("Error estimates"),
    EX(59),
    EX(60),
  ],
]);
