# Choosing an optimal measurement for binary quantum state discrimination

Zirun Nie · Qiuzhen College, Tsinghua University · 8 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/helstrom-measurement-computability/) · [LaTeX source](paper.tex)

## Computing optimal quantum state discrimination measurements

Can a computer find an optimal measurement to distinguish two quantum states?

For two equally likely states on a separable infinite-dimensional Hilbert space, given with trace-norm accuracy, the best success probability is computable. Selecting the statistics of an arbitrary optimal effect has the Weihrauch degree of weak Kőnig’s lemma (WKL). Selecting its action on vectors, or even the statistics of an optimal projective measurement, has the strictly higher degree lim. These bounds hold for commuting pairs. Supplying a common diagonalizing basis reduces all four selection tasks to WKL. The strong lower bound also holds for small relative perturbations of a fixed faithful Gibbs state with unchanged diagonal. For instruments returning postmeasurement states, the cost is WKL for an arbitrary optimal instrument and lim for a Lüders instrument.

This paper poses the uniform selection question. The classical binary discrimination problem and optimal-value formula are due to Holevo and Helstrom. The paper builds on computable representations of quantum states and operators, effective spectral theory and the Weihrauch analysis of weak and strong choice. Its lower bounds cover every permitted action on the kernel of the state difference. [Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.3.pdf) · [Neumann, Pape and Streicher](https://lmcs.episciences.org/4598) · [Brattka and Dillhage](https://www.jucs.org/jucs_11_12/computability_of_the_spectrum.html) · [Neumann on weak and strong names](https://arxiv.org/abs/1506.05127).

## 量子态最优区分测量的计算

怎样计算区分两个量子态的最优测量？算出最佳成功率和给出最优测量一样难吗？

两个等概率出现的无限维量子态以迹范数精度给定时，最佳判别成功率可计算。要给出一个最优测量在任意探针上的输出概率，恰需弱柯尼希引理的选择能力。要算出同一测量的效应算子对向量的作用，或要求测量本身是正交投影，则恰需更强的极限运算。即使两态对易，这个差别仍然存在。额外给出一个共同对角化基，就能在较低一级构造最优投影。文中还刻画了不同测量仪器给出测后态的难度。

## Verification

The proofs appear in the paper. The Python standard-library script checks 4,847 finite cases with exact rational arithmetic, including the moving-column decoder, the prescribed Gibbs diagonal and reconstruction from Lüders outputs. Version 1.0 has no Lean formalization. Run `python verify.py`. [Verification script](verify.py) · [Recorded output](verification.txt).

PDF SHA-256 `aaa19c701a905bcd1902d87750aab1a72eccf44319cc7b21fd1bf8d30d338bee`.

## Acknowledgment

I requested an independent research problem whose proof and source could be reused. Astra, an AI assistant from OpenAI, formulated this selection problem, developed the reductions, checked the mathematical literature and finite instances, and wrote the manuscript. The model belonged to the GPT-6 family.

## Citation

Zirun Nie. Choosing an optimal measurement for binary quantum state discrimination. Preprint, version 1.0, 8 December 2026. https://ghoulrabbit.github.io/helstrom-measurement-computability/
