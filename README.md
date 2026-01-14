# CSV 文件解析器

解析 CSV 文件并生成统计结果的 Python 工具。

## 功能

- 读取 CSV 文件
- 生成总体摘要（行数、列数、列名）
- 数值列统计（计数、总和、平均值、中位数、最小值、最大值、标准差）
- 分类列统计（唯一值数量、最常见值）
- 导出结果到 JSON 文件

## 使用方法

```bash
# 基本用法 - 显示文件摘要
python main.py data.csv

# 分析特定列
python main.py data.csv -c column_name

# 导出结果到 JSON 文件
python main.py data.csv -c column_name -o result.json
```

## 示例

```bash
# 分析销售数据
python main.py sales.csv -c price

# 分析用户数据
python main.py users.csv -c age
```

## 输出示例

```
==================================================
CSV 文件分析报告: data.csv
==================================================

总行数: 100
总列数: 5
列名: id, name, age, city, salary

--- 列 'age' 的详细分析 ---

数值统计:
  count: 100
  sum: 3500
  mean: 35.0
  median: 34.5
  min: 20
  max: 60
  std_dev: 10.5

分类统计:
  唯一值数量: 40
  最常见值:
    - 30: 5 次
    - 35: 4 次

==================================================
```

## JSON 输出示例

```json
{
  "file": "data.csv",
  "summary": {
    "total_rows": 100,
    "total_columns": 5,
    "columns": ["id", "name", "age", "city", "salary"]
  },
  "column_analysis": {
    "column_name": "age",
    "numeric": {
      "count": 100,
      "sum": 3500,
      "mean": 35.0,
      "median": 34.5,
      "min": 20,
      "max": 60,
      "std_dev": 10.5
    },
    "categorical": {
      "unique_count": 40,
      "most_common": [["30", 5], ["35", 4]],
      "total": 100
    }
  }
}
```
