#!/usr/bin/env python3
"""
PDF 合并工具
用法: python merge_pdf.py input1.pdf input2.pdf ... -o output.pdf
"""

import argparse
from pathlib import Path
from pypdf import PdfWriter, PdfReader


def merge_pdfs(input_files: list[str], output_file: str) -> None:
    """合并多个 PDF 文件"""
    writer = PdfWriter()

    for pdf_path in input_files:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            writer.add_page(page)
        print(f"✓ 已添加: {pdf_path} ({len(reader.pages)} 页)")

    with open(output_file, "wb") as f:
        writer.write(f)

    print(f"\n✅ 合并完成: {output_file}")
    print(f"   总页数: {len(writer.pages)}")


def main():
    parser = argparse.ArgumentParser(description="合并多个 PDF 文件")
    parser.add_argument("inputs", nargs="+", help="输入 PDF 文件列表")
    parser.add_argument("-o", "--output", default="merged.pdf", help="输出文件名")

    args = parser.parse_args()

    # 验证输入文件
    for f in args.inputs:
        if not Path(f).exists():
            print(f"❌ 文件不存在: {f}")
            return

    merge_pdfs(args.inputs, args.output)


if __name__ == "__main__":
    main()
