#!/usr/bin/env python3
"""
DOCX 文本提取工具
用法: python extract_text.py input.docx -o output.txt
"""

import argparse
from pathlib import Path

fromdocx import Document


def extract_text(input_file: str) -> str:
    """从 DOCX 文件提取所有文本"""
    doc = Document(input_file)
    text_parts = []

    for para in doc.paragraphs:
        if para.text.strip():
            text_parts.append(para.text)

    # 提取表格中的文本
    for table in doc.tables:
        for row in table.rows:
            row_text = [cell.text for cell in row.cells]
            text_parts.append(" | ".join(row_text))

    return "\n\n".join(text_parts)


def main():
    parser = argparse.ArgumentParser(description="从 DOCX 提取文本")
    parser.add_argument("input", help="输入 DOCX 文件")
    parser.add_argument("-o", "--output", help="输出文本文件")

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"❌ 文件不存在: {args.input}")
        return

    print(f"📄 正在提取: {args.input}")
    text = extract_text(args.input)

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"✅ 已保存到: {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
