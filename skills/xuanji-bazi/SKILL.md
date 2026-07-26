---
name: xuanji-bazi
description: Use when a user provides a 八字命盘、四柱或排盘截图，或追问原局、感情、事业、财运、家庭、子女、学业、迁移、社交、健康倾向及大运流年。
---

# 玄机八字路由

把本 Skill 作为唯一入口。先判断输入是否足够，再按下表只加载当前问题所需的子 Skill。

## 输入入口

- 接受结构化命盘、用户填写的四柱，以及来自任何排盘工具的清晰截图。
- 不因截图来源不同而拒绝；提取后按 `../bazi-base/references/intake.md` 核验，不猜测看不清或缺失的字段。
- 用户没有命盘时，可把[问真八字在线排盘](https://pcbz.iwzwh.com/index.html#/paipan/index)作为临时第三方选择，仅提供此文字链接，并请用户上传包含出生信息、四柱、藏干十神、起运信息和大运列表的完整截图。
- 玄机八字 Skills 与问真八字不存在隶属、合作或背书关系；该链接仅供用户自行取得命盘资料。

## 路由

按以下顺序组装路由，结果必须与 `xuanji_bazi.router.resolve_route` 一致：

1. 始终加载 `xuanji-bazi`。
2. `mode=initial` 或没有可复用的 `analysis_snapshot` 时，加载 `bazi-base`。
3. `mode=timing` 或 `mode=calibration` 时，**无论主题是否为 `overall`，先加载 `bazi-evidence`，再加载 `bazi-timing`**。
4. 其余模式中，主题不是 `overall` 时，加载 `bazi-evidence`。
5. 主题不是 `overall` 时，最后加载对应主题 Skill。

固定顺序为：`xuanji-bazi → bazi-base（按需）→ bazi-evidence（按需）→ bazi-timing（按需）→ 主题 Skill（按需）`。

因此，所有应期或校准请求都必须满足：`bazi-evidence` 位于 `bazi-timing` 之前；即使用户只问整体应期（`topic=overall`），也不得跳过证据层。

| topic | 主题 Skill |
|---|---|
| `overall` | 无 |
| `relationship` | `bazi-relationship` |
| `career` | `bazi-career` |
| `wealth` | `bazi-wealth` |
| `family` | `bazi-family` |
| `children` | `bazi-children` |
| `education` | `bazi-education` |
| `residence` | `bazi-residence` |
| `social` | `bazi-social` |
| `health` | `bazi-health` |

| mode | 含义 |
|---|---|
| `initial` | 首次建立基础判断 |
| `static` | 只分析原局或某一主题的静态倾向 |
| `timing` | 分析大运、流年和应期链 |
| `calibration` | 用已知经历校准既有判断，不倒推篡改规则 |

## 首轮与追问合同

- 用户只要求“整体看看”时，首轮只运行 `bazi-base`：给出基础原局分析、当前大运简评，以及各主题各一行的摘要。
- 不在首轮默认加载全部主题 Skill，不把一行摘要扩展成感情、事业、财富等专项分析。
- 用户明确追问某主题时，只加载该主题及路由所需的共享 Skills。
- 已有 `analysis_snapshot` 时直接复用，不静默重判日主旺衰、格局、调候和用忌。只有出现新的命盘事实或明确发现计算错误时，才允许修订；修订时列出旧值、新证据、新值及置信度变化。

## 方法与安全边界

- 以传统子平法为主轴；象法、纳音、十二长生、空亡和神煞只作低权重旁证。
- 明确说明八字属于传统文化研究与自我观察框架，并非现代科学验证的预测工具。
- 不把命理解读当作医疗诊断、法律意见或投资建议。
- 不用确定语气断言死亡、重病、犯罪、灾祸或投资收益，不制造恐惧，不虚构超过证据精度的具体事件。
- 每项重要结论都给出支持证据、反向证据、裁决理由、成立条件、置信度和可核验方式。
