from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills"


def read(skill_name: str) -> str:
    return (SKILL_ROOT / skill_name / "SKILL.md").read_text(encoding="utf-8")


def test_primary_topics_require_evidence_and_only_route_timing_questions_to_timing() -> None:
    for skill_name in ("bazi-relationship", "bazi-career", "bazi-wealth"):
        text = read(skill_name)

        assert "bazi-evidence" in text
        assert "静态分析" in text
        assert "应期问题" in text
        assert "bazi-timing" in text
        assert "不得自行生成具体年份" in text
        assert "主结论" in text
        assert "反向证据" in text
        assert "成立条件" in text
        assert "验证方式" in text


def test_relationship_preserves_gender_stars_layers_and_existing_relationship_gate() -> None:
    text = read("bazi-relationship")

    for marker in (
        "女命以官杀为配偶星",
        "男命以财星为配偶星",
        "夫妻宫",
        "星动为遇",
        "合身为恋",
        "动宫为婚",
        "星宫齐动为嫁娶",
        "认识",
        "确定恋爱",
        "公开",
        "见家长",
        "同居",
        "订婚",
        "领证",
        "异地",
        "暂停联系",
        "复合",
        "分手",
        "女命伴侣 vs 上级",
        "男命伴侣 vs 钱财",
    ):
        assert marker in text

    assert "没有前序恋爱链，不得断分手、分居或复合" in text
    assert "夫妻宫受冲" in text
    assert "桃花或害单独出现，不得推断出轨、背叛或第三者" in text
    assert "只有配偶星显，不得断确定关系" in text


def test_relationship_reversal_actions_require_mutually_exclusive_evidence_paths() -> None:
    text = read("bazi-relationship")

    # A rescued spouse star keeps an existing relationship reversible even when
    # the spouse palace is disturbed, so breakup must remain ineligible.
    assert (
        "已有关系链 + 夫妻宫受扰 + 配偶星得救："
        "只允许异地、争执或暂停联系；不得断分手、分居。"
    ) in text

    # Breakup/separation requires both an injured spouse star and a direct
    # destructive hit to the spouse palace; palace disturbance alone is not enough.
    assert (
        "已有关系链 + 配偶星受损 + 夫妻宫直接冲破："
        "才允许分手或分居。"
    ) in text


def test_career_preserves_structure_person_arbitration_and_concrete_actions() -> None:
    text = read("bazi-career")

    for marker in (
        "单位宫",
        "官印",
        "食伤制官",
        "上级 vs 单位制度",
        "本人 vs 单位",
        "入职",
        "转正",
        "升职",
        "调岗",
        "换领导",
        "辞职",
        "被辞退",
        "项目签约",
        "项目终止",
    ):
        assert marker in text

    assert "没有求职或在职状态链，不得断离职、被辞退、升职或调岗" in text
    assert "官星只透而单位宫不动" in text
    assert "月柱受冲但官杀不参与，不得自动断换工作" in text


def test_wealth_preserves_money_flow_person_arbitration_and_financial_safety() -> None:
    text = read("bazi-wealth")

    for marker in (
        "财的流向",
        "食伤生财",
        "比劫夺财",
        "父亲 vs 钱财或客户",
        "男命伴侣 vs 钱财",
        "收入增加",
        "回款",
        "奖金",
        "借出",
        "借款难回",
        "被分利",
        "大额支出",
        "资产购置",
        "资金冻结",
        "资金留存",
    ):
        assert marker in text

    assert "出现财星不等于钱已经到账" in text
    assert "签合同与回款必须分成不同阶段" in text
    assert "没有既存资金、合同、借款或应收链" in text
    assert "不得保证投资收益" in text
    assert "不得给出具体买卖指令" in text
