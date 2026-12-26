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

## 使用

解压后在工程根目录运行：

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build/revised "数学-GPT再编.tex"
```

也可在 TeXstudio / VS Code LaTeX Workshop 中以 XeLaTeX 打开 `数学-GPT再编.tex`。原稿依赖 CTeX、TikZ、PGFPlots、其他导言区宏包以及字体 Segoe UI Symbol。需安装完整 TeX 运行环境并保证所用字体可见。Windows 可使用 TeX Live/MiKTeX。切换第三方字体应另做排版修订，不在本阶段悄悄替换。

### 验证结论

日常使用 `python -X utf8 scripts/review_book.py` 检查现行稿。`scripts/verify_source.py` 仅用于对照首次拆分记录，现行正文的修订会使逐字节检查报告差异。首次通过的结果保存在 `audit/split-validation.json`。

现行 PDF 用 Windows 下的 TeX Live 2026 构建。验收结果及当前待办见[编纂工作台](docs/编纂工作台.md)。
