# 八字解读输出层实施计划

> **执行方式：** 先让规则合同测试失败，再最小化实现；本计划不使用真实或合成命盘、出生资料或用户经历作为测试样本。

**目标：** 将已确认的“可选回测、先现实结论后专业依据、按问题类型控制篇幅、避免固定反转句式”落实为独立的 `bazi-output` 交付层，并让所有路由在完成推理后加载它。

## 1. 先添加失败测试

**文件：** `tests/test_routes.py`、新建 `tests/test_output_contract.py`、`tests/test_catalog.py`、`tests/test_prompt_budget.py`

1. 将所有既有路由预期更新为末尾包含 `bazi-output`；确保固定顺序为“推理模块在前，输出模块最后”。
2. 新增输出合同测试，断言 `bazi-output` 覆盖：
   - 资料核验后一次性的可选回测询问；
   - 回测卡、直接整体分析、单一专题、年份应期三类模板；
   - “直接结论 → 现实表现 → 命理依据 → 条件与边界”顺序；
   - 首段无术语、每年一个主应、既存状态门槛；
   - “不是 A，而是 B”仅用于纠偏的限制。
3. 新增 schema 和 catalog 注册断言；若路由文本变长，保留预算测试并只在实际测得超限后调整阈值。
4. 运行 `uv run pytest tests/test_routes.py tests/test_output_contract.py tests/test_catalog.py tests/test_prompt_budget.py -q`，确认在实现前失败。

## 2. 建立独立输出 Skill 与回测数据合同

**文件：** 新建 `skills/bazi-output/SKILL.md`、新建 `schemas/calibration-record.schema.json`、更新 `skills/catalog.yaml`

1. 编写 `bazi-output`：它只负责选择、排序和翻译已经裁决的结论，不改变旺衰、格局、人物锁定、事件动作或应期结果。
2. 在 Skill 中固定首次分流问题、回测的盲断与记录规则、三类输出模板、篇幅表、语言规则和安全降级规则。
3. 添加 `calibration-record` Schema，定义回测范围、判断、用户核验结果、受影响前提、记录时间和“不可倒改原局规则”的记录用途。
4. 在 catalog 将它登记为 `presentation` 层，依赖 `xuanji-bazi` 和 `bazi-base`。

## 3. 接入路由和现有 Skill 合同

**文件：** `src/xuanji_bazi/router.py`、`skills/xuanji-bazi/SKILL.md`、`skills/bazi-base/SKILL.md`、`skills/bazi-evidence/SKILL.md`、`skills/bazi-timing/SKILL.md`、9 个 `skills/bazi-*/SKILL.md`

1. 路由在所有有效分析链末尾追加 `bazi-output`；保证应期仍遵循 `bazi-evidence → bazi-timing → 主题 Skill → bazi-output`。
2. 根路由删去重复的话术细节，改为强制引用 `bazi-output`，并明确回测是用户可选分流。
3. 基础、证据、应期层和各主题 Skill 明确：先输出结构化结论，再交由输出层渲染；它们不自行使用旧式证据卡堆叠作为用户侧默认稿。
4. 维持学习、争议、回测不符和用户追问依据时可展开完整证据卡的通道。

## 4. 同步项目级提示词与公开文档

**文件：** `rules/八字个人深度分析提示词.md`、`README.md`、`docs/superpowers/specs/2026-08-08-bazi-output-delivery-design.md`

1. 项目级提示词增加可选回测分流、三种输出模式、首句语言约束、术语后置和篇幅规则。
2. 移除“每项重要结论都必须完整展示全部证据卡字段”的用户侧刚性要求，改为内部保留、按需展开。
3. README 的架构图、Skill 表和工作流更新为 14 个 Skills，并解释输出层与 `analysis_snapshot`、`calibration_records` 的关系。
4. 设计文档仅在必要处补充实施后的状态或链接，不改变已确认的产品规则。

## 5. 验证与发布

1. 运行新增的合同测试，随后运行 `uv run pytest -q`、`uv run ruff check .`、`uv build`。
2. 全局扫描 `rg`，确认公开仓库仍未引入真实或合成命盘、出生资料、姓名、聊天记录或隐私截图。
3. 检查 `git diff --check`、安装包内容和 README 链接。
4. 提交、推送并直接合并到 `main`。
