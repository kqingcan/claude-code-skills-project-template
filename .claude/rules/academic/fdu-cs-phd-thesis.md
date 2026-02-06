---
name: fdu-cs-phd-thesis
description: 复旦大学计算机博士学位论文 LaTeX 写作技能。基于 fduthesis 模板，遵循复旦大学研究生院论文规范，专为计算机科学与技术专业博士论文撰写优化，包含完整的工作流、格式规范和常见问题解决方案。
triggers:
  - fduthesis
  - 复旦
  - 博士论文
  - 博士学位论文
  - 计算机博士
  - PhD thesis
  - dissertation
  - 毕业论文
  - 学位论文
---

# 复旦大学计算机博士论文 LaTeX 写作 (FDU CS PhD Thesis)

> 基于 fduthesis 模板的计算机博士学位论文端到端写作指南

## 概述

本技能专为复旦大学计算机科学与技术专业博士学位论文撰写设计，核心特点：
- **模板规范**：完全基于 fduthesis 官方模板
- **学科适配**：针对计算机领域论文特点优化
- **质量内置**：内置格式检查和常见错误修复
- **工作流驱动**：分阶段执行，确保论文质量

## 适用场景

### ✅ 适用
- 复旦大学计算机科学与技术博士学位论文
- 复旦大学计算机相关专业（软件工程、网络空间安全等）博士论文
- 需要使用 fduthesis 模板的学术论文
- 学术学位和专业学位博士论文

### ❌ 不适用
- 硕士学位论文（需调整 `type` 选项）
- 本科毕业论文（需调整 `type` 选项）
- 非 LaTeX 格式文档
- 其他学校的学位论文

---

## fduthesis 模板基础

### 环境要求

```latex
% 编译引擎：XeLaTeX 或 LuaLaTeX（推荐 XeLaTeX）
% 编码：UTF-8
% TeX 发行版：TeX Live 2020+ 或 MiKTeX
```

### 安装方式

```bash
# TeX Live 用户
tlmgr install fduthesis

# 或从 GitHub 获取最新版
git clone https://github.com/stone-zeng/fduthesis.git
```

### 基本文档结构

```latex
% !TeX program  = XeLaTeX
% !TeX encoding = UTF-8

\documentclass[type=doctor]{fduthesis}

\fdusetup{
  style = {
    font = times,
    cjk-font = fandol,
    font-size = -4,
    fullwidth-stop = catcode,
    bib-backend = bibtex,
    bib-style = numerical,
    bib-resource = {references.bib},
  },
  info = {
    title = {论文中文标题},
    title* = {English Title of the Thesis},
    author = {作者姓名},
    author* = {Author Name},
    supervisor = {导师姓名\quad 教授},
    major = {计算机科学与技术},
    degree = academic,
    department = {计算机科学技术学院},
    student-id = {21110000000},
    date = {2025 年 6 月},
    keywords = {关键词1, 关键词2, 关键词3},
    keywords* = {keyword1, keyword2, keyword3},
    clc = {TP391},
  }
}

\begin{document}

\frontmatter
\tableofcontents
\begin{abstract}
  中文摘要内容...
\end{abstract}
\begin{abstract*}
  English abstract content...
\end{abstract*}

\mainmatter
\chapter{绑定}
% 正文内容...

\backmatter
\printbibliography

\begin{acknowledgements}
  致谢内容...
\end{acknowledgements}

\end{document}
```

---

## 核心配置详解

### 文档类选项

| 选项 | 说明 | 可选值 |
|------|------|--------|
| `type` | 论文类型 | `doctor`（博士）, `master`（硕士）, `bachelor`（本科） |
| `oneside/twoside` | 单双面打印 | 默认 `twoside` |
| `draft` | 草稿模式 | `true/false` |

### 样式设置 (style)

```latex
\fdusetup{
  style = {
    % 西文字体：times, times*, libertinus, palatino, lm, garamond, none
    font = times,
    
    % 中文字体：fandol, windows, mac, adobe, founder, sourcehan, none
    cjk-font = fandol,
    
    % 基础字号：-4（小四）或 5（五号）
    font-size = -4,
    
    % 句号形状：false, catcode, mapping
    fullwidth-stop = catcode,
    
    % 脚注样式
    footnote-style = pifont,
    
    % 超链接样式：border, color, none
    hyperlink = color,
    hyperlink-color = default,
    
    % 参考文献后端：bibtex, biblatex
    bib-backend = bibtex,
    bib-style = numerical,
    bib-resource = {references.bib},
    
    % 封面设置
    auto-make-cover = true,
    logo = {fudan-name.pdf},
    logo-size = {0.5\textwidth},
  }
}
```

### 论文信息 (info)

```latex
\fdusetup{
  info = {
    % 学位类型：academic（学术学位）, professional（专业学位）
    degree = academic,
    
    % 论文标题（支持 \\ 换行）
    title = {基于深度学习的\\自然语言处理研究},
    title* = {Research on Natural Language Processing\\Based on Deep Learning},
    
    % 作者信息
    author = {张三},
    author* = {San Zhang},
    
    % 导师信息
    supervisor = {李四\quad 教授},
    
    % 指导小组成员（可选）
    instructors = {王五\quad 教授, 赵六\quad 副教授},
    
    % 院系和专业
    department = {计算机科学技术学院},
    major = {计算机科学与技术},
    
    % 学号
    student-id = {21110000000},
    
    % 日期
    date = {2025 年 6 月},
    
    % 关键词
    keywords = {深度学习, 自然语言处理, 神经网络},
    keywords* = {deep learning, natural language processing, neural network},
    
    % 中图分类号
    clc = {TP391.1},
    
    % 密级（可选）：none, i（秘密）, ii（机密）, iii（绝密）
    secret-level = none,
    % secret-year = {五年},
  }
}
```

---

## 计算机博士论文结构规范

### 标准章节结构

```
论文结构
├── 封面（自动生成）
├── 指导小组成员名单（封二，自动生成）
├── 目录
├── 中文摘要
├── 英文摘要
├── 符号表（可选）
├── 第一章 绑定
│   ├── 1.1 研究背景
│   ├── 1.2 研究现状
│   ├── 1.3 研究内容与贡献
│   └── 1.4 论文组织结构
├── 第二章 相关工作
├── 第三章 方法/模型/系统（核心章节1）
├── 第四章 方法/模型/系统（核心章节2）
├── 第五章 实验与分析
├── 第六章 总结与展望
│   ├── 6.1 工作总结
│   └── 6.2 未来展望
├── 参考文献
├── 致谢
└── 声明页（封三，自动生成）
```

### 章节字数参考

| 章节 | 建议字数 | 说明 |
|------|----------|------|
| 绪论 | 8000-12000 | 包含详尽的研究现状综述 |
| 相关工作 | 6000-10000 | 技术背景和相关研究 |
| 核心章节 | 各 10000-15000 | 2-3 个核心贡献章节 |
| 实验与分析 | 8000-12000 | 充分的实验验证 |
| 总结与展望 | 3000-5000 | 工作总结和未来方向 |
| **全文总计** | **80000-120000** | 不含参考文献 |

---

## 常用环境与命令

### 数学环境

```latex
% 定理类环境（已预定义）
\begin{theorem}
  这是一个定理。
\end{theorem}

\begin{lemma}
  这是一个引理。
\end{lemma}

\begin{definition}
  这是一个定义。
\end{definition}

\begin{proof}
  证明过程...
\end{proof}

% 自定义定理环境
\newtheorem{assumption}{假设}
\newtheorem{property}{性质}
```

### 算法环境

```latex
\usepackage{algorithm}
\usepackage{algorithmic}
% 或使用 algorithm2e
\usepackage[ruled,vlined,linesnumbered]{algorithm2e}

\begin{algorithm}[htbp]
  \caption{算法名称}
  \label{alg:example}
  \begin{algorithmic}[1]
    \REQUIRE 输入参数
    \ENSURE 输出结果
    \STATE 初始化
    \FOR{$i = 1$ \TO $n$}
      \STATE 执行操作
    \ENDFOR
    \RETURN 结果
  \end{algorithmic}
\end{algorithm}
```

### 代码环境

```latex
\usepackage{listings}

\lstset{
  language=Python,
  basicstyle=\small\ttfamily,
  keywordstyle=\color{blue},
  commentstyle=\color{gray},
  numbers=left,
  numberstyle=\tiny,
  frame=single,
  breaklines=true,
}

\begin{lstlisting}[caption={代码示例}, label={lst:example}]
def hello_world():
    print("Hello, World!")
\end{lstlisting}
```

### 图表环境

```latex
% 单张图片
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.8\textwidth]{figure.pdf}
  \caption{图片标题}
  \label{fig:example}
\end{figure}

% 子图（需要 subcaption 宏包）
\usepackage{subcaption}
\begin{figure}[htbp]
  \centering
  \begin{subfigure}[b]{0.45\textwidth}
    \includegraphics[width=\textwidth]{fig1.pdf}
    \caption{子图1}
    \label{fig:sub1}
  \end{subfigure}
  \hfill
  \begin{subfigure}[b]{0.45\textwidth}
    \includegraphics[width=\textwidth]{fig2.pdf}
    \caption{子图2}
    \label{fig:sub2}
  \end{subfigure}
  \caption{总图标题}
  \label{fig:combined}
\end{figure}

% 表格
\begin{table}[htbp]
  \centering
  \caption{表格标题}
  \label{tab:example}
  \begin{tabular}{lcc}
    \toprule
    方法 & 准确率 & F1 值 \\
    \midrule
    方法 A & 0.85 & 0.83 \\
    方法 B & 0.88 & 0.86 \\
    本文方法 & \textbf{0.92} & \textbf{0.90} \\
    \bottomrule
  \end{tabular}
\end{table}
```

### 参考文献引用

```latex
% 顺序编码制（默认）
引用单篇文献\cite{key1}
引用多篇文献\cite{key1,key2,key3}
标注页码\cite[126--137]{key1}
标注作者\citet{key1}指出

% 著者-出版年制
\fdusetup{style/bib-style = author-year}
引用\citep{key1}
作者\citet{key1}指出
```

---

## BibTeX 参考文献规范

### 常用条目类型

```bibtex
% 期刊论文
@article{vaswani2017attention,
  author    = {Vaswani, Ashish and Shazeer, Noam and Parmar, Niki},
  title     = {Attention Is All You Need},
  journal   = {Advances in Neural Information Processing Systems},
  volume    = {30},
  pages     = {5998--6008},
  year      = {2017},
}

% 会议论文
@inproceedings{devlin2019bert,
  author    = {Devlin, Jacob and Chang, Ming-Wei and Lee, Kenton},
  title     = {{BERT}: Pre-training of Deep Bidirectional Transformers},
  booktitle = {Proceedings of NAACL-HLT},
  pages     = {4171--4186},
  year      = {2019},
}

% arXiv 预印本
@article{brown2020gpt3,
  author        = {Brown, Tom B. and Mann, Benjamin},
  title         = {Language Models are Few-Shot Learners},
  year          = {2020},
  eprint        = {2005.14165},
  archiveprefix = {arXiv},
  primaryclass  = {cs.CL},
}

% 书籍
@book{goodfellow2016deep,
  author    = {Goodfellow, Ian and Bengio, Yoshua and Courville, Aaron},
  title     = {Deep Learning},
  publisher = {MIT Press},
  year      = {2016},
}

% 学位论文
@phdthesis{zhang2020thesis,
  author  = {张三},
  title   = {基于深度学习的自然语言处理研究},
  school  = {复旦大学},
  year    = {2020},
}
```

### 引用键命名规范

```
格式：firstauthorYEARfirstword
示例：
- vaswani2017attention
- devlin2019bert
- brown2020language
```

---

## 工作流程

### Phase 1: 项目初始化

```bash
# 1. 创建项目目录结构
thesis/
├── main.tex              # 主文件
├── references.bib        # 参考文献数据库
├── chapters/             # 章节文件
│   ├── abstract.tex      # 摘要
│   ├── chapter1.tex      # 第一章
│   ├── chapter2.tex      # 第二章
│   └── ...
├── figures/              # 图片目录
├── tables/               # 表格数据（可选）
└── Makefile              # 编译脚本（可选）

# 2. 初始化 Git 版本控制
git init
echo "*.aux\n*.log\n*.out\n*.toc\n*.bbl\n*.blg" > .gitignore
```

### Phase 2: 编译与调试

```bash
# XeLaTeX + BibTeX 编译流程
xelatex main
bibtex main
xelatex main
xelatex main

# 使用 latexmk 自动化编译
latexmk -xelatex main

# 清理辅助文件
latexmk -c
```

### Phase 3: 质量检查

```
1. 格式检查
   - [ ] 封面信息完整正确
   - [ ] 页眉页脚显示正常
   - [ ] 目录层级清晰
   - [ ] 图表编号连续

2. 引用检查
   - [ ] 所有引用都有对应的 bib 条目
   - [ ] 无未定义的引用警告
   - [ ] 引用格式符合规范

3. 排版检查
   - [ ] 无 Overfull/Underfull hbox 警告
   - [ ] 图表位置合理
   - [ ] 公式编号正确
```

---

## 常见问题与解决方案

### 编译问题

**Q: 编译报错 "Font ... not found"**
```latex
% 解决方案：更换字体配置
\fdusetup{
  style/cjk-font = fandol,  % 使用 TeX Live 自带字体
}
```

**Q: 中文无法正常显示**
```bash
# 确保使用 XeLaTeX 编译
xelatex main.tex
# 不要使用 pdflatex
```

**Q: 参考文献不显示**
```bash
# 完整编译流程
xelatex main
bibtex main
xelatex main
xelatex main
```

### 格式问题

**Q: 如何修改行距？**
```latex
% fduthesis 已按规范设置行距，一般不需要修改
% 如需局部调整：
{\linespread{1.5}\selectfont
  需要调整行距的内容
}
```

**Q: 如何添加附录？**
```latex
\appendix
\chapter{附录 A}
附录内容...
```

**Q: 封面日期格式**
```latex
\fdusetup{
  info/date = {2025 年 6 月},  % 中文格式
}
```

### 图表问题

**Q: 图片太大导致溢出**
```latex
\includegraphics[width=\textwidth]{figure.pdf}
% 或指定最大尺寸
\includegraphics[width=\textwidth,height=0.4\textheight,keepaspectratio]{figure.pdf}
```

**Q: 表格太宽**
```latex
% 使用 adjustbox 或 resizebox
\usepackage{adjustbox}
\begin{adjustbox}{width=\textwidth}
  \begin{tabular}{...}
    ...
  \end{tabular}
\end{adjustbox}
```

---

## 推荐宏包

```latex
% 数学公式
\usepackage{amsmath,amssymb,amsthm}
\usepackage{bm}           % 粗体数学符号

% 图表
\usepackage{graphicx}
\usepackage{subcaption}   % 子图
\usepackage{booktabs}     % 三线表
\usepackage{multirow}     % 合并行
\usepackage{makecell}     % 单元格内换行

% 算法
\usepackage{algorithm}
\usepackage{algorithmic}

% 代码
\usepackage{listings}
\usepackage{xcolor}

% 其他
\usepackage{siunitx}      % SI 单位
\usepackage{url}          % URL 链接
\usepackage{enumitem}     % 列表定制
```

---

## 检查清单

### 提交前检查

- [ ] 封面信息（题目、作者、导师、院系、日期）正确
- [ ] 中英文摘要完整，关键词 3-5 个
- [ ] 目录自动生成，层级清晰
- [ ] 章节编号连续，标题规范
- [ ] 图表编号正确，有图表目录（如需要）
- [ ] 公式编号统一，重要公式都有编号
- [ ] 参考文献格式统一，无缺失
- [ ] 致谢内容完整
- [ ] 全文无编译警告（或警告已知可忽略）
- [ ] PDF 书签和超链接正常

### 打印检查

- [ ] 设置双面打印模式 (`twoside`)
- [ ] 关闭超链接颜色 (`hyperlink = none`)
- [ ] 检查图片分辨率（≥300dpi）
- [ ] 确认页边距符合装订要求

---

## 与其他技能的集成

- **@academic/latex-paper-writer**: 通用 LaTeX 论文写作技能
- **@academic/citation-verifier**: 参考文献验证
- **@academic/research-workflow**: 研究工作流
- **@documentation/mermaid-diagrams**: 图表生成

---

## 参考资源

- [fduthesis 官方文档](http://mirrors.ctan.org/macros/latex/contrib/fduthesis/fduthesis.pdf)
- [fduthesis GitHub 仓库](https://github.com/stone-zeng/fduthesis)
- [复旦大学研究生院论文规范](http://www.gs.fudan.edu.cn)
- [Overleaf fduthesis 模板](https://www.overleaf.com/latex/templates/fduthesis-latex-thesis-template-for-fudan-university/svtdhhstkmkt)

---

## 常见问题

### Q: fduthesis 与学校官方 Word 模板的区别？
A: fduthesis 按照学校规范设计，格式基本一致。但由于 Word 和 LaTeX 排版引擎差异，细节可能略有不同。提交前建议与导师或研究生院确认。

### Q: 可以用于硕士论文吗？
A: 可以，只需将 `type=doctor` 改为 `type=master`。

### Q: 如何处理大量参考文献？
A: 建议使用参考文献管理工具（如 Zotero、Mendeley）导出 BibTeX，并配合 `biblatex` 后端使用。

### Q: 编译速度很慢怎么办？
A: 使用 `draft` 模式加速日常编写；使用 `latexmk` 实现增量编译。

---

> 💡 **提示**: 使用 `/plan fdu-thesis` 命令快速启动复旦博士论文写作工作流