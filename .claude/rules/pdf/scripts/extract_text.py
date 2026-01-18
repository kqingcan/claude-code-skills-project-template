#!/usr/bin/env python3
"""
PDF 文本提取工具
用法: python extract_text.py input.pdf -o output.txt
"""

import argparse
from pathlib import Path


def extract_with_pypdf(input_file: str) -> str:
    """使用 pypdf 提取文本"""
    from pypdf import PdfReader

    reader = PdfReader(input_file)
    text = []
    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()
        text.append(f"---第 {i + 1} 页 ---\n{page_text}")
    return "\n\n".join(text)


def extract_with_pdfplumber(input_file: str) -> str:
    """使用 pdfplumber 提取文本（中文支持更好）"""
    import pdfplumber

    text = []
    with pdfplumber.open(input_file) as pdf:
        for i, page in enumerate(pdf.pages):
            page_text = page.extract_text() or ""
            text.append(f"--- 第 {i + 1} 页 ---\n{page_text}")
    return "\n\n".join(text)


def main():
    parser = argparse.ArgumentParser(description="从 PDF 提取文本")
    parser.add_argument("input", help="输入 PDF 文件")
    parser.add_argument("-o", "--output", help="输出文本文件")
    parser.add_argument(
        "--engine",
        choices=["pypdf", "pdfplumber"],
        default="pdfplumber",
        help="提取引擎 (默认: pdfplumber)",
    )

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"❌ 文件不存在: {args.input}")
        return

    print(f"📄 正在提取: {args.input}")

    if args.engine == "pdfplumber":
        text = extract_with_pdfplumber(args.input)
    else:
        text = extract_with_pypdf(args.input)

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"✅ 已保存到: {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
