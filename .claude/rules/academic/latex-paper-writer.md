---
name: latex-paper-writer
description: LaTeX 学术论文写作技能。用于撰写高质量学术综述论文（特别是 ML/AI 领域的 arXiv 论文），采用门控工作流、Issue驱动开发、强制引用验证，确保端到端的论文质量。
triggers:
  - latex
  - LaTeX
  - 论文
  - paper
  - arxiv
  - arXiv
  - 学术写作
  - academic writing
  - 综述
  - review paper
  - survey paper
  - 引用
  - citation
  - BibTeX
  - IEEEtran
---

# LaTeX 学术论文写作 (Academic Paper Writer)

> 端到端、Issue驱动的学术论文写作工作流，确保高质量综述论文输出

## 概述

本技能专为撰写学术综述论文设计，核心特点：
- **门控工作流**：分阶段执行，每个阶段需审批后继续
- **Issue驱动**：使用 Issues CSV 作为执行合同
- **强制验证**：每个引用必须在线验证后才能添加
- **质量内置**：内置 QA 检查清单和成功标准

## 适用场景

### ✅ 适用
- ML/AI 领域的 arXiv 综述论文
- IEEEtran 双栏格式的学术文章
- 需要大量引用验证的文献综述
- 现有 LaTeX 项目的引用验证和修复

### ❌ 不适用
- 原创实验研究论文（本技能针对综述工作流）
- 非学术文档
- 非 LaTeX 格式文档

---

## 核心原则

1. **计划先行**：在用户批准计划和 Issues CSV 存在之前，不在 `main.tex` 中写任何正文
2. **Issue是合同**：Issues CSV 是执行合同，所有工作必须追踪
3. **验证优先**：每个引用必须通过网络搜索验证后才能添加到 `ref.bib`
4. **迭代精炼**：发现新任务时插入/拆分 Issue，持续迭代直到所有 Issue 完成

---

## 门控工作流

### Gate 0: 研究快照 + 计划草案

**目标**: 10-20 篇关键论文，构建初始理解

```
1. 确认约束条件（期刊、页数限制、作者信息、时间范围）
2. 将主题转换为搜索关键词，执行轻量级文献发现
3. 提出 2-4 个候选标题
4. 搭建项目文件夹结构：
   paper/
   ├── main.tex          # LaTeX 主文件
   ├── ref.bib           # BibTeX 参考文献
   ├── IEEEtran.cls      # 模板类文件
   ├── figures/          # 图表目录
   ├── plan/             # 计划文件
   ├── issues/           # Issues CSV
   └── notes/            # 文献笔记
5. 创建框架骨架（章节标题 + 每节2-4个要点 + 种子引用，无正文）
6. 早期编译，修复任何 Overfull \hbox 警告
7. 返回用户：
   - 提议大纲（5-8 节，每节 2-4 要点）
   - 计划可视化（5+ 种类型，映射到章节）
   - 澄清问题
8. ⛔ 停止，等待用户批准
```

### Gate 1: 创建 Issues CSV（批准后）

**前提**: 用户已确认范围和大纲

```
1. 检查计划中的门控标记：- [x] User confirmed scope + outline
2. 创建 Issues CSV（执行合同）
3. 验证 CSV 格式
4. 如启用文献笔记，保持简短摘要
```

**Issues CSV 模式**:

| Phase | Issues | 说明 |
|-------|--------|------|
| Research | R1-Rn | 文献发现、框架搭建、可视化规划 |
| Writing | W1-Wn | 每个章节的写作，含目标引用数和可视化 |
| Refinement | RF1-RFn | 应用节奏精炼（所有 Wx 完成后） |
| QA | Q1-Qn | 引用验证、QA 检查清单、编译、最终审查 |

**状态流转**: `TODO` → `DOING` → `DONE` 或 `SKIP`

### Phase 2: 逐 Issue 写作循环

对每个写作 Issue：

```
1. 研究：8-12 篇章节相关论文
2. 写作：遵循写作风格指南
3. 可视化：匹配内容触发器
4. 验证：网络搜索 + 打开源页面确认
5. 更新：标记 Issue 为 DONE，记录已验证引用数
6. 编译：修复 Overfull \hbox 后再标记完成
```

**关键规则**:
- 如果 Issue 膨胀（新图、新小节、新基准），拆分/插入新 Issue 行
- 继续迭代直到所有 Issue 为 `DONE` 或 `SKIP`

### Phase 2.5: 节奏精炼

所有写作 Issue 完成后，逐节精炼散文：
- 变化句子/段落长度
- 移除填充词
- 保留所有引用

### Phase 3: QA 门控

```
1. 运行内部 QA 检查清单
2. 编译确保无 Overfull \hbox 警告
3. 交付 main.tex、ref.bib、figures、main.pdf
```

---

## 引用工作流

### 验证协议（强制）

```
1. 识别需要支持的具体声明
2. 按标题/作者/年份搜索
3. 打开源页面（期刊/arXiv/DOI）确认元数据
4. 验证后才添加到 ref.bib
5. 立即在文中引用
```

### 引用密度要求

- **绝对规则**：不允许连续 3 句话没有引用
- **章节目标**：每节 8+ 引用
- **总体目标**：60-80 个引用
- **时效性**：70%+ 来自近 3 年

### BibTeX 格式规范

**引用键格式**: `firstauthorYEARfirstword`（如 `smith2023transformer`）

**必需字段**:
| 类型 | 必需字段 |
|------|----------|
| @article | author, title, journal, year |
| @inproceedings | author, title, booktitle, year |
| @article (arXiv) | author, title, year, eprint, archivePrefix, primaryClass |
| @book | author/editor, title, publisher, year |

**格式要点**:
- 作者格式：`Last, First` 用 `and` 分隔
- 特殊字符转义：`&`, `%`, `_`, `#`, `{`, `}`
- 标题保护大写：`{BERT}`, `{CNN}`
- 包含 DOI 和 URL（如有）

---

## 可视化指南

### 内容触发器

| 内容类型 | 可视化选择 |
|----------|------------|
| 3+ 相关概念 | 概念图 |
| 流程或管道 | 流程图 |
| 系统架构 | 架构图 |
| 性能比较 | 表格 (+ 可选图表) |
| 历史发展 | 时间线 |
| 决策逻辑 | 决策树 |
| 关系网络 | 节点链接图 |
| 分类体系 | 分类树 |

### 可视化要求

- **最低数量**：每篇论文 5+ 种不同可视化类型
- **尺寸优先**：优先单栏宽度；仅在必要时使用双栏
- **引用要求**：外部来源的图表内容需添加引用（通常在 caption 中）
- **文中引用**：每个 figure/table 必须在正文中引用
- **配色建议**：低饱和度色彩，符合 arXiv 风格

### 布局卫生

修复 `Overfull \hbox` 警告：
- **图片**：从 `figure` + `\columnwidth` 开始；需要时切换到 `figure*` + `\textwidth`
- **表格**：优先 `p{...}` 列宽 / `\tabcolsep`，避免 `\resizebox`
- **公式**：使用 `split`, `multline`, `aligned`, 或 `IEEEeqnarray` 换行

---

## 写作风格

### 清晰与节奏

- 变化段落长度（短/中/长），避免单调
- 优先主动语态和具体动词
- 最小化过渡词，让结构承载流畅度

### 语调

- 专家级、精确、证据优先
- 区分事实和开放性问题
- 避免过度声明；量化不确定性

### 避免

- 冗余填充词："in order to", "it is worth noting", "due to the fact that"
- 无证据的模糊声明
- 重复的句子开头

---

## 质量标准

### 成功指标

| 指标 | 目标 |
|------|------|
| 正文页数 | 6-10 页（不含参考文献） |
| 总引用数 | 60-80 |
| 引用验证率 | 100% |
| 近3年引用占比 | 70%+ |
| 可视化类型数 | 5+ |
| Issues 状态 | 全部 DONE 或 SKIP |

### QA 检查清单

**一致性检查**:
- [ ] 每节匹配批准的大纲，保持范围内
- [ ] 每个非平凡声明有引用支持
- [ ] 结论中无新声明
- [ ] 术语跨章节一致

**引用检查**:
- [ ] 100% 引用在添加前已在线验证
- [ ] 引用密度满足章节目标
- [ ] BibTeX 条目干净（正确字段、转义特殊字符）

**写作风格检查**:
- [ ] 无连续 3 句无引用（摘要例外）
- [ ] Phase 2.5 节奏精炼已完成

**可视化检查**:
- [ ] 所有 figures/tables 在正文中引用
- [ ] 双栏尺寸符合要求，无溢出
- [ ] 外部来源内容含引用

**结构检查**:
- [ ] 摘要、关键词、章节顺序符合模板
- [ ] 首次使用时定义缩写
- [ ] 符号和变量使用前定义

---

## 安全与护栏

### 🔴 绝对禁止

- ❌ 捏造引用或结果 → 添加 TODO 并询问用户
- ❌ 未验证就添加引用
- ❌ 未经确认覆盖用户文件
- ❌ 做未追踪的工作（必须在 Issues CSV 中）

### 🟡 需要确认

- ⚠️ 大规模文献搜索前先确认
- ⚠️ 提交打包前需用户请求

---

## 项目结构模板

```
paper/
├── main.tex              # LaTeX 主文件
├── ref.bib               # BibTeX 参考文献
├── IEEEtran.cls          # IEEE 模板类
├── figures/              # 图表目录
│   ├── concept-map.tex   # TikZ 概念图
│   ├── architecture.tex  # 架构图
│   └── timeline.tex      # 时间线
├── plan/                 # 计划文件
│   └── YYYYMMDD-slug.md  # 带时间戳的计划
├── issues/               # Issues 追踪
│   └── YYYYMMDD-slug.csv # Issues CSV
└── notes/                # 笔记
    ├── literature-notes.md      # 文献笔记
    └── arxiv-registry.sqlite3   # arXiv 缓存（可选）
```

---

## 快速参考

| 阶段 | 动作 | 输出 |
|------|------|------|
| Gate 0 | 研究快照 + 框架 | plan/*.md + 骨架 main.tex |
| Gate 1 | 创建 Issues | issues/*.csv |
| Phase 2 | 逐 Issue 写作 | 填充的 main.tex + ref.bib |
| Phase 2.5 | 节奏精炼 | 精炼的散文 |
| Phase 3 | QA + 编译 | main.pdf |

---

## 与其他技能的集成

- **@documentation/content-research-writer**: 通用研究写作，可用于非学术内容
- **@documentation/mermaid-diagrams**: 快速生成图表草稿
- **@development/writing-plans**: 复杂任务的计划模板
- **@core/workflow-orchestration**: 多阶段工作流编排

---

## 常见问题

### Q: 可以跳过 Gate 0/Gate 1 直接写吗？
A: 不推荐。门控工作流确保质量。但如果项目已存在，可以使用"现有论文工作流"变体。

### Q: 引用验证太慢怎么办？
A: 对于 arXiv 论文，可以使用 arxiv_registry 脚本批量缓存元数据。验证是强制的，不能跳过。

### Q: 可以用于非 ML/AI 领域吗？
A: 可以，但可能需要调整引用密度要求和可视化类型。核心工作流通用。

### Q: 不使用 IEEEtran 模板可以吗？
A: 可以适配其他模板，但需要调整布局卫生规则和页数目标。

---

> 💡 **提示**: 使用 `/plan latex-paper` 命令快速启动论文写作工作流