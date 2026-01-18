#!/usr/bin/env python3
"""
PPTX 文本提取工具
用法: python extract_text.py input.pptx -o output.txt
"""

import argparse
from pathlib import Path

from pptx import Presentation


def extract_text(input_file: str) -> str:
    """从 PPTX 文件提取所有文本"""
    prs = Presentation(input_file)
    text_parts = []

    for slide_num, slide in enumerate(prs.slides, 1):
        slide_text = [f"---第 {slide_num} 页 ---"]

        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                slide_text.append(shape.text)

        text_parts.append("\n".join(slide_text))

    return "\n\n".join(text_parts)


def main():
    parser = argparse.ArgumentParser(description="从 PPTX 提取文本")
    parser.add_argument("input", help="输入 PPTX 文件")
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
