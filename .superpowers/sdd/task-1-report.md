# Task 1 执行报告：Python 包脚手架

## 范围

完成 `xuanji-bazi-skills` 的最小 Python 包、开发依赖配置、版本测试、Apache-2.0 许可证与最小中文 README。

## TDD 记录

1. 先创建 `tests/test_package.py`，断言 `xuanji_bazi.__version__ == "0.1.0"`。
2. 首次 `uv sync --extra dev` 因打包配置所要求的资源目录 `skills/`、`adapters/` 尚不存在而失败；已用各自的 `.gitkeep` 补齐可提交的空目录，未添加业务实现。
3. 第二次执行测试按预期红灯：`ImportError: cannot import name '__version__' from 'xuanji_bazi'`。
4. 之后才创建 `src/xuanji_bazi/__init__.py`，只定义 `__version__ = "0.1.0"`。

## 验证结果

- `uv run pytest tests/test_package.py -v`：1 passed。
- `uv run ruff check .`：All checks passed。
- `uv build`：成功生成 source distribution 与 wheel，确认资源目录可被打包。

## 注意事项

- 已以 `gh api user --jq .login` 复核当前 GitHub 登录名为 `AITCX08`；`pyproject.toml` 中的 GitHub URL 与该登录名一致。
- `xuanji-bazi` 控制台脚本已在元数据中声明；其 `xuanji_bazi.cli:app` 实现按计划留待安装器/CLI 任务补齐。本 Task 的测试和构建流程不导入该入口。
