#!/usr/bin/env python3
"""
CSV 转 XLSX 工具
用法: python csv_to_xlsx.py input.csv -o output.xlsx
"""

import argparse
from pathlib import Path

import pandas as pd


def csv_to_xlsx(input_file: str, output_file: str, sheet_name: str = "Sheet1") -> None:
    """将 CSV 文件转换为 XLSX 格式"""
    df = pd.read_csv(input_file)
    df.to_excel(output_file, sheet_name=sheet_name, index=False)
    print(f"✅ 转换完成: {output_file}")
    print(f"   行数: {len(df)}, 列数: {len(df.columns)}")


def main():
    parser = argparse.ArgumentParser(description="将 CSV 转换为 XLSX")
    parser.add_argument("input", help="输入 CSV 文件")
    parser.add_argument("-o", "--output", help="输出 XLSX 文件")
    parser.add_argument("-s", "--sheet", default="Sheet1", help="工作表名称")

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"❌ 文件不存在: {args.input}")
        return

    output = args.output or Path(args.input).stem + ".xlsx"
    csv_to_xlsx(args.input, output, args.sheet)


if __name__ == "__main__":
    main()
