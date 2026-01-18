---
name: xlsx
description: Excel 电子表格处理工具包。用于创建和编辑电子表格、数据分析、公式计算、图表生成、格式化。当需要处理 .xlsx/.csv文件进行数据操作、报表生成或财务建模时使用此技能。
---

# XLSX Processing Skill

## 概述

本技能提供 Excel 电子表格的完整处理能力，包括读写、分析、公式和格式化。

## 快速参考

| 任务 | 推荐方案 | 说明 |
|------|----------|------|
| 数据分析 | pandas | 读写、分析、批量操作 |
| 公式/格式 | openpyxl | 保留公式、样式、图表 |
| 大文件 | openpyxl (只读模式) | 流式读取 |
| CSV 处理 | pandas | 快速读写 |

## 库选择指南

| 库 | 用途 | 安装 |
|----|------|------|
| pandas | 数据分析 | `pip install pandas openpyxl` |
| openpyxl | 公式/格式/图表 | `pip install openpyxl` |

## 基础操作

### 读取数据 (pandas)

```python
import pandas as pd

df = pd.read_excel('file.xlsx')
df = pd.read_excel('file.xlsx', sheet_name='Sheet2')
all_sheets = pd.read_excel('file.xlsx', sheet_name=None)
```

### 写入数据 (pandas)

```python
df.to_excel('output.xlsx', index=False)

# 多个sheet
with pd.ExcelWriter('output.xlsx') as writer:
    df1.to_excel(writer, sheet_name='Sheet1')
    df2.to_excel(writer, sheet_name='Sheet2')
```

### 创建带格式的表格 (openpyxl)

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
ws = wb.active

ws['A1'] = '标题'
ws['A1'].font = Font(bold=True)
ws['B1'] = '=SUM(B2:B10)'  # 公式

wb.save('output.xlsx')
```

## 高级功能

- **公式处理**: 见 `references/formulas.md`
- **图表创建**: 见 `references/charts.md`
- **数据验证**: 见 `references/validation.md`

## 脚本使用

```bash
# 转换 CSV 到 XLSX
python scripts/csv_to_xlsx.py input.csv -o output.xlsx

# 合并多个 Excel
python scripts/merge_xlsx.py *.xlsx -o merged.xlsx
```

## 常见问题

### 大文件内存不足
使用只读模式：`load_workbook(filename, read_only=True)`

### 公式不计算
openpyxl 不执行公式，需用Excel 打开或使用 xlcalc。