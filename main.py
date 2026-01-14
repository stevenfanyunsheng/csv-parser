#!/usr/bin/env python3
"""CSV 文件解析器 - 读取 CSV 文件并生成统计结果"""

import csv
import json
import argparse
from pathlib import Path
from collections import Counter


def load_csv(file_path: str) -> list[dict]:
    """加载 CSV 文件并返回字典列表"""
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def analyze_numeric_column(data: list[dict], column: str) -> dict:
    """分析数值列，返回统计信息"""
    values = []
    for row in data:
        try:
            values.append(float(row[column]))
        except (ValueError, KeyError):
            continue

    if not values:
        return {"error": f"列 '{column}' 没有有效的数值数据"}

    values.sort()
    n = len(values)
    total = sum(values)
    mean = total / n

    if n % 2 == 0:
        median = (values[n // 2 - 1] + values[n // 2]) / 2
    else:
        median = values[n // 2]

    variance = sum((x - mean) ** 2 for x in values) / n
    std_dev = variance ** 0.5

    return {
        "count": n,
        "sum": total,
        "mean": round(mean, 2),
        "median": round(median, 2),
        "min": min(values),
        "max": max(values),
        "std_dev": round(std_dev, 2),
    }


def analyze_categorical_column(data: list[dict], column: str) -> dict:
    """分析分类列，返回频率统计"""
    values = [row.get(column, '') for row in data if row.get(column)]
    counter = Counter(values)

    return {
        "unique_count": len(counter),
        "most_common": counter.most_common(5),
        "total": len(values),
    }


def generate_summary(data: list[dict]) -> dict:
    """生成 CSV 文件的总体摘要"""
    if not data:
        return {"error": "CSV 文件为空"}

    columns = list(data[0].keys())
    return {
        "total_rows": len(data),
        "total_columns": len(columns),
        "columns": columns,
    }


def generate_report(file_path: str, data: list[dict], column: str = None) -> dict:
    """生成完整的分析报告字典"""
    report = {
        "file": file_path,
        "summary": generate_summary(data),
    }

    if column:
        report["column_analysis"] = {
            "column_name": column,
            "numeric": analyze_numeric_column(data, column),
            "categorical": analyze_categorical_column(data, column),
        }

    return report


def export_to_json(report: dict, output_path: str):
    """导出报告到 JSON 文件"""
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"报告已导出到: {output_path}")


def print_report(file_path: str, data: list[dict], column: str = None):
    """打印统计报告"""
    print(f"\n{'=' * 50}")
    print(f"CSV 文件分析报告: {file_path}")
    print('=' * 50)

    summary = generate_summary(data)
    print(f"\n总行数: {summary['total_rows']}")
    print(f"总列数: {summary['total_columns']}")
    print(f"列名: {', '.join(summary['columns'])}")

    if column:
        print(f"\n--- 列 '{column}' 的详细分析 ---")
        numeric_stats = analyze_numeric_column(data, column)
        if "error" not in numeric_stats:
            print("\n数值统计:")
            for key, value in numeric_stats.items():
                print(f"  {key}: {value}")

        cat_stats = analyze_categorical_column(data, column)
        print("\n分类统计:")
        print(f"  唯一值数量: {cat_stats['unique_count']}")
        print(f"  最常见值:")
        for value, count in cat_stats['most_common']:
            print(f"    - {value}: {count} 次")

    print(f"\n{'=' * 50}\n")


def main():
    parser = argparse.ArgumentParser(description='CSV 文件解析器')
    parser.add_argument('file', help='CSV 文件路径')
    parser.add_argument('-c', '--column', help='要分析的特定列名')
    parser.add_argument('-o', '--output', help='导出 JSON 结果到指定文件')

    args = parser.parse_args()

    if not Path(args.file).exists():
        print(f"错误: 文件 '{args.file}' 不存在")
        return 1

    data = load_csv(args.file)
    print_report(args.file, data, args.column)

    if args.output:
        report = generate_report(args.file, data, args.column)
        export_to_json(report, args.output)

    return 0


if __name__ == '__main__':
    exit(main())
