<<<<<<< HEAD
# 普通数学 / Normal Mathematics

## 当前状态

当前按现行章节与附录编译，持续开展内容扩充和系统审校。按任务定位上下文、运行增量检查及查阅近期进度，请从[编纂工作台](docs/编纂工作台.md)开始。

| 文件 | 用途 |
|---|---|
| 数学-GPT再编.tex | 当前编译入口（原稿内容顺序） |
| AGENTS.md | 长期编纂与协作规范 |
| docs/目标目录.md | 29章目标蓝图 |
| docs/迁移计划.md | 原稿到目标的迁移映射、执行顺序与验收 |
| config/ | 现行导言区、标题目录内容 |
| chapters/legacy/ | 当前有效的16个章节文件（第3章保留原嵌入的附章） |
| chapters/17-general-topology.tex、18-measure-integration.tex、19-partial-differential-equations.tex | 已接入整书的一般拓扑、测度与勒贝格积分、偏微分方程 |
| appendices/legacy/ | 原附录A/B，尚未融合 |
| source/数学.tex | 原稿只读快照 |
| audit/ | 来源映射、基线测试、编译尝试记录 |
| scripts/verify_source.py | 无损拆分验证 |
| scripts/review_book.py | 活跃入口静态检查、主题定位和增量索引 |
| figures/ tables/ references/ | 图表资产与已核验文献登记 |
=======
\<div align="center">

# Normal Mathematics

### NM · 数学通典

**An Open Compendium of Mathematics**
>>>>>>> 6bffe354f53e7a8f6b48ddcf1b60332c11d8b12a

*From Fundamentals to Modern Mathematics*

从初等数学到现代数学的综合参考手册

<<<<<<< HEAD
```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build/revised "数学-GPT再编.tex"
```

也可在 TeXstudio / VS Code LaTeX Workshop 中以 XeLaTeX 打开 `数学-GPT再编.tex`。原稿依赖 CTeX、TikZ、PGFPlots、其他导言区宏包以及字体 Segoe UI Symbol。需安装完整 TeX 运行环境并保证所用字体可见。Windows 可使用 TeX Live/MiKTeX。切换第三方字体应另做排版修订，不在本阶段悄悄替换。
=======

>>>>>>> 6bffe354f53e7a8f6b48ddcf1b60332c11d8b12a

\

<<<<<<< HEAD
日常使用 `python -X utf8 scripts/review_book.py` 检查现行稿。`scripts/verify_source.py` 仅用于对照首次拆分记录，现行正文的修订会使逐字节检查报告差异。首次通过的结果保存在 `audit/split-validation.json`。

现行 PDF 用 Windows 下的 TeX Live 2026 构建。验收结果及当前待办见[编纂工作台](docs/编纂工作台.md)。
=======

**Understand Mathematics, Beyond Formulas.**

让数学不仅可以查阅，更可以理解。

\</div>

---

## 关于本项目 · About

Normal Mathematics（简称 NM）是一项长期、开放的数学知识编纂工程，旨在建立一套兼具学术严谨性、知识系统性、阅读友好性与实际应用价值的综合数学参考体系。

本项目借鉴传统数学手册的知识组织方式，同时引入更加完整的理论解释、公式推导、数学图解和跨学科应用，使数学知识不仅能够被快速检索，也能够被系统地理解。

NM 不以单纯罗列公式为目标，而是尝试回答公式从何而来、定理为何成立、数学结构如何形成，以及这些知识如何应用于科学、工程与现代技术。

Normal Mathematics is an open mathematical compendium that combines the systematic organization of traditional mathematical handbooks with detailed explanations, rigorous derivations, precise illustrations, and practical applications.

The project aims to make mathematical knowledge both accessible and intellectually rigorous, providing readers with a coherent reference across elementary, advanced, and applied mathematics.

## 编纂理念 · Editorial Philosophy

- **严谨性 · Rigor**

  尊重数学定义、公理、定理及其成立条件，避免不准确或具有误导性的简化。

- **系统性 · Systematic Organization**

  按照数学学科及其内在逻辑组织知识，建立完整的交叉引用体系。

- **可读性 · Readability**

  在保证数学严谨性的基础上，降低理解门槛，完善必要的注释、解释与推导。

- **直观性 · Visualization**

  通过精确的数学插图、函数图像、几何构造和科学可视化辅助理解。

- **实用性 · Applicability**

  关注数学在自然科学、计算机科学、密码学和工程技术中的实际应用。

- **开放性 · Openness**

  通过公开版本管理、社区反馈与持续审校推动书稿不断完善。

## 知识体系 · Contents

| Chapter | 中文章节        | English                                        |
| ------- | ----------- | ---------------------------------------------- |
| 01      | 数与数系        | Numbers and Number Systems                     |
| 02      | 初等代数        | Elementary Algebra                             |
| 03      | 函数          | Functions                                      |
| 04      | 三角学         | Trigonometry                                   |
| 05      | 初等几何        | Elementary Geometry                            |
| 06      | 向量代数        | Vector Algebra                                 |
| 07      | 解析几何        | Analytic Geometry                              |
| 08      | 线性代数        | Linear Algebra                                 |
| 09      | 代数、离散数学与密码学 | Algebra, Discrete Mathematics and Cryptography |
| 10      | 数列与极限       | Sequences and Limits                           |
| 11      | 微分学         | Differential Calculus                          |
| 12      | 积分学         | Integral Calculus                              |
| 13      | 无穷级数        | Infinite Series                                |
| 14      | 微分几何        | Differential Geometry                          |
| 15      | 向量分析与场论     | Vector Calculus and Field Theory               |
| 16      | 常微分方程       | Ordinary Differential Equations                |
| 17      | 偏微分方程       | Partial Differential Equations                 |
| 18      | 变分法         | Calculus of Variations                         |
| 19      | 复变函数        | Complex Analysis                               |
| 20      | 特殊函数        | Special Functions                              |
| 21      | 积分变换与离散变换   | Integral and Discrete Transforms               |
| 22      | 积分方程        | Integral Equations                             |
| 23      | 实分析与测度论     | Real Analysis and Measure Theory               |
| 24      | 泛函分析        | Functional Analysis                            |
| 25      | 概率论         | Probability Theory                             |
| 26      | 数理统计        | Mathematical Statistics                        |
| 27      | 随机过程        | Stochastic Processes                           |
| 28      | 数值计算        | Numerical Analysis                             |
| 29      | 数学优化        | Mathematical Optimization                      |

以上为当前规划目录，并非全部已经完成的正文内容。知识体系将根据后续编纂与审校结果持续完善。

## 适用读者 · Intended Audience

- 希望系统学习数学的高中学生。
- 需要学习或查阅高等数学知识的大学生。
- 对数学、自然科学和计算机科学感兴趣的自学者。
- 需要数学理论与计算方法作为参考的工程技术人员。
- 希望参与开放教育资源建设的贡献者。

## 项目进度 · Development Roadmap

- [x] 原始书稿建立
- [x] 数学知识体系重新规划
- [x] 统一编纂规范制定
- [x] LaTeX 工程模块化
- [ ] 建立稳定的自动化编译环境
- [ ] 原有数学内容迁移与审校
- [ ] 基础数学内容补全
- [ ] 高等数学与应用数学扩充
- [ ] 数学插图审校与重绘
- [ ] 参考文献与索引体系完善
- [ ] 社区审校与反馈机制建立
- [ ] 第一版完整书稿发布

## 获取书籍 · Downloads

本项目目前处于持续编纂阶段。

通过编译验收的阶段性书稿将在 GitHub Releases 中发布，计划提供以下文件：

- PDF 阅读版本
- 完整 LaTeX 源码工程
- 单文件 LaTeX 版本
- 版本更新记录
- 已知勘误记录

## 技术实现 · Technical Implementation

本项目主要采用以下技术进行编纂与排版：

- LaTeX
- XeLaTeX
- TikZ
- PGFPlots
- Python
- Git

后续计划引入 GitHub Actions，实现自动化编译、源码完整性检查及版本发布。

## 参与贡献 · Contributing

数学知识的整理与传播是一项需要长期积累和持续审校的工作。

我们欢迎来自不同学科背景的贡献者参与本项目，包括但不限于：

- 数学定义、公式及定理的审校。
- 数学证明与推导过程的完善。
- 缺失知识内容的补充。
- 数学插图的绘制与修正。
- 参考文献的补充与核验。
- 文字表达与可读性的改进。
- LaTeX 排版及工程维护。

读者可以通过 Issues 提交勘误、建议或讨论，也可以通过 Pull Requests 提交具体修改。

## 人工智能辅助编纂 · AI-Assisted Compilation

本项目采用人工编纂与人工智能辅助相结合的工作方式。

人工智能主要用于知识结构整理、初稿生成、数学解释辅助、LaTeX 工程维护及内容审校辅助。

项目的编纂方向、知识范围、内容取舍及最终发布由项目维护者负责。

AI 生成的内容不直接视为已经通过数学验证的学术成果。项目将持续建立独立审校、来源核验和公开勘误机制。

## 版权与许可 · Copyright and License

本项目的正式内容许可协议尚待确定。

在正式许可协议发布之前，仓库公开不代表所有内容均已获得自由复制、修改或商业使用的授权。

第三方资料及引用内容的权利归其相应权利人所有。

## 致谢 · Acknowledgements

感谢所有致力于数学研究、数学教育与开放知识传播的人们，以及未来参与本项目编纂、审校和维护的贡献者。

---

\<div align="center">

### Normal Mathematics

**Rigor · Clarity · Accessibility**

严谨 · 清晰 · 易于理解

*Mathematics is not merely a collection of formulas, but a coherent system of knowledge.*

\</div>
>>>>>>> 6bffe354f53e7a8f6b48ddcf1b60332c11d8b12a
