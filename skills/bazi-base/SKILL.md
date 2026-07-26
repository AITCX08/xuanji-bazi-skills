---
name: bazi-base
description: Use when a 八字命盘需要首次核验，或尚未建立可复用的原局、旺衰、格局、调候、用忌与当前大运基础快照。
---

# 八字基础分析

建立后续所有主题共用的基础事实与 `analysis_snapshot`。严格按顺序执行，不先看神煞，不先套人生事件。

## 必读参考

依次完整读取：

1. [资料核验与输入裁决](references/intake.md)
2. [原局结构裁决](references/original-structure.md)
3. [基础输出与快照合同](references/output-contract.md)

使用 `../../schemas/chart-input.schema.json` 规范输入事实，使用 `../../schemas/analysis-snapshot.schema.json` 检查最终快照。

## 执行顺序

1. 核验输入来源、历法、时刻、地点、排盘规则和四柱可读性。
2. 输入不足或互相矛盾时，列出最关键的缺失项并停止，不凭空补齐。
3. 输入可用后，依次裁决原局事实、日主旺衰、格局、调候病药和用忌。
4. 记录关键合冲刑害破，但区分“存在关系”和“满足合化条件”。
5. 按基础输出合同给出当前大运简评与各主题一行摘要。
6. 生成符合 Schema 的 `analysis_snapshot`，把分歧、低置信项和待核验资料写入 `unresolved`。

## 停止条件

完成基础输出和 `analysis_snapshot` 后立即停止。只有路由明确同时包含某个主题 Skill 时，才继续进入该主题；不得自行展开感情、事业、财富、家庭、子女、学业、迁移、社交或健康专项，也不得在基础层生成逐年事件硬断。

