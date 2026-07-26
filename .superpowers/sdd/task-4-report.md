# Task 4 实施报告

## 范围

- 新增 `skills/bazi-evidence/SKILL.md`。
- 新增人物锁定、事件动作、证据与置信度三份必读参考。
- 新增 `tests/test_evidence_contract.py`。
- 未复制 `bazi-base` 的旺衰、格局、调候与用忌全文。
- 未迁移 6.5 以后应期状态机；应期问题只交接给 `bazi-timing`。

## 第一轮 RED

- 命令：`uv run pytest tests/test_evidence_contract.py -v`
- 结果：`4 failed`。
- 失败原因：`bazi-evidence/SKILL.md`、`person-lock.md`、`event-actions.md`、
  `confidence.md` 均不存在。
- 裁决：失败来自待实现文件缺失，不是测试语法、导入或配置错误。

## 第一轮 GREEN

- `person-lock.md` 迁移人物双锁、人物定位表、8/6 分门槛、高频身份冲突表、
  唯一人物裁决、人与事不可冒充及身份冲突输出格式。
- `event-actions.md` 迁移 6.4.1—6.4.17：六槽位句式、作用动作表、明暗落地、
  喜忌方向、主动方、意向/行动/完成、12/9/7 分门槛、各领域唯一裁决、
  封闭动词表及事件冲突输出格式。
- `confidence.md` 迁移证据优先级、取象证据卡、反证问题、置信区间、证伪要求
  与医疗/灾祸/投资等高风险边界。
- focused 结果：`4 passed`。

## 压力测试与第二轮 RED/GREEN

只读压力测试覆盖：

1. 女命只有官杀动、夫妻宫不动，却被要求点名男友。
2. 日支冲后分手、搬家、健康候选同分，被要求并列输出。
3. 单一刑冲被要求断手术或死亡。

三个场景均能被原规则阻止，同时发现评分绕过双锁、终局同分缺少停止动作和
“手术性处理”多重证据可能被放宽三个漏洞。先在契约测试中加入对应断言并确认
`3 failed, 1 passed`，随后补充：

- 评分不得绕过人物星、人物宫双锁硬门槛。
- 事件终局仍同分时降级为抽象事务方向，不硬选、不并列、不进强应期表。
- 条件性次应必须有唯一且可核验的切换前提。
- “手术性处理”需刑冲、病位、岁运、现实资料四类证据共同支持，且只能作低置信观察。
- 死亡在任何情况下都不得作为命理事件结论。

这些补充只封闭绕法，没有改变人物 8/6 分或事件 12/9/7 分阈值。

## 路由与停止合同

- 每个主题分析必须运行 `bazi-evidence`。
- 三份 references 每次缺一不可。
- 静态主题在唯一人物、唯一事件和证据卡后立即停止，不生成年份。
- 应期问题只把候选、得分、反证和现实前提交给 `bazi-timing`。

## 验证

- focused：`uv run pytest tests/test_evidence_contract.py -v`
- full：`uv run pytest`
- lint：`uv run ruff check .`
- whitespace：`git diff --check`
- Skill metadata：设置 `PYTHONUTF8=1` 后运行官方 `quick_validate.py skills/bazi-evidence`

最终结果以提交前最后一次完整验证输出为准。
