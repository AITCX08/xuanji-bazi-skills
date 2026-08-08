from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills" / "bazi-evidence"


def read(relative_path: str) -> str:
    return (SKILL_ROOT / relative_path).read_text(encoding="utf-8")


def test_evidence_skill_requires_every_shared_reference_and_routes_by_mode() -> None:
    text = read("SKILL.md")

    for reference in (
        "references/person-lock.md",
        "references/event-actions.md",
        "references/evidence-contract.md",
    ):
        assert reference in text

    assert "每个主题分析" in text
    assert "静态主题" in text
    assert "唯一主应人物" in text
    assert "唯一主应事件" in text
    assert "立即停止" in text
    assert "bazi-timing" in text


def test_person_lock_preserves_dual_lock_scores_and_identity_arbitration() -> None:
    text = read("references/person-lock.md")

    for marker in (
        "人物宫被直接引动",
        "人物十神同时被引动",
        "主应人物",
        "介入人物",
        "现实诱因",
        "人与事不可互相冒充",
        "父亲 vs 钱财或客户",
        "女命男友 vs 上级",
        "上级 vs 单位制度",
        "条件性次应",
    ):
        assert marker in text

    assert "8分以上" in text
    assert "6—7.5分" in text
    assert "低于6分" in text
    assert "不得点名" in text
    assert "不得进入12—20个强应期年份" in text
    assert "主应人物降为条件性次应" in text
    assert "评分不得绕过双锁硬门槛" in text


def test_event_actions_preserve_unique_event_thresholds_and_closed_verbs() -> None:
    text = read("references/event-actions.md")

    for marker in (
        "某年 + 谁 + 因为什么 + 主动或被动地做了什么 + 涉及谁或什么 + 最终结果",
        "唯一主事件",
        "事件得分",
        "证伪标准",
        "主应事件中禁止使用“或”",
        "意向级",
        "行动级",
        "完成级",
        "认识、确定恋爱、公开、见家长、同居、订婚、领证、异地、暂停联系、复合、分手",
        "入职、转正、升职、调岗、换领导、辞职、被辞退",
        "收入增加、回款、奖金、借出、借款难回、被分利、大额支出",
        "搬家、离家、回家、同住、分居、租房、买房、装修",
    ):
        assert marker in text

    assert "12分以上" in text
    assert "9—11分" in text
    assert "7—8分" in text
    assert "低于7分" in text
    assert "不得进入强应期表" in text
    assert "仍无法区分时，降级为抽象事务方向" in text
    assert "条件性次应必须写出唯一且可核验的切换前提" in text


def test_evidence_contract_requires_counterevidence_and_safety_boundaries() -> None:
    text = read("references/evidence-contract.md")

    for marker in (
        "结论",
        "命理依据",
        "推演过程",
        "反向证据",
        "裁决理由",
        "成立条件",
        "验证方式",
        "证伪标准",
        "原局结构证据 > 岁运应期证据 > 象法旁证 > 神煞点缀",
        "证据边界规则",
        "不输出百分比、概率等级或分数",
        "待补信息",
    ):
        assert marker in text

    for boundary in (
        "不得诊断疾病",
        "不得断言死亡",
        "不得断言灾祸",
        "不得保证投资收益",
        "刑冲、病位、岁运和现实资料四类证据共同支持",
        "死亡在任何情况下均不得作为命理事件结论",
    ):
        assert boundary in text


def test_plain_language_verdict_precedes_technical_reasoning() -> None:
    root_text = (
        Path(__file__).resolve().parents[1] / "skills" / "xuanji-bazi" / "SKILL.md"
    ).read_text(encoding="utf-8")
    evidence_text = read("references/evidence-contract.md")

    for marker in (
        "传统命理师式表达",
        "先下断语，后释命理",
        "不包含命理专业术语",
        "先给直白结论，后列命理依据",
    ):
        assert marker in root_text

    for marker in (
        "面向普通用户的断语顺序",
        "直白断语",
        "命理依据",
        "不是 A，而是 B",
    ):
        assert marker in evidence_text


def test_user_facing_skill_content_never_requires_confidence_output() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    user_facing_markdown = [
        *sorted((repo_root / "skills").rglob("*.md")),
        *sorted((repo_root / "examples").glob("*.md")),
        repo_root / "README.md",
    ]

    for path in user_facing_markdown:
        text = path.read_text(encoding="utf-8")
        assert "置信" not in text, path
        assert "confidence" not in text.lower(), path

    schema = (repo_root / "schemas" / "analysis-snapshot.schema.json").read_text(encoding="utf-8")
    assert '"confidence"' not in schema
