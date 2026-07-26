# Claude Code 安装适配器

`xuanji-bazi-skills` 只复制 `skills/catalog.yaml` 登记的 Skill 目录，不修改
Claude Code 配置文件。目标目录为 `~/.claude/skills`。

## 先预览

```powershell
xuanji-bazi install claude-code
```

输出以 `PREVIEW` 开头时没有写入文件。

## 确认后安装

```powershell
xuanji-bazi install claude-code --apply
```

若同名 Skill 已存在，安装器会先创建
`<skill-name>.bak-<UTC时间戳>` 备份，再复制新版本。

## 检查状态

```powershell
xuanji-bazi doctor --agent claude-code
```

## 卸载或恢复旧版

先关闭正在使用这些 Skill 的 Agent。以下示例只恢复根路由 Skill；其余 Skill
按相同方式逐个处理：

```powershell
$claudeSkills = Join-Path ([Environment]::GetFolderPath("UserProfile")) ".claude/skills"
Move-Item (Join-Path $claudeSkills "xuanji-bazi") `
  (Join-Path $claudeSkills "xuanji-bazi.uninstalled")
Move-Item (Join-Path $claudeSkills "xuanji-bazi.bak-20260726T083000Z") `
  (Join-Path $claudeSkills "xuanji-bazi")
```

确认恢复正常后，再自行清理 `.uninstalled` 目录；安装器不会自动删除备份。
