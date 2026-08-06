# KKT 条件（KKT Conditions）

## 定义（Feasible Descent Direction）

考虑问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad \mathbf{x} \in C
\end{aligned}
$$

其中 \( f \) 在集合 \( C \subseteq \mathbb{R}^n \) 上连续可微（continuously differentiable）。若向量 \( \mathbf{d} \neq \mathbf{0} \) 满足：

$$
\nabla f(\mathbf{x})^\top \mathbf{d} < 0,
$$

并且存在 \( \epsilon > 0 \)，使得对所有 \( t \in [0,\epsilon] \) 都有

$$
\mathbf{x} + t\mathbf{d} \in C,
$$

则称 \( \mathbf{d} \) 是点 \( \mathbf{x} \) 处的**可行下降方向（feasible descent direction）**。

它表示：既沿着可行域内部前进，又能使目标函数在一阶近似下下降。

## 引理（局部最优点不存在可行下降方向）

考虑问题

$$
\begin{aligned}
    (\mathbf{P}) \quad &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad \mathbf{x} \in C
\end{aligned}
$$

其中 \( f \) 在 \( C \) 上连续可微。若 \( \mathbf{x}^* \) 是 \((\mathbf{P})\) 的局部最优解（local optimal solution），则在 \( \mathbf{x}^* \) 处不存在可行下降方向。

## 引理（非线性不等式约束下的下降方向判别）

设 \( \mathbf{x}^* \) 是问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i = 1,2,\dots,m
\end{aligned}
$$

的局部极小点，其中 \( f,g_1,\dots,g_m \) 都在 \( \mathbb{R}^n \) 上连续可微。

记活跃约束集（active set）为

$$
I(\mathbf{x}^*) = \{ i : g_i(\mathbf{x}^*) = 0 \}.
$$

则不存在向量 \( \mathbf{d} \in \mathbb{R}^n \)，同时满足

$$
\nabla f(\mathbf{x}^*)^\top \mathbf{d} < 0
$$

以及

$$
\nabla g_i(\mathbf{x}^*)^\top \mathbf{d} < 0,
\quad i \in I(\mathbf{x}^*).
$$

也就是说，在局部极小点附近，不可能找到一个方向既让目标下降，又让所有活跃不等式同时朝严格可行的方向移动。

## Fritz-John 必要条件（The Fritz-John Necessary Conditions）

设 \( \mathbf{x}^* \) 是问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i = 1,2,\dots,m
\end{aligned}
$$

的局部极小点，其中 \( f,g_1,\dots,g_m \) 都在 \( \mathbb{R}^n \) 上连续可微。则存在乘子（multipliers）

$$
\lambda_0,\lambda_1,\dots,\lambda_m \geq 0,
$$

且它们不全为零（not all zeros），使得

$$
\lambda_0 \nabla f(\mathbf{x}^*)
+
\sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{x}^*)
=
\mathbf{0},
$$

以及

$$
\lambda_i g_i(\mathbf{x}^*) = 0,
\quad i=1,2,\dots,m.
$$

Fritz-John 条件（Fritz-John conditions）比 KKT 更弱，因为它允许 \( \lambda_0 = 0 \)。

## KKT 条件：带不等式与等式约束的问题

考虑问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i = 1,2,\dots,m, \\
    &\quad \quad \, h_j(\mathbf{x}) = 0, \quad j = 1,2,\dots,p
\end{aligned}
\tag{1}
$$

其中 \( f,g_1,\dots,g_m,h_1,\dots,h_p \) 都在 \( \mathbb{R}^n \) 上连续可微。

若 \( \mathbf{x}^* \) 是局部极小点，并且活跃不等式约束与等式约束的梯度

$$
\{\nabla g_i(\mathbf{x}^*), \nabla h_j(\mathbf{x}^*)\},
\quad i \in I(\mathbf{x}^*),\ j=1,\dots,p
$$

线性无关（linearly independent），则存在乘子

$$
\lambda_1,\dots,\lambda_m \geq 0, \qquad
\mu_1,\dots,\mu_p \in \mathbb{R},
$$

使得

$$
\nabla f(\mathbf{x}^*)
+
\sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{x}^*)
+
\sum_{j=1}^{p} \mu_j \nabla h_j(\mathbf{x}^*)
=
\mathbf{0},
$$

以及

$$
\lambda_i g_i(\mathbf{x}^*) = 0,
\quad i=1,2,\dots,m.
$$

这就是经典的 **KKT 条件（Karush-Kuhn-Tucker conditions）**。

## 定义（KKT 点）

对问题 (1)，若可行点 \( \mathbf{x}^* \) 存在乘子

$$
\lambda_1,\dots,\lambda_m \geq 0, \qquad
\mu_1,\dots,\mu_p \in \mathbb{R},
$$

满足

$$
\nabla f(\mathbf{x}^*)
+
\sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{x}^*)
+
\sum_{j=1}^{p} \mu_j \nabla h_j(\mathbf{x}^*)
=
\mathbf{0},
$$

以及

$$
\lambda_i g_i(\mathbf{x}^*) = 0,
\quad i=1,2,\dots,m,
$$

则称 \( \mathbf{x}^* \) 为一个**KKT 点（KKT point）**。

## 定义（Regularity）

若可行点 \( \mathbf{x}^* \) 满足

$$
\{\nabla g_i(\mathbf{x}^*), \nabla h_j(\mathbf{x}^*)
\mid i \in I(\mathbf{x}^*),\ j = 1,2,\dots,p\}
$$

线性无关，则称 \( \mathbf{x}^* \) 是**正则点（regular point）**，或者满足正则性（regularity）。

这里的正则性本质上是一类约束资格条件（constraint qualification）。

## 例子（Example）

考虑问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) = x_1 + x_2 \\
    &\text{s.t.} \quad h(\mathbf{x}) = (x_1^2 + x_2^2 - 1)^2 = 0
\end{aligned}
$$

该约束等价于单位圆

$$
x_1^2 + x_2^2 = 1,
$$

但由于把约束写成平方形式，导致在可行点上

$$
\nabla h(\mathbf{x})
=
2(x_1^2 + x_2^2 - 1)\nabla(x_1^2 + x_2^2 - 1)
=
\mathbf{0}.
$$

这会带来几个问题：

1. **梯度退化（gradient degeneration）**：可行点处约束梯度直接消失。
2. **KKT 条件失效（KKT condition failure）**：驻点条件可能退化成无意义恒等式。
3. **数值优化困难（numerical optimization challenges）**：算法可能无法获得有效更新方向。

这个例子说明：等价重写约束时，如果破坏了约束梯度结构，KKT 条件可能无法正常工作。

## 凸情形下的 KKT 条件（KKT Conditions in the Convex Case）

在凸优化中，KKT 条件总是充分的（sufficient）。

设 \( \mathbf{x}^* \) 是问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i = 1,2,\dots,m, \\
    &\quad \quad \, h_j(\mathbf{x}) = 0, \quad j = 1,2,\dots,p
\end{aligned}
\tag{2}
$$

的一个可行点，其中：

- \( f,g_1,\dots,g_m \) 是连续可微凸函数（convex functions）；
- \( h_1,\dots,h_p \) 是仿射函数（affine functions）。

若存在乘子

$$
\lambda_1,\dots,\lambda_m \geq 0, \qquad
\mu_1,\dots,\mu_p \in \mathbb{R},
$$

使得

$$
\nabla f(\mathbf{x}^*)
+
\sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{x}^*)
+
\sum_{j=1}^{p} \mu_j \nabla h_j(\mathbf{x}^*)
=
\mathbf{0},
$$

以及

$$
\lambda_i g_i(\mathbf{x}^*) = 0,
\quad i=1,2,\dots,m,
$$

则 \( \mathbf{x}^* \) 是问题 (2) 的最优解（optimal solution）。

## Slater 条件（Slater's Condition）

若问题是凸优化问题，则正则性可以用更容易验证的 **Slater 条件（Slater's condition）** 替代。

对于问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i=1,\dots,m, \\
    &\quad \quad \, h_j(\mathbf{x}) = 0, \quad j=1,\dots,p
\end{aligned}
$$

若所有 \( g_i \) 都是凸函数、所有 \( h_j \) 都是仿射函数，则 Slater 条件要求存在一个**严格可行点（strictly feasible point）** \( \mathbf{x}_0 \in \mathbb{R}^n \)，使得

$$
g_i(\mathbf{x}_0) < 0, \quad \forall i=1,\dots,m,
$$

以及

$$
h_j(\mathbf{x}_0) = 0, \quad \forall j=1,\dots,p.
$$

也就是：所有不等式严格满足，所有等式精确满足。

## 约束最小二乘（Constrained Least Squares）

考虑问题

$$
\text{(CLS)} \quad
\min \|\mathbf{A}\mathbf{x} - \mathbf{b}\|^2
\quad \text{s.t.} \quad
\|\mathbf{x}\|^2 \leq \alpha,
$$

其中 \( \mathbf{A} \in \mathbb{R}^{m \times n} \) 满列秩（full column rank），\( \mathbf{b} \in \mathbb{R}^m \)，\( \alpha > 0 \)。

该问题是凸问题，并满足 Slater 条件。其拉格朗日函数（Lagrangian）为

$$
L(\mathbf{x},\lambda)
=
\|\mathbf{A}\mathbf{x} - \mathbf{b}\|^2
+
\lambda(\|\mathbf{x}\|^2 - \alpha),
\quad \lambda \geq 0.
$$

KKT 条件为：

$$
\nabla_{\mathbf{x}}L
=
2\mathbf{A}^\top(\mathbf{A}\mathbf{x} - \mathbf{b})
+ 2\lambda \mathbf{x}
=
0,
$$

$$
\lambda(\|\mathbf{x}\|^2 - \alpha) = 0,
$$

$$
\|\mathbf{x}\|^2 \leq \alpha, \qquad \lambda \geq 0.
$$

### 情形 1：\(\lambda = 0\)

由一阶条件得到

$$
\mathbf{x}
=
\mathbf{x}_{\text{LS}}
\equiv
(\mathbf{A}^\top \mathbf{A})^{-1}\mathbf{A}^\top \mathbf{b}.
$$

当且仅当

$$
\|\mathbf{x}_{\text{LS}}\|^2 \leq \alpha
$$

时，它就是 CLS 的最优解。

### 情形 2：\(\|\mathbf{x}_{\text{LS}}\|^2 > \alpha\)

此时必有 \( \lambda > 0 \)。由互补松弛条件可知

$$
\|\mathbf{x}\|^2 = \alpha.
$$

再由一阶条件得到

$$
\mathbf{x}
=
\mathbf{x}_\lambda
\equiv
(\mathbf{A}^\top \mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{A}^\top \mathbf{b}.
$$

其中 \( \lambda > 0 \) 需要满足

$$
\|\mathbf{x}_\lambda\|^2 = \alpha,
$$

也即是方程

$$
f(\lambda)
=
\|(\mathbf{A}^\top \mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{A}^\top \mathbf{b}\|^2 - \alpha
=
0
$$

的解。

由于

$$
f(0) = \|\mathbf{x}_{\text{LS}}\|^2 - \alpha > 0,
$$

并且当 \( \lambda \to \infty \) 时 \( f(\lambda) \to -\alpha \)，且 \( f \) 严格递减（strictly decreasing），因此该方程在 \( (0,\infty) \) 上有唯一根。

### 结论

CLS 的最优解为

$$
\mathbf{x}
=
\begin{cases}
\mathbf{x}_{\text{LS}}, & \|\mathbf{x}_{\text{LS}}\|^2 \leq \alpha, \\
\mathbf{x}_\lambda, & \|\mathbf{x}_{\text{LS}}\|^2 > \alpha,
\end{cases}
$$

其中 \( \lambda \) 是上式唯一正根。

## 二阶必要条件（Second Order Necessary Optimality Conditions）

考虑问题

$$
\begin{aligned}
    &\min \quad f(\mathbf{x}) \\
    &\text{s.t.} \quad g_i(\mathbf{x}) \leq 0, \quad i = 1,2,\dots,m, \\
    &\quad \quad \, h_j(\mathbf{x}) = 0, \quad j = 1,2,\dots,p
\end{aligned}
$$

其中 \( f,g_1,\dots,g_m,h_1,\dots,h_p \) 都是二阶连续可微函数（twice continuously differentiable functions）。

设 \( \mathbf{x}^* \) 是局部极小点，且 \( \mathbf{x}^* \) 是正则点。则存在

$$
\lambda_1,\dots,\lambda_m \geq 0, \qquad
\mu_1,\dots,\mu_p \in \mathbb{R},
$$

使得

$$
\nabla_{\mathbf{x}} L(\mathbf{x}^*,\lambda,\mu) = 0,
$$

$$
\lambda_i g_i(\mathbf{x}^*) = 0, \quad i=1,2,\dots,m,
$$

并且对所有 \( \mathbf{d} \in \Lambda(\mathbf{x}^*) \)，有

$$
\mathbf{d}^\top \nabla_{\mathbf{x}\mathbf{x}}^2 L(\mathbf{x}^*,\lambda,\mu)\mathbf{d} \geq 0,
$$

其中

$$
\Lambda(\mathbf{x}^*)
\equiv
\left\{
\mathbf{d} \in \mathbb{R}^n
\mid
\nabla g_i(\mathbf{x}^*)^\top \mathbf{d} = 0,\ i \in I(\mathbf{x}^*),
\ \nabla h_j(\mathbf{x}^*)^\top \mathbf{d} = 0,\ j=1,\dots,p
\right\}.
$$

这里 \( \Lambda(\mathbf{x}^*) \) 可以看作临界切空间（critical tangent space）。

## 信赖域方法（Trust Region Methods）

### 基本思想（Core Ideas）

对于无约束优化问题

$$
\min_{\mathbf{x} \in \mathbb{R}^n} f(\mathbf{x}),
$$

信赖域方法（trust region method）的核心是：在当前点 \( \mathbf{x}_k \) 附近，用一个局部二次模型（local quadratic model）

$$
m_k(\mathbf{p})
=
f(\mathbf{x}_k)
+
\nabla f(\mathbf{x}_k)^\top \mathbf{p}
+
\frac{1}{2}\mathbf{p}^\top H_k \mathbf{p}
$$

来近似原目标函数，并限制步长 \( \mathbf{p} \) 位于**信赖域（trust region）**

$$
\|\mathbf{p}\| \leq \Delta_k
$$

内，其中 \( \Delta_k > 0 \) 是信赖域半径。

### 信赖域子问题（Trust Region Subproblem）

每一步需要求解

$$
\min_{\mathbf{p}} \quad
m_k(\mathbf{p})
=
f(\mathbf{x}_k) + \nabla f(\mathbf{x}_k)^\top \mathbf{p} + \frac{1}{2}\mathbf{p}^\top H_k \mathbf{p},
$$

$$
\text{s.t.} \quad \|\mathbf{p}\| \leq \Delta_k.
$$

这是一个带二次约束的二次优化问题。

### 方法流程（Workflow）

1. 初始化：给定初始点 \( \mathbf{x}_0 \)、初始半径 \( \Delta_0 > 0 \) 和容差 \( \epsilon > 0 \)。
2. 在当前点 \( \mathbf{x}_k \) 求解信赖域子问题，得到步长 \( \mathbf{p}_k \)。
3. 计算新点 \( \mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{p}_k \)。
4. 用比值

$$
\rho_k
=
\frac{f(\mathbf{x}_k) - f(\mathbf{x}_k + \mathbf{p}_k)}
{m_k(\mathbf{0}) - m_k(\mathbf{p}_k)}
$$

评价模型预测与真实下降的一致程度。

5. 根据 \( \rho_k \) 调整 \( \Delta_k \)：

- 若 \( \rho_k \approx 1 \)，模型较准确，半径可保持或增大；
- 若 \( \rho_k \ll 1 \)，模型不准，半径应缩小；
- 若 \( \rho_k \gg 1 \)，模型偏保守，半径可增大。

6. 当 \( \|\nabla f(\mathbf{x}_k)\| < \epsilon \) 或 \( \Delta_k \) 很小时停止。

## 信赖域子问题的 KKT 条件（KKT Conditions for the Trust Region Subproblem）

信赖域子问题（TRS）为

$$
\text{(TRS)} \quad
\min_{\mathbf{p} \in \mathbb{R}^n}
m(\mathbf{p})
=
f(\mathbf{x}_k)
+
\nabla f(\mathbf{x}_k)^\top \mathbf{p}
+
\frac{1}{2}\mathbf{p}^\top \mathbf{H}\mathbf{p},
$$

$$
\text{s.t.} \quad \|\mathbf{p}\|^2 \leq \Delta^2.
$$

向量 \( \mathbf{p}^* \) 是 TRS 的最优解，当且仅当存在 \( \lambda^* \geq 0 \)，使得：

1. **驻点条件（stationarity）**

$$
(\mathbf{H} + \lambda^* \mathbf{I})\mathbf{p}^*
=
-\nabla f(\mathbf{x}_k)
\tag{10}
$$

2. **可行性（feasibility）**

$$
\|\mathbf{p}^*\|^2 \leq \Delta^2
\tag{11}
$$

3. **互补松弛（complementary slackness）**

$$
\lambda^*(\|\mathbf{p}^*\|^2 - \Delta^2) = 0
\tag{12}
$$

4. **半正定性（positive semidefiniteness）**

$$
\mathbf{H} + \lambda^* \mathbf{I} \succeq 0
\tag{13}
$$

最后一条保证了对应的二次模型在最优点附近不会沿可行方向继续下降。

## 最小二乘（LS）：只有右端项有噪声

普通最小二乘法（least squares, LS）通常假设只有右端项 \( \mathbf{b} \) 含有噪声，即

$$
\mathbf{A}\mathbf{x} = \mathbf{b} + \mathbf{w},
$$

其中 \( \mathbf{w} \in \mathbb{R}^m \) 为噪声向量。目标是最小化噪声大小：

$$
\min_{\mathbf{w},\mathbf{x}} \|\mathbf{w}\|^2.
$$

## 总最小二乘（TLS）：\(\mathbf{A}\) 与 \(\mathbf{b}\) 都有噪声

总最小二乘（total least squares, TLS）假设系数矩阵 \( \mathbf{A} \) 和右端项 \( \mathbf{b} \) 都带有误差：

$$
(\mathbf{A} + \mathbf{E})\mathbf{x} = \mathbf{b} + \mathbf{w},
$$

其中：

- \( \mathbf{E} \in \mathbb{R}^{m \times n} \) 是 \( \mathbf{A} \) 的误差矩阵；
- \( \mathbf{w} \in \mathbb{R}^m \) 是 \( \mathbf{b} \) 的误差向量。

优化问题为

$$
\min_{\mathbf{E},\mathbf{w},\mathbf{x}} \|\mathbf{E}\|_F^2 + \|\mathbf{w}\|^2,
$$

$$
\text{s.t.} \quad
(\mathbf{A} + \mathbf{E})\mathbf{x} = \mathbf{b} + \mathbf{w}.
$$

## TLS 的新形式（The New Formulation of TLS）

固定 \( \mathbf{x} \)，考虑子问题

$$
(P_{\mathbf{x}})\quad
\min_{\mathbf{E},\mathbf{w}}
\|\mathbf{E}\|_F^2 + \|\mathbf{w}\|^2,
$$

$$
\text{s.t.} \quad
(\mathbf{A} + \mathbf{E})\mathbf{x} = \mathbf{b} + \mathbf{w}.
$$

构造拉格朗日函数

$$
L(\mathbf{E},\mathbf{w},\lambda)
=
\|\mathbf{E}\|_F^2 + \|\mathbf{w}\|^2
+
2\lambda^\top[(\mathbf{A} + \mathbf{E})\mathbf{x} - \mathbf{b} - \mathbf{w}].
$$

由 KKT 条件：

### 1. 对 \(\mathbf{E}\) 的驻点条件

$$
\nabla_{\mathbf{E}}L = 0
\quad \Longrightarrow \quad
2\mathbf{E} + 2\lambda \mathbf{x}^\top = 0
\quad \Longrightarrow \quad
\mathbf{E} = -\lambda \mathbf{x}^\top.
\tag{19}
$$

### 2. 对 \(\mathbf{w}\) 的驻点条件

$$
\nabla_{\mathbf{w}}L = 0
\quad \Longrightarrow \quad
2\mathbf{w} - 2\lambda = 0
\quad \Longrightarrow \quad
\mathbf{w} = \lambda.
\tag{20}
$$

### 3. 代回可行性条件

$$
(\mathbf{A} - \lambda \mathbf{x}^\top)\mathbf{x}
=
\mathbf{b} + \lambda.
$$

整理得

$$
\lambda(\|\mathbf{x}\|^2 + 1) = \mathbf{A}\mathbf{x} - \mathbf{b},
$$

因此

$$
\lambda
=
\frac{\mathbf{A}\mathbf{x} - \mathbf{b}}{\|\mathbf{x}\|^2 + 1}.
\tag{21}
$$

从而

$$
\mathbf{E} = -\lambda \mathbf{x}^\top, \qquad
\mathbf{w} = \lambda.
$$

将这些式子代回原目标函数：

$$
\|\mathbf{E}\|_F^2 + \|\mathbf{w}\|^2
=
\|\lambda \mathbf{x}^\top\|_F^2 + \|\lambda\|^2
=
\|\lambda\|^2(\|\mathbf{x}\|^2 + 1).
$$

再利用 \( \lambda \) 的表达式，得到

$$
\|\mathbf{E}\|_F^2 + \|\mathbf{w}\|^2
=
\frac{\|\mathbf{A}\mathbf{x} - \mathbf{b}\|^2}{\|\mathbf{x}\|^2 + 1}.
$$

于是原问题等价转化为关于 \( \mathbf{x} \) 的无约束优化问题

$$
(\text{TLS}')
\quad
\min_{\mathbf{x} \in \mathbb{R}^n}
\frac{\|\mathbf{A}\mathbf{x} - \mathbf{b}\|^2}{\|\mathbf{x}\|^2 + 1}.
$$

但它仍然是一个非凸问题（nonconvex problem），而且形式上类似于瑞利商最小化。

## 定理（TLS 与 TLS' 的等价性）

\( \mathbf{x} \) 是 \( (\text{TLS}') \) 的最优解，当且仅当

$$
(\mathbf{x},\mathbf{E},\mathbf{w})
$$

是 \( (\text{TLS}) \) 的最优解，其中

$$
\mathbf{E}
=
-\frac{(\mathbf{A}\mathbf{x} - \mathbf{b})\mathbf{x}^\top}{\|\mathbf{x}\|^2 + 1},
\qquad
\mathbf{w}
=
\frac{\mathbf{A}\mathbf{x} - \mathbf{b}}{\|\mathbf{x}\|^2 + 1}.
$$

## TLS 的齐次化与松弛（Homogenization and Relaxation of TLS）

### 引入辅助变量 \(t\)

为了处理分式目标

$$
\frac{\|\mathbf{A}\mathbf{x} - \mathbf{b}\|^2}{\|\mathbf{x}\|^2 + 1},
$$

引入辅助变量 \( t \)，将常数 1 改写为 \( t^2 \)，并附加 \( t = 1 \)：

$$
\min_{\mathbf{x} \in \mathbb{R}^n,\ t \in \mathbb{R}}
\left\{
\frac{\|\mathbf{A}\mathbf{x} - t\mathbf{b}\|^2}{\|\mathbf{x}\|^2 + t^2}
:
t = 1
\right\}.
$$

这样问题就被齐次化（homogenized）了。

### 齐次形式（Homogeneous Form）

定义新变量

$$
\mathbf{y}
=
\begin{pmatrix}
\mathbf{x} \\
t
\end{pmatrix}
\in \mathbb{R}^{n+1},
$$

则问题可写成

$$
f^*
=
\min_{\mathbf{y} \in \mathbb{R}^{n+1}}
\left\{
\frac{\mathbf{y}^\top \mathbf{B}\mathbf{y}}{\|\mathbf{y}\|^2}
:
y_{n+1} = 1
\right\},
\tag{22}
$$

其中

$$
\mathbf{B}
=
\begin{pmatrix}
\mathbf{A}^\top \mathbf{A} & -\mathbf{A}^\top \mathbf{b} \\
-\mathbf{b}^\top \mathbf{A} & \|\mathbf{b}\|^2
\end{pmatrix}.
$$

于是目标函数就变成了一个二次型与范数平方之比。

### 去掉 \(y_{n+1}=1\) 的松弛

进一步考虑松弛问题

$$
g^*
=
\min_{\mathbf{y} \in \mathbb{R}^{n+1}}
\left\{
\frac{\mathbf{y}^\top \mathbf{B}\mathbf{y}}{\|\mathbf{y}\|^2}
:
\mathbf{y} \neq \mathbf{0}
\right\}.
\tag{23}
$$

这时只要求 \( \mathbf{y} \neq \mathbf{0} \)，而不再要求 \( y_{n+1} = 1 \)。

松弛后的好处有两点：

1. 不依赖具体坐标归一化约束，形式更一般。
2. 问题直接退化为求矩阵 \( \mathbf{B} \) 的最小特征值及其对应特征向量。

## 引理（从松弛解恢复原问题解）

若松弛问题 (23) 的最优解 \( \mathbf{y}^* \) 满足

$$
y_{n+1}^* \neq 0,
$$

则归一化

$$
\tilde{\mathbf{y}}
=
\frac{\mathbf{y}^*}{y_{n+1}^*}
$$

后得到的新向量满足：

1. 

$$
\frac{\tilde{\mathbf{y}}^\top \mathbf{B}\tilde{\mathbf{y}}}{\|\tilde{\mathbf{y}}\|^2}
=
g^*,
$$

即目标值不变；

2.

$$
\tilde{y}_{n+1} = 1,
$$

即它满足原问题 (22) 的约束。

因此 \( \tilde{\mathbf{y}} \) 就是原齐次化问题的最优解。
