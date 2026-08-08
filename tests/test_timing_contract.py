from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills" / "bazi-timing"


def read(relative_path: str) -> str:
    return (SKILL_ROOT / relative_path).read_text(encoding="utf-8")


def test_timing_skill_has_required_triggers_dependencies_and_snapshot_gate() -> None:
    text = read("SKILL.md")

    for trigger in ("哪年", "什么时候", "某年", "过去哪年", "应期", "流年", "大运", "验证"):
        assert trigger in text

    for dependency in ("bazi-evidence", "analysis_snapshot", "bazi-base"):
        assert dependency in text

    assert "有效基础快照" in text
    assert "从请求范围起点开始逐年顺序扫描" in text
    assert "不得跳年" in text


def test_event_chain_preserves_chronology_state_machines_and_existing_state_gate() -> None:
    text = read("references/event-chain.md")

    for marker in (
        "大运铺垫",
        "显现",
        "启动",
        "落地",
        "完成",
        "反转",
        "恢复",
        "既存状态门槛",
        "从起运年份开始",
        "按时间顺序扫描全部大运、流年",
        "内部推演不能跳年",
        "首次达到新阶段的年份才记主事件",
        "阶段不得无证据倒退",
        "没有前序恋爱链",
        "没有求职或在职状态链",
        "签合同与回款必须分成不同阶段",
        "根因 → 主事件 → 直接后果",
        "同期副应",
        "条件性次应",
        "事件链拆分规则",
        "事件链ID",
        "证伪标准",
    ):
        assert marker in text

    for state_machine in (
        "感情事件链",
        "事业事件链",
        "财富事件链",
        "学业资格事件链",
        "居住迁移事件链",
        "项目与合作事件链",
        "身体事件链的限制",
        "正缘流年自动流月细分",
        "节气月",
        "仅输出首次发生阶段跃迁的2—4个月份",
        "用户不必另行追问流月",
    ):
        assert state_machine in text

    for prerequisite in (
        "分手、分居、离婚",
        "复合",
        "离职、被辞退、升职、调岗",
        "项目终止、违约、拆伙",
        "回款、借款难回、资金冻结",
        "卖房、退租、再次搬家",
        "休学、毕业、补考",
        "子女离家、子女入学",
    ):
        assert prerequisite in text


def test_strong_years_preserves_transition_filter_one_main_event_and_annual_fields() -> None:
    text = read("references/strong-years.md")

    for marker in (
        "12—20个年份",
        "状态跃迁年份",
        "完成或反转 > 落地 > 启动 > 单纯显现 > 稳定延续",
        "单纯维持上一年状态的年份不进入重点表",
        "为何比前后相邻年份更强",
        "每个入选年份只允许一个主应",
        "同期副应",
        "条件性次应",
        "不得混成并列的三选一",
    ):
        assert marker in text

    for annual_field in (
        "事件链ID",
        "应期链阶段",
        "主应人物",
        "介入人物",
        "主应事件",
        "事件得分",
        "事件层级",
        "直接诱因",
        "主动方",
        "结果方向",
        "延续性",
        "同期副应",
        "条件性次应",
        "证伪标准",
        "相邻年比较",
    ):
        assert annual_field in text

    assert "与主应没有因果关系、但同年达到行动级" in text
    assert "主应所需的现实前提不存在时" in text
    assert "传统命理" in text
    assert "不得诊断疾病" in text
    assert "不得断言死亡" in text
    assert "不得保证投资收益" in text
