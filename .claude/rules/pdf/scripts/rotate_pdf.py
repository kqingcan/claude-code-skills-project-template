#!/usr/bin/env python3
"""
PDF 页面旋转工具
用法: python rotate_pdf.py input.pdf -r 90 -o rotated.pdf
"""

import argparse
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def rotate_pdf(
    input_file: str,
    output_file: str,
    rotation: int = 90,
    pages: list[int] | None = None,
) -> None:
    """旋转 PDF 页面

    Args:
        input_file: 输入 PDF 文件路径
        output_file: 输出 PDF 文件路径
        rotation: 旋转角度 (90, 180, 270)
        pages: 要旋转的页码列表 (从1开始)，None表示全部
    """
    reader = PdfReader(input_file)
    writer = PdfWriter()

    total_pages = len(reader.pages)

    for i, page in enumerate(reader.pages):
        page_num = i + 1
        if pages is None or page_num in pages:
            page.rotate(rotation)
            print(f"✓ 旋转第 {page_num} 页: {rotation}°")
        writer.add_page(page)
    with open(output_file, "wb") as f:
        writer.write(f)

    print(f"\n✅ 完成: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="旋转 PDF 页面")
    parser.add_argument("input", help="输入 PDF 文件")
    parser.add_argument("-o", "--output", default="rotated.pdf", help="输出文件名")
    parser.add_argument(
        "-r",
        "--rotation",
        type=int,
        default=90,
        choices=[90, 180, 270],
        help="旋转角度",
    )
    parser.add_argument(
        "-p",
        "--pages",
        type=int,
        nargs="+",
        help="要旋转的页码 (从1开始)，不指定则旋转全部",
    )

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"❌ 文件不存在: {args.input}")
        return

    rotate_pdf(args.input, args.output, args.rotation, args.pages)


if __name__ == "__main__":
    main()
