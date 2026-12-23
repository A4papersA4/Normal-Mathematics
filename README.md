# 数学思维重构 · LaTeX 编纂工程

## 当前状态：P0 / 原稿无损模块化

已完成统一编纂规范、29章迁移蓝图、原16章及附录拆分。尚未修改正文、删除幽默语言、重绘插图，也未切换到新版29章目录。原稿内已知数学问题依然存在。

| 文件 | 用途 |
|---|---|
| main.tex | 当前可编译入口（原稿内容顺序） |
| AGENTS.md | 长期编纂与协作规范 |
| docs/目标目录.md | 29章目标蓝图 |
| docs/迁移计划.md | 原稿到目标的迁移映射、执行顺序与验收 |
| config/ | 原稿导言区、标题目录内容 |
| chapters/legacy/ | 当前有效的16个章节文件（第3章保留原嵌入的附章） |
| appendices/legacy/ | 原附录A/B，尚未融合 |
| source/数学.tex | 原稿只读快照 |
| audit/ | 来源映射、基线测试、编译尝试记录 |
| scripts/verify_source.py | 无损拆分验证 |
| figures/ tables/ references/ | 后续新增图表、资料目录（本次不移动原内嵌图） |

## 使用

解压后在工程根目录运行：

```sh
python3 scripts/verify_source.py
mkdir -p build
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

也可在 TeXstudio / VS Code LaTeX Workshop 中以 XeLaTeX 打开 `main.tex`。原稿依赖 CTeX、TikZ、PGFPlots、其他导言区宏包以及字体 Segoe UI Symbol。需安装完整 TeX 运行环境并保证所用字体可见。Windows 可使用 TeX Live/MiKTeX。切换第三方字体应另做排版修订，不在本阶段悄悄替换。

### 验证结论

基线测试通过：20 个拆分文件经过 main.tex 内联重建后与原文件逐字节一致，源文件 873322 字节、17369 行、16 正式章、3 非编号章（1 附章+2 附录）、164 图环境、608 标签；无重复标签，静态扫描 ref/secref/chapref 字面目标无缺失。此测试不是数学正确性或 PDF 排版验证。

环境中 XeLaTeX 命令存在但缺少 xelatex.fmt，编译未能启动，原始格式及实际 PDF 输出未得到验证。见 audit/build-attempt.txt。

## 下一阶段

先建立目标章迁移清单和标签映射，再迁移原稿一小批知识点；在该批验收后逐步替换活动入口，保留旧基线供比对。不要直接把 29 章空骨架当作完成版本。详见迁移计划。
