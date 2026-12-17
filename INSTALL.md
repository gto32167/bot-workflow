# INSTALL —— 各宿主安装方法

## DS Bot / DSH（能力导入）

方式A（推荐，团队共享）：让拥有能力的 Bot 用 `save_capability`（kind=skill）把 `SKILL.md` + 需要的 `flows/*.md` 合成技能内容导入，挂到对应角色；更新时重新 save 即可，挂载角色从下一条消息自动生效。
方式B（工作区技能）：clone 本仓到工作区，把 `SKILL.md` 所在目录放入 `.agents/skills/bot-workflow/`，Agent 通过技能目录发现并按需读取 `flows/`。

## 通用 Agent（Cursor / Claude Code / ZCode / 其他支持 .agents 或 .claude skills 的宿主）

```bash
git clone https://github.com/gto32167/bot-workflow.git <宿主技能目录>/bot-workflow
```

宿主扫描到 SKILL.md 后按需加载；更新 = `git pull`。

## Grok / 网页对话型 Bot（无文件系统）

把以下文件全文按顺序拼成一个知识文档（或分条贴进 System Prompt / 项目知识库）：
`SKILL.md` → 对应工序的 `flows/*.md` → `rules/lessons.md` → `templates/reports.md`。
无执行环境的 Grok 只能做静态复核（读码分析、方案评审），判包/探针/造数等需要 shell 的步骤做不了——按 `flows/verification.md` 的结论口径，其输出标「静态复核，未实证」。

## Devin / 有沙箱执行环境的 Agent

1. 把本仓挂为 knowledge/repo（或在其工作目录 clone）；
2. 开工指令里写明：「先读 bot-workflow/SKILL.md，按工序读对应 flows 文件，报告按 templates 格式」；
3. 凭据经 Devin 的密钥机制注入（对应 probe_template.py 的环境变量），不进对话。

## 更新与版本

- 更新：`git pull` + 按宿主重导入/重新加载；
- 版本钉扎：需要稳定基线的宿主 checkout 对应 `vX.Y.Z` tag；
- 外部 Bot 产出的新判例回流：交给调度（本仓管理员）审核后 commit——外部经验不经审核不入台账。
