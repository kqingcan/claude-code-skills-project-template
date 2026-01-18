---
name: pdf
description: PDF 文档处理工具包。用于提取文本和表格、创建新PDF、合并拆分文档、旋转页面、填写表单、添加水印。当需要程序化处理、生成或分析 PDF 文档时使用此技能。
---

# PDF Processing Skill

## 概述

本技能提供 PDF 文档的完整处理能力，包括读取、创建、编辑和转换。

## 快速参考

| 任务 | 推荐方案 | 脚本 |
|------|----------|------|
| 合并 PDF | pypdf | `scripts/merge_pdf.py` |
| 拆分 PDF | pypdf | `scripts/split_pdf.py` |
| 旋转页面 | pypdf | `scripts/rotate_pdf.py` |
| 提取文本 | pdfplumber | `scripts/extract_text.py` |
| 提取表格 | pdfplumber | `scripts/extract_tables.py` |
| 创建 PDF | reportlab | 见代码示例 |
| 添加水印 | pypdf | `scripts/add_watermark.py` |

## 库选择指南

| 库 | 用途 | 安装 |
|-----|------|------|
| pypdf | 合并、拆分、旋转、元数据 | `pip install pypdf` |
| pdfplumber | 文本和表格提取 | `pip install pdfplumber` |
| reportlab | 创建新 PDF | `pip install reportlab` |
| pytesseract | OCR 扫描件| `pip install pytesseract` |

## 基础操作

### 读取 PDF信息

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
print(f"页数: {len(reader.pages)}")
print(f"元数据: {reader.metadata}")
```

### 提取文本

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = ""
for page in reader.pages:
    text += page.extract_text()
```

### 提取表格

```python
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    for page in pdf.pages:
        tables = page.extract_tables()
        for table in tables:
            for row in table:
                print(row)
```

### 创建 PDF

```python
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

c = canvas.Canvas("output.pdf", pagesize=A4)
c.setFont("Helvetica", 12)
c.drawString(100, 750, "Hello World!")
c.save()
```

## 高级功能

详细文档请参考：
- **表单处理**: 见`references/forms.md`
- **OCR 处理**: 见 `references/ocr.md`
- **批量处理**: 见 `references/batch.md`

## 脚本使用

所有脚本位于 `scripts/` 目录，可直接执行：

```bash
# 合并 PDF
python scripts/merge_pdf.py input1.pdf input2.pdf -o merged.pdf

# 拆分 PDF
python scripts/split_pdf.py input.pdf -o output_dir/

# 旋转页面
python scripts/rotate_pdf.py input.pdf -r 90 -o rotated.pdf

# 提取文本
python scripts/extract_text.py input.pdf -o output.txt

# 提取表格
python scripts/extract_tables.py input.pdf -o tables.csv
```

## 常见问题

### 中文乱码
使用 pdfplumber 替代 pypdf 提取中文文本。

### 扫描件无法提取文字
使用 OCR：`pytesseract` + `pdf2image`。

### 大文件处理慢
使用流式处理，逐页操作而非一次性加载。