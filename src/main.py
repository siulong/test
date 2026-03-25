#!/usr/bin/env python3
"""
命令行加法计算器
支持多个数字相加
"""

import argparse
import sys
import yaml
from pathlib import Path


def load_config():
    """加载配置文件"""
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        return {
            'output': {'precision': 2, 'show_decimal': True},
            'program': {'name': '加法计算器', 'version': '1.0.0'}
        }


def format_result(value: float, config: dict) -> str:
    """格式化输出结果"""
    precision = config.get('output', {}).get('precision', 2)
    show_decimal = config.get('output', {}).get('show_decimal', True)
    
    if show_decimal:
        return f"{value:.{precision}f}".rstrip('0').rstrip('.')
    else:
        return str(int(value))


def add_numbers(numbers: list) -> float:
    """对数字列表求和"""
    return sum(numbers)


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description='命令行加法计算器 - 支持多个数字相加'
    )
    parser.add_argument(
        'numbers',
        nargs='+',
        type=float,
        help='要相加的数字（支持整数和小数）'
    )
    return parser.parse_args()


def main():
    """主函数"""
    # 加载配置
    config = load_config()
    
    # 解析命令行参数
    try:
        args = parse_arguments()
    except SystemExit:
        print("用法: python src/main.py <数字1> <数字2> ...", file=sys.stderr)
        sys.exit(1)
    
    # 执行加法计算
    result = add_numbers(args.numbers)
    
    # 输出结果
    output = format_result(result, config)
    print(output)


if __name__ == '__main__':
    main()