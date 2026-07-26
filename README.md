# 玄机八字 Skills

面向 Agent 的多层传统八字分析 Skills：把原局分析、人物锁定、事件裁决和大运流年应期拆成按需加载的模块，避免一份超长提示词在每次追问时重复运行。

> 八字是传统文化解释与自我观察框架，不是经现代科学验证的预测工具。本项目不提供医疗诊断、法律意见、投资建议，也不对死亡、重病、灾祸或收益作确定性断言。

## 它解决什么问题

用户通常不是一次问完所有问题，而是按这个顺序追问：先看原局，再问事业、感情、财富、家庭或某一年会发生什么。

玄机八字 Skills 将这条路径拆为四层：

```text
用户问题
  ↓
xuanji-bazi 路由
  ↓
bazi-base 原局快照
  ↓
bazi-evidence 人物双锁 / 唯一事件裁决
  ↓
bazi-timing 应期状态机（仅问年份时）
  ↓
关系 / 事业 / 财富 / 家庭 / 子女 / 学业 / 居住 / 社交 / 健康专题
```

这样，“我的感情模式怎样”不会默认加载整套流年引擎；“2028 年是否确定关系”才会进入人物锁定、事件评分和应期链。

## 13 个 Skills

| 层级 | Skills | 作用 |
|---|---|---|
| 路由 | `xuanji-bazi` | 识别问题属于首轮、静态专题、应期或校准 |
| 基础 | `bazi-base` | 核验资料，形成旺衰、格局、调候、用忌等可复用快照 |
| 共享 | `bazi-evidence`、`bazi-timing` | 人物双锁、唯一事件、既存状态门槛、逐年应期链 |
| 专题 | 9 个 `bazi-*` Skills | 感情、事业、财富、家庭、子女、学业、居住、社交、健康 |

## 三分钟安装

需要 Python 3.10+ 与 [`uv`](https://docs.astral.sh/uv/)；安装前可先从 GitHub 克隆并在仓库目录执行测试。

```powershell
uvx --from "git+https://github.com/AITCX08/xuanji-bazi-skills" xuanji-bazi catalog
```

### Codex

先预览，不会写入任何目录：

```powershell
uvx --from "git+https://github.com/AITCX08/xuanji-bazi-skills" xuanji-bazi install codex
```

确认无误后才安装：

```powershell
uvx --from "git+https://github.com/AITCX08/xuanji-bazi-skills" xuanji-bazi install codex --apply
```

默认目标为 `~/.codex/skills`；若宿主配置了 `CODEX_HOME`，则使用其下的 `skills`。同名 Skill 覆盖前会创建 UTC 时间戳备份。

### Claude Code 与其他 Agent

```powershell
# Claude Code
xuanji-bazi install claude-code --apply

# 支持“一个 Skill 一个目录”的其他 Agent
xuanji-bazi install generic --target "D:/my-agent/skills" --apply
```

完整恢复说明见 [Codex 适配器](adapters/codex/README.md)、[Claude Code 适配器](adapters/claude-code/README.md) 和[通用适配器](adapters/generic/README.md)。

## 用户如何提供命盘

1. 已有四柱或完整排盘截图：直接上传，并说明性别、重点问题与希望查看的年份范围。
2. 没有命盘：可前往[问真八字在线排盘](https://pcbz.iwzwh.com/index.html#/paipan/index)，生成后上传完整截图。
3. 截图不清或被裁切：Agent 只追问影响判断的缺失项，不会猜测四柱或起运。

截图至少应包含：出生信息、四柱、藏干与十神、起运信息、大运列表。仓库不收录问真八字的截图、Logo 或界面素材；该文字链接不表示任何隶属、合作或背书关系。

![命盘截图应包含的信息](assets/chart-screenshot-guide.svg)

## 推荐提问方式与问答示例

以下示例均为 `synthetic` 虚构命盘/虚构经历，只展示路由与输出方式，不对应任何真实人物。

### 示例 1：第一次看命盘

**用户：** “请分析这个八字，先看整体。女命，四柱和大运见截图。”

**Agent 路由：** `xuanji-bazi → bazi-base`

**回答应包含：** 资料核验、四柱事实、日主旺衰、格局、调候病药、用忌、关键干支关系、当前大运简评；感情/事业/财富只各给一行总纲，不默认展开逐年断语。

### 示例 2：静态感情模式

**用户：** “在已经分析过原局的前提下，我的感情模式和容易冲突的点是什么？”

**Agent 路由：** `xuanji-bazi → bazi-evidence → bazi-relationship`

**回答应做到：** 区分配偶星、夫妻宫和现实条件；给出一个主判断及反向证据。没有既存恋爱链时，夫妻宫受冲只能说明私人生活或居住安排受扰，不能直接说“会分手”。

### 示例 3：问具体年份是否结婚

**用户：** “2028 年会不会确定恋爱关系或结婚？”

**Agent 路由：** `xuanji-bazi → bazi-evidence → bazi-timing → bazi-relationship`

**回答应做到：** 先锁定主应人物，再评估配偶星、夫妻宫、大运和流年的共同证据；区分“遇见、开始交往、公开/同居、订婚/领证”。若既存关系、人物星或夫妻宫条件不足，只能降级为机会或接触，不会伪装成婚姻完成。

### 示例 4：事业与离职

**用户：** “我 2027 年是升职、换岗，还是会离职？”

**Agent 路由：** `xuanji-bazi → bazi-evidence → bazi-timing → bazi-career`

**回答应做到：** 将官杀区分为上级、单位制度或职位事务；先确认是否已有岗位链。食伤得力、日主有根并主动制官，才偏向本人提出辞职；官杀压身、单位宫受冲且印比无救，才偏向被迫离开。

### 示例 5：财富问题

**用户：** “我的财运模式怎样？2028 年会不会破财？”

**静态路由：** `xuanji-bazi → bazi-evidence → bazi-wealth`

**年份路由：** `xuanji-bazi → bazi-evidence → bazi-timing → bazi-wealth`

**回答应做到：** 解释收入、客户、项目、消费或父亲事务的竞争裁决；区分签约、开票、回款与资金留存。财星出现不等于钱已经到账，也不提供投资收益承诺。

## 输出标准

重要判断必须给出：结论、命理依据、推演过程、反向证据、裁决理由、成立条件、置信度与可核验方式。按年份分析时，每年只保留一个主应事件，最多一个同期副应和一个条件性次应，并标明事件阶段、人物、诱因、主动方、结果和证伪标准。

## 开发与验证

```powershell
uv sync --extra dev
uv run ruff check .
uv run pytest
uv build
```

贡献规则、内容来源与第三方声明将在后续文档中补齐。欢迎提交 synthetic 示例、可追溯规则来源和测试；请勿提交真实命盘、姓名、生日、聊天记录或第三方界面素材。

## 许可证

[Apache-2.0](LICENSE)。
