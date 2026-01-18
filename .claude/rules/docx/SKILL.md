---
name: docx
description: Word 文档处理工具包。用于创建新文档、编辑现有文档、处理修订追踪、添加批注、提取文本。当需要处理 .docx 文件进行文档创建、修改或分析时使用此技能。
---

# DOCX Processing Skill

## 概述

本技能提供 Word 文档的完整处理能力，包括创建、编辑、分析和格式化。

## 快速参考

| 任务 | 推荐方案 | 说明 |
|------|----------|------|
| 读取/分析 | pandoc | 转换为 Markdown |
| 创建新文档 | docx-js (JS) | JavaScript 环境 |
| 编辑文档 | python-docx | Python 环境 |
| 修订追踪 |OOXML | 见 `references/redlining.md` |

## 库选择指南

| 库 | 语言 | 用途 | 安装 |
|----|------|------|------|
| python-docx | Python | 创建/编辑 | `pip install python-docx` |
| docx | JavaScript | 创建新文档 | `npm install docx` |
| pandoc | CLI | 格式转换 | `apt install pandoc` |

## 基础操作

### 读取文档 (转Markdown)

```bash
pandoc document.docx -o output.md
```

### 创建文档 (Python)

```python
from docx import Document

doc = Document()
doc.add_heading('标题', level=1)
doc.add_paragraph('正文内容')
doc.save('output.docx')
```

### 创建文档 (JavaScript)

```javascript
const { Document, Packer, Paragraph } = require('docx');

const doc = new Document({
  sections: [{
    children: [
      new Paragraph({ text: "Hello World" }),],
  }],
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync("output.docx", buffer);
});
```

## 高级功能

- **修订追踪**: 见 `references/redlining.md`
- **样式模板**: 见 `references/styles.md`
- **表格处理**: 见 `references/tables.md`

## 脚本使用

```bash
# 提取文本
python scripts/extract_text.py input.docx -o output.txt

# 转换格式
python scripts/convert.py input.docx -f markdown -o output.md
```

## 常见问题

### 中文字体问题
指定中文字体：`paragraph.style.font.name = '宋体'`

### 保留原有格式
编辑时使用 python-docx 打开，避免使用 pandoc 转换。