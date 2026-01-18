# DOCX 修订追踪 (Redlining) 参考

## 概述

修订追踪（Track Changes）允许记录文档的所有修改，包括插入、删除和格式更改。

## 读取修订

### 使用 pandoc

```bash
# 显示所有修订
pandoc --track-changes=all document.docx -o output.md

# 只显示接受后的内容
pandoc --track-changes=accept document.docx -o output.md

# 只显示拒绝后的内容
pandoc --track-changes=reject document.docx -o output.md
```

## 使用 python-docx 处理修订

```python
from docx import Document
from docx.oxml.ns import qn

def get_revisions(doc_path: str) -> list:
    """获取文档中的所有修订"""
    doc = Document(doc_path)
    revisions = []
    
    for para in doc.paragraphs:
        for run in para.runs:
            # 检查插入
            if run._element.xpath('.//w:ins'):
                revisions.append({
                    'type': 'insert',
                    'text': run.text
                })
            # 检查删除
            if run._element.xpath('.//w:del'):
                revisions.append({
                    'type': 'delete',
                    'text': run.text
                })
    
    return revisions
```

## 接受/拒绝修订

```python
def accept_all_revisions(doc_path: str, output_path: str):
    """接受所有修订"""
    import subprocess
    
    # 使用 LibreOffice 命令行
    subprocess.run([
        'libreoffice', '--headless',
        '--accept-all-changes',
        '--convert-to', 'docx',
        doc_path
    ])
```

##OOXML 修订标记

| 标记 | 说明 |
|------|------|
| `<w:ins>` | 插入的内容 |
| `<w:del>` | 删除的内容 |
| `<w:rPrChange>` | 格式更改 |
| `<w:pPrChange>` | 段落格式更改 |

## 注意事项

- python-docx 对修订追踪支持有限
- 复杂修订建议使用 LibreOffice 或 Word COM 接口
- 批量处理建议使用 pandoc