"""
命令行加法计算器测试
"""

import pytest
import sys
from pathlib import Path

# 将 src 目录添加到 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from main import add_numbers, format_result, load_config


class TestAddNumbers:
    """测试加法功能"""

    def test_add_two_integers(self):
        """测试两个整数相加"""
        assert add_numbers([1, 2]) == 3

    def test_add_multiple_integers(self):
        """测试多个整数相加"""
        assert add_numbers([1, 2, 3, 4]) == 10

    def test_add_decimals(self):
        """测试小数相加"""
        assert add_numbers([1.5, 2.5]) == 4.0

    def test_add_negative_numbers(self):
        """测试负数相加"""
        assert add_numbers([-1, 2, 3]) == 4

    def test_add_mixed_numbers(self):
        """测试混合数字（正数、负数、小数）"""
        assert add_numbers([1.5, -0.5, 2]) == 3.0

    def test_add_single_number(self):
        """测试单个数字"""
        assert add_numbers([5]) == 5

    def test_add_zero(self):
        """测试零值"""
        assert add_numbers([0, 0, 0]) == 0


class TestFormatResult:
    """测试结果格式化"""

    def test_format_integer(self):
        """测试整数格式化"""
        config = {'output': {'precision': 2, 'show_decimal': False}}
        assert format_result(10, config) == "10"

    def test_format_decimal(self):
        """测试小数格式化"""
        config = {'output': {'precision': 2, 'show_decimal': True}}
        assert format_result(4.0, config) == "4"

    def test_format_precision(self):
        """测试精度设置"""
        config = {'output': {'precision': 2, 'show_decimal': True}}
        assert format_result(3.14159, config) == "3.14"

    def test_format_no_decimal(self):
        """测试不显示小数"""
        config = {'output': {'precision': 2, 'show_decimal': False}}
        assert format_result(3.5, config) == "3"


class TestLoadConfig:
    """测试配置加载"""

    def test_load_config_success(self):
        """测试成功加载配置"""
        config = load_config()
        assert config is not None
        assert 'output' in config
        assert 'program' in config


if __name__ == '__main__':
    pytest.main([__file__, '-v'])