from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills"


def read(skill_name: str) -> str:
    return (SKILL_ROOT / skill_name / "SKILL.md").read_text(encoding="utf-8")


def read_relationship_reference(filename: str) -> str:
    return (SKILL_ROOT / "bazi-relationship" / "references" / filename).read_text(
        encoding="utf-8"
    )


def test_base_rules_have_auditable_classical_source_map() -> None:
    base_text = read("bazi-base")
    reference = (
        SKILL_ROOT / "bazi-base" / "references" / "classical-source-map.md"
    ).read_text(encoding="utf-8")

    assert "references/classical-source-map.md" in base_text
    for marker in (
        "基础规则的古籍脉络与版本来源",
        "《子平真诠评注》",
        "沈孝瞻",
        "《滴天髓阐微》",
        "任铁樵",
        "《三命通会》",
        "万民英",
        "《穷通宝鉴》",
        "版本与作者归属存在争议",
        "规则映射表",
        "月令、格局与用神",
        "日主旺衰",
        "调候与病药",
        "合冲刑害与合化",
        "工程化约束，不是古籍原文",
        "Chinese Text Project",
    ):
        assert marker in reference


def test_project_master_prompt_forbids_confidence_output() -> None:
    prompt = (
        Path(__file__).resolve().parents[2]
        / "rules"
        / "八字个人深度分析提示词.md"
    ).read_text(encoding="utf-8")

    assert "置信" not in prompt
    assert "confidence" not in prompt.lower()
    assert "百分比" not in prompt
    assert "证据边界" in prompt
    assert "待补资料" in prompt
    assert "证伪标准" in prompt
    for marker in (
        "基础规则的古籍脉络与版本标注",
        "《子平真诠评注》",
        "清沈孝瞻原著",
        "《滴天髓阐微》",
        "通行任铁樵",
        "《三命通会》",
        "明万民英",
        "《穷通宝鉴》",
        "版本与作者归属存在争议",
    ):
        assert marker in prompt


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


def test_relationship_has_complete_gendered_positive_fate_rule() -> None:
    text = read("bazi-relationship")
    rule = read_relationship_reference("positive-fate.md")

    assert "references/positive-fate.md" in text
    for marker in (
        "男女正缘裁决规则",
        "女命以正官为正式伴侣星",
        "男命以正财为正式伴侣星",
        "配偶星锁定",
        "夫妻宫锁定",
        "方向稳定",
        "现实状态门槛",
        "正缘对象进入认识或接触窗口",
        "关系进入定名阶段",
        "不得断为新的正缘出现",
        "上级、制度或工作压力",
        "收入、客户、项目或资金事项",
        "正官与七杀并见",
        "正财与偏财并见",
        "不得凭五行、生肖或单一神煞虚构外貌、职业、地区或年龄",
        "指定流年通过正缘四道门槛时",
        "自动进入流月细分",
        "用户不必另行追问流月",
    ):
        assert marker in rule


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


def test_channel_rules_separate_pattern_structure_and_timing() -> None:
    base = read("bazi-base")
    wealth = read("bazi-wealth")
    timing = read("bazi-timing")

    for marker in (
        "格局不是十神通路",
        "只有关系",
        "可用通路",
        "局部成立",
        "原局完整成立",
        "不得把前两档写成已成格",
        "十神通路底稿",
        "月令格局候选 → 透藏、清杂、成败与救应 → 日主能否承载 → 调候病药与用忌 → 十神通路",
    ):
        assert marker in base

    for marker in (
        "起点星",
        "承接星",
        "制实",
        "截断",
        "财星显现不等于财路兑现",
    ):
        assert marker in wealth

    assert "原局通路潜力 → 大运补足或截断 → 流年激活" in timing
    assert "先完成通路激活裁决，再进入事件链" in timing
