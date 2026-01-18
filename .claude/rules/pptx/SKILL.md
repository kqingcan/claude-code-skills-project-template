---
name: pptx
description: PowerPoint 演示文稿处理工具包。用于创建、编辑、分析 PPTX 文件，包括幻灯片布局、模板应用、内容提取和格式调整。当需要处理 PPT/PPTX 文件、创建演示文稿或分析幻灯片内容时使用此技能。
---

# PPTX Processing Skill

## 概述

本技能提供 PowerPoint 演示文稿的完整处理能力，包括创建、编辑、分析和转换。

## 快速参考

| 任务 | 推荐方案 | 说明 |
|------|----------|------|
| 创建演示文稿 | python-pptx | Python 环境 |
| 提取文本 | python-pptx | 见 `scripts/extract_text.py` |
| 转换格式 | LibreOffice | CLI 批量转换 |
| 分析结构 | python-pptx | 见 `scripts/analyze.py` |

## 库选择指南

| 库 | 用途 | 安装 |
|----|------|------|
| python-pptx | 创建/编辑/分析 | `pip install python-pptx` |
| LibreOffice | 格式转换 | `apt install libreoffice` |

## 基础操作

### 创建演示文稿

```python
from pptx import Presentation
from pptx.util import Inches, Pt

prs = Presentation()

# 添加标题幻灯片
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "演示标题"
slide.placeholders[1].text = "副标题"

# 添加内容幻灯片
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "内容页"

prs.save("output.pptx")
```

### 提取文本

```python
from pptx import Presentation

prs = Presentation("input.pptx")
for slide in prs.slides:
    for shape in slide.shapes:
        if hasattr(shape, "text"):
            print(shape.text)
```

##幻灯片布局

| 索引 | 布局名称 | 用途 |
|------|----------|------|
| 0 | Title Slide | 标题页 |
| 1 | Title and Content | 标题+内容 |
| 5 | Title Only | 仅标题 |
| 6 | Blank | 空白页 |

## 高级功能

- **模板应用**: 见 `references/templates.md`
- **图表插入**: 见 `references/charts.md`
- **批量生成**: 见 `scripts/batch_create.py`

## 脚本使用

```bash
# 提取文本
python scripts/extract_text.py input.pptx -o output.txt

# 分析结构
python scripts/analyze.py input.pptx