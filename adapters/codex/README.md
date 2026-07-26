# Codex 安装适配器

`xuanji-bazi-skills` 只复制 `skills/catalog.yaml` 登记的 Skill 目录，不修改
Codex 配置文件。目标目录优先使用 `$CODEX_HOME/skills`；未设置
`CODEX_HOME` 时使用 `~/.codex/skills`。

## 先预览

```powershell
xuanji-bazi install codex
```

输出以 `PREVIEW` 开头时没有写入文件。

## 确认后安装

```powershell
xuanji-bazi install codex --apply
```

仅在 13 个 Skill 全部复制成功后，命令才会输出各项 `APPLIED` 结果。若目标
Skill 已存在，安装器会先把它改名为：

```text
<skill-name>.bak-<UTC时间戳>
```

例如：`xuanji-bazi.bak-20260726T083000Z`。

## 检查状态

```powershell
xuanji-bazi doctor --agent codex
```

## 卸载或恢复旧版

本项目不会自动删除用户文件。先关闭正在使用这些 Skill 的 Agent，再手动移走
当前目录，并把需要恢复的备份改回原名：

```powershell
Move-Item "$env:CODEX_HOME/skills/xuanji-bazi" `
  "$env:CODEX_HOME/skills/xuanji-bazi.uninstalled"
Move-Item "$env:CODEX_HOME/skills/xuanji-bazi.bak-20260726T083000Z" `
  "$env:CODEX_HOME/skills/xuanji-bazi"
```

若未设置 `CODEX_HOME`，请将示例路径替换为当前用户目录下的
`.codex/skills`。每个 Skill 的备份应分别恢复；确认无误后再自行清理
`.uninstalled` 目录。
