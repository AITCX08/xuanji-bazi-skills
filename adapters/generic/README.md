# 通用 Agent 安装适配器

通用模式适用于支持“一个 Skill 一个目录”的 Agent。必须显式提供目标目录，
安装器不会猜测第三方 Agent 的配置位置，也不会修改其配置文件。

## 先预览

```powershell
xuanji-bazi install generic --target "D:/my-agent/skills"
```

输出以 `PREVIEW` 开头时没有写入文件。

## 确认后安装

```powershell
xuanji-bazi install generic --target "D:/my-agent/skills" --apply
```

安装器只复制目录清单中登记的 13 个 Skill。若同名目录已存在，会先改名为
`<skill-name>.bak-<UTC时间戳>`。

## 检查状态

```powershell
xuanji-bazi doctor --agent generic --target "D:/my-agent/skills"
```

## 卸载或恢复旧版

先关闭正在使用这些 Skill 的 Agent。以下示例只恢复根路由 Skill；其余 Skill
按相同方式逐个处理：

```powershell
$targetSkills = "D:/my-agent/skills"
Move-Item (Join-Path $targetSkills "xuanji-bazi") `
  (Join-Path $targetSkills "xuanji-bazi.uninstalled")
Move-Item (Join-Path $targetSkills "xuanji-bazi.bak-20260726T083000Z") `
  (Join-Path $targetSkills "xuanji-bazi")
```

确认恢复正常后，再自行清理 `.uninstalled` 目录；安装器不会自动删除备份。
