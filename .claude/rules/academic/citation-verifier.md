---
name: citation-verifier
description: 学术引用验证技能。用于验证 BibTeX 引用的真实性和准确性，确保每个引用都经过在线验证，修复元数据错误，清理重复条目。
triggers:
  - 引用验证
  - citation verification
  - 验证引用
  - verify citations
  - BibTeX 检查
  - bibtex check
  - 参考文献验证
  - reference validation
  - 引用修复
  - fix citations
---

# 学术引用验证 (Citation Verifier)

> 确保每个引用真实、准确、可追溯

## 概述

本技能专注于学术引用的验证和修复，确保：
- **真实性**：每个引用对应真实存在的文献
- **准确性**：元数据（标题、作者、年份、期刊）与源一致
- **完整性**：必需字段齐全，格式规范
- **唯一性**：无重复条目

## 适用场景

### ✅ 适用
- 现有 LaTeX 项目的引用审计
- 新增引用前的验证
- BibTeX 文件的清理和标准化
- 检测和修复捏造/错误引用

### ❌ 不适用
- 文献发现和推荐（参见 @academic/latex-paper-writer）
- 非学术引用格式

---

## 核心原则

1. **验证优先**：未验证的引用不得添加
2. **源头确认**：必须打开原始页面确认元数据
3. **完整记录**：验证结果必须记录
4. **保守修复**：不确定时询问用户而非猜测

---

## 验证工作流

### Phase 1: 提取与盘点

```
1. 从 LaTeX 源文件提取所有 \cite{} 键
2. 解析 ref.bib 获取所有条目
3. 生成状态报告：
   - 已使用的引用键
   - 未使用的孤立条目
   - 缺失的引用（在 tex 中但不在 bib 中）
```

**盘点报告模板**:

```markdown
## 引用盘点报告

### 统计
- 总引用键数：X
- BibTeX 条目数：Y
- 缺失条目：Z
- 孤立条目：W

### 缺失引用（需添加）
| 引用键 | 出现位置 |
|--------|----------|
| key1 | main.tex:L42 |

### 孤立条目（可移除）
| 引用键 | 条目类型 |
|--------|----------|
| orphan1 | @article |
```

### Phase 2: 逐条验证

对每个 BibTeX 条目执行验证协议：

```
1. 构造搜索查询：[标题] + [第一作者] + [年份]
2. 执行网络搜索
3. 定位权威来源：
   - 期刊官网
   - arXiv.org
   - DOI 解析页面
   - Google Scholar
4. 打开源页面，核对元数据
5. 记录验证状态
```

**验证状态**:
| 状态 | 说明 |
|------|------|
| ✅ VERIFIED | 元数据匹配，来源可信 |
| ⚠️ MISMATCH | 找到但元数据有差异 |
| ❌ NOT_FOUND | 未找到对应文献 |
| 🔄 PENDING | 待验证 |

### Phase 3: 修复与清理

**修复优先级**:

1. **高优先级**：NOT_FOUND 条目 → 可能是捏造引用
2. **中优先级**：MISMATCH 条目 → 修正元数据
3. **低优先级**：格式问题 → 标准化

**修复动作**:

```markdown
## 修复: [引用键]

### 问题
- 类型：[MISMATCH/NOT_FOUND/FORMAT]
- 详情：[具体问题描述]

### 原始条目
@article{key,
  ...
}

### 修正后
@article{key,
  ...
}

### 验证来源
[URL 或搜索方式]
```

---

## BibTeX 格式规范

### 引用键命名

**格式**: `firstauthorYEARfirstword`

```
smith2023transformer
wang2024diffusion
lecun2015deep
```

**规则**:
- 第一作者姓氏小写
- 四位年份
- 标题第一个有意义单词小写
- 无空格、无特殊字符

### 必需字段检查

| 条目类型 | 必需字段 |
|----------|----------|
| @article | author, title, journal, year |
| @inproceedings | author, title, booktitle, year |
| @book | author/editor, title, publisher, year |
| @phdthesis | author, title, school, year |
| @misc | author, title, year, howpublished/url |
| @techreport | author, title, institution, year |

**arXiv 论文特殊字段**:

```bibtex
@article{key,
  author = {...},
  title = {...},
  year = {...},
  eprint = {2301.12345},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG}
}
```

### 格式清洁规则

**作者格式**:
```bibtex
% 正确
author = {Smith, John and Wang, Xiaoming and García, María}

% 大型作者列表
author = {Smith, John and others}
```

**特殊字符转义**:
```bibtex
% 需转义：& % _ # { }
title = {Learning \& Optimization}
title = {Accuracy: 95\%}

% 重音字符
author = {Garc{\'i}a, Mar{\'i}a}
author = {M{\"u}ller, Hans}
author = {Fran{\c{c}}ois, Jean}
```

**大写保护**:
```bibtex
% 保护专有名词和缩写
title = {{BERT}: Pre-training of Deep Bidirectional Transformers}
title = {Learning with {CNN}s and {RNN}s}
```

**月份缩写**:
```bibtex
% 使用三字母缩写（无引号）
month = jan,
month = feb,
month = mar,
```

---

## 验证报告模板

### 完整验证报告

```markdown
# 引用验证报告

**项目**: [项目名称]
**日期**: [YYYY-MM-DD]
**总条目**: X

## 摘要

| 状态 | 数量 | 占比 |
|------|------|------|
| ✅ VERIFIED | X | X% |
| ⚠️ MISMATCH | Y | Y% |
| ❌ NOT_FOUND | Z | Z% |
| 🔄 PENDING | W | W% |

## 问题条目

### 高风险（可能捏造）

| 引用键 | 原因 | 建议动作 |
|--------|------|----------|
| key1 | 搜索无结果 | 移除或替换 |

### 需修正

| 引用键 | 问题 | 修正内容 |
|--------|------|----------|
| key2 | 年份错误 | 2022 → 2023 |

## 已验证条目

<details>
<summary>展开查看 (X 条)</summary>

| 引用键 | 来源 |
|--------|------|
| smith2023 | https://arxiv.org/abs/... |

</details>

## 建议

1. [具体建议]
2. [具体建议]
```

---

## 快速验证清单

### 单条目验证

- [ ] 标题完全匹配（含大小写）
- [ ] 作者顺序和拼写正确
- [ ] 年份与出版年一致
- [ ] 期刊/会议名称正确
- [ ] DOI 可解析（如有）
- [ ] arXiv ID 可访问（如有）

### 批量验证

- [ ] 无重复引用键
- [ ] 无孤立条目（未被引用）
- [ ] 无缺失条目（引用但未定义）
- [ ] 格式统一
- [ ] 特殊字符已转义

---

## 常见问题处理

### 预印本 vs 正式发表

```bibtex
% 如果已正式发表，使用正式版本
@inproceedings{key,
  author = {...},
  title = {...},
  booktitle = {NeurIPS},
  year = {2023}
}

% 如果仅有预印本
@article{key,
  author = {...},
  title = {...},
  year = {2023},
  eprint = {2301.12345},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG}
}
```

### 同作者同年多篇

```bibtex
% 添加字母后缀
smith2023a
smith2023b
```

### 找不到的引用

1. 尝试不同搜索引擎（Google Scholar, Semantic Scholar, DBLP）
2. 检查是否拼写错误
3. 检查是否为撤稿/删除论文
4. 如确实不存在 → 标记为 NOT_FOUND，通知用户

---

## 与其他技能的集成

- **@academic/latex-paper-writer**: 写作过程中的实时验证
- **@documentation/content-research-writer**: 非学术引用管理
- **@development/systematic-debugging**: 引用问题排查思路

---

## 安全护栏

### 🔴 绝对禁止

- ❌ 未验证就标记为 VERIFIED
- ❌ 自行编造引用信息填补空缺
- ❌ 删除用户引用而不通知

### 🟡 需要确认

- ⚠️ 修改引用元数据前告知用户
- ⚠️ 移除孤立条目前获得确认
- ⚠️ 不确定的验证结果标记为 PENDING

---

> 💡 **提示**: 对于大型项目，可以分批验证，每批 20-30 条，避免单次工作量过大