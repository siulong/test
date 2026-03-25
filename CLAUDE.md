# CLAUDE.md - Auto Bug Fix Agent 项目上下文

## 项目概述
这是一个自动化 Bug 修复系统。当你被调用修复 bug 时，请遵循以下规则。

## 修复原则
1. **最小改动原则**：只修改与 bug 直接相关的代码，不做重构
2. **保持风格一致**：遵循现有代码风格和约定
3. **添加测试**：每次修复必须附带测试用例
4. **不破坏现有功能**：修复后所有现有测试必须通过

## 代码规范
- Python: 遵循 PEP 8, 使用 type hints
- JavaScript/TypeScript: 使用 ESLint 配置
- 提交信息格式: `fix(scope): description [#issue-number]`

## 修复流程
1. 阅读 bug 报告，理解问题
2. 定位相关代码文件
3. 分析 root cause
4. 实施最小化修复
5. 编写/更新测试
6. 运行测试验证
7. 输出修复摘要

## 常用命令
- 运行测试: `pytest -x`
- 代码检查: `ruff check .`
- 类型检查: `mypy .`

## 重要文件位置
- 入口: src/main.py
- 配置: config/settings.yaml  
- 测试: tests/