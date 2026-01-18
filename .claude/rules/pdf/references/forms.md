# PDF 表单处理参考

## 概述

本文档介绍如何使用 Python 处理 PDF 表单，包括读取表单字段、填写表单和创建可填写表单。

## 读取表单字段

```python
from pypdf import PdfReader

def get_form_fields(pdf_path: str) -> dict:
    """获取 PDF 表单的所有字段"""
    reader = PdfReader(pdf_path)
    fields = reader.get_fields()
    
    if fields:
        for name, field in fields.items():
            print(f"字段名: {name}")
            print(f"  类型: {field.get('/FT', 'Unknown')}")
            print(f"  当前值: {field.get('/V', '')}")
    
    return fields or {}
```

## 填写表单

```python
from pypdf import PdfReader, PdfWriter

def fill_form(input_path: str, output_path: str, data: dict) -> None:
    """填写 PDF 表单"""
    reader = PdfReader(input_path)
    writer = PdfWriter()
    
    # 复制所有页面
    for page in reader.pages:
        writer.add_page(page)
    
    # 填写表单字段
    writer.update_page_form_field_values(writer.pages[0], data)
    
    # 保存
    with open(output_path, "wb") as f:
        writer.write(f)
```

### 使用示例

```python
form_data = {
    "name": "张三",
    "email": "zhangsan@example.com",
    "date": "2024-01-15",
    "checkbox1": "/Yes",  # 复选框
}

fill_form("form_template.pdf", "filled_form.pdf", form_data)
```

## 表单字段类型

| 类型代码 | 说明 | 值格式 |
|----------|------|--------|
| `/Tx` | 文本框 | 字符串 |
| `/Btn` | 按钮/复选框 | `/Yes`或 `/Off` |
| `/Ch` | 下拉框/列表 | 选项值字符串 |
| `/Sig` | 签名字段 | 特殊处理 |

## 常见问题

### 填写后字段不显示

```python
# 设置 NeedAppearances 标志
writer._root_object["/AcroForm"]["/NeedAppearances"] = True
```

### 表单字段被锁定

某些 PDF 表单有保护，需要先解除：

```python
reader = PdfReader(pdf_path)
if reader.is_encrypted:
    reader.decrypt("")  # 尝试空密码
```
