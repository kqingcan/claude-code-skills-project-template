---
name: invoice-organizer
description: 发票整理技能。当用户需要整理发票/收据、提取发票信息、准备税务申报材料或建立财务档案系统时使用此技能。
triggers:
  - 发票整理
  - invoice
  - 收据
  - receipt
  - 税务申报
  - 财务档案
  - 发票提取
  - 报销
  - 财务管理
---

# Invoice Organizer（发票整理）

> 自动整理发票和收据，提取关键信息，统一命名，便于税务申报和财务管理。

## 核心功能

### 1. 信息提取

从发票中提取以下字段：
- 发票号码
- 开票日期
- 销售方名称
- 购买方名称
- 金额（含税/不含税）
- 税率/税额
- 商品/服务描述

### 2. 文件命名规范

```
[日期]_[类型]_[供应商]_[金额].[扩展名]

示例：
20240115_餐饮_星巴克_35.00.pdf
20240120_办公_京东_299.00.pdf
20240125_交通_滴滴出行_45.50.pdf
```

### 3. 分类体系

```markdown
## 发票分类

### 按用途
- 办公用品
- 餐饮招待
- 交通出行
- 通讯费用
- 软件服务
- 设备采购

### 按税务
- 增值税专用发票
- 增值税普通发票
- 电子发票
- 收据/小票
```

## 操作流程

### 步骤 1：收集发票

```markdown
## 发票来源
- [ ] 邮箱附件
- [ ] 微信/支付宝
- [ ] 纸质扫描
- [ ] 电子发票平台
```

### 步骤 2：信息提取

```markdown
## 发票信息表

| 日期 | 发票号 | 供应商 | 金额 | 税额 | 类型 | 备注 |
|------|--------|--------|------|------|------|------|
|      |        |        |      |      |      |      |
```

### 步骤 3：文件整理

```
发票归档/
├── 2024/
│   ├── 01-一月/
│   │   ├── 办公用品/
│   │   ├── 餐饮招待/
│   │   └── 交通出行/
│   ├── 02-二月/
│   └── ...
└── 汇总表.xlsx
```

### 步骤 4：生成汇总

```markdown
## 月度汇总

### 2024年1月
- 发票总数：X 张
- 总金额：¥X,XXX.XX
- 可抵扣税额：¥XXX.XX

### 分类统计
| 类型 | 数量 | 金额 | 占比 |
|------|------|------|------|
|      |      |      |      |
```

## 自动化脚本

### Python 示例

```python
import os
from datetime import datetime

def rename_invoice(file_path, date, category, vendor, amount):
    """统一重命名发票文件"""
    ext = os.path.splitext(file_path)[1]
    new_name = f"{date}_{category}_{vendor}_{amount}{ext}"
    new_path = os.path.join(os.path.dirname(file_path), new_name)
    os.rename(file_path, new_path)
    return new_path

def organize_by_month(source_dir, target_dir):
    """按月份整理发票"""
    for file in os.listdir(source_dir):
        # 从文件名提取日期
        date_str = file.split('_')[0]
        date = datetime.strptime(date_str, '%Y%m%d')
        
        # 创建目标目录
        month_dir = os.path.join(
            target_dir, 
            str(date.year), 
            f"{date.month:02d}-{date.strftime('%B')}"
        )
        os.makedirs(month_dir, exist_ok=True)
        
        # 移动文件
        # ...
```

## 最佳实践

### ✅ 推荐

- 收到发票立即整理
- 使用统一命名规范
- 定期备份电子档案
- 保留原始文件

### ❌ 避免

- 堆积到年底再整理
- 命名随意不规范
- 只保留纸质版
- 忽略小额票据

## 相关技能

- `@file-organizer` - 文件整理
- `@xlsx` - Excel 处理
- `@pdf` - PDF 处理