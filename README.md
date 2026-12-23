# bot-workflow —— 千金团队作业流程包（跨 Bot 可移植）

**定位**：DS Bot 千金团队（总管调度 + 开发A/B/C + 改BUGA/B/C + 验证BUGA/B/C + 前端A/B + 测试A/B/C）实战沉淀的作业流程、判例台账与报告模板。**模型无关、宿主无关、项目无关**——流程骨架不带语言/项目绑定，技术事实（分层落点、构建命令、规范底线、TAPD/提交规范）由项目画像 `profiles/<project>.md` 承载；任何能读 markdown 和执行命令的 Agent（DS Bot、Grok、Devin、Cursor、Claude Code 等）装上即可按同一套规程干活、产出格式一致的报告。

## 目录结构

```
├── SKILL.md               # 入口路由：接什么活读哪个文件
├── flows/                 # 作业规程（按角色/工序拆分，语言无关骨架）
│   ├── dispatch-sop.md    #   调度与派单标准（原子任务、四要素、负载均衡、双轨汇报、闭环）
│   ├── backend-dev.md     #   后端开发（影响面分析、仓规要点、Xueguo 状态机）
│   ├── bugfix.md          #   BUG 修复（四项报告、三假说判别、根因先行、交付闭环）
│   ├── verification.md    #   独立验证 + 发版后复测六步（判包/基线对比/边界/回归/清理/流转）
│   ├── frontend.md        #   前端协作（框架路由、目检清单、提交通道）
│   └── testing.md         #   测试班作业（三态判定、规则台账、造数清理）
├── profiles/              # 项目画像（语言/构建/规范/TAPD 等项目事实，骨架与项目解耦）
│   ├── README.md          #   画像机制与新项目接入模板
│   ├── hishop-java.md     #   千金4.0（Java/Spring 多仓聚合）
│   └── hishop-jsls.md     #   HiStore JSLS（.NET 10 DDD 单仓）
├── rules/
│   └── lessons.md         # 判例台账【只追加，一条=日期+来源单号+规则】——本仓持续成长的主体
├── templates/
│   └── reports.md         # 报告模板集（开发四项/修BUG四项/验证三项/目检清单/双版评论）
├── scripts/
│   ├── README.md          # 脚本使用说明与安全边界
│   └── probe_template.py  # 只读探针模板（凭据全部走环境变量占位）
├── INSTALL.md             # 各宿主安装方法（DS Bot / .agents-skills 宿主 / Grok / Devin）
└── CHANGELOG.md
```

## 快速开始

1. 按 `INSTALL.md` 把本包装进你的宿主（DS Bot 用能力导入，通用 Agent 放 skills 目录，Grok/Devin 喂知识文件）。
2. Agent 接活时先确认项目并读 `profiles/<project>.md` 画像，再读 `SKILL.md` 路由，按工序读对应 `flows/*.md`。
3. 产出报告按 `templates/reports.md` 的固定格式——跨 Bot 产出格式一致，验收方不换脑子。

## 维护规则（持续成长机制）

- **单一事实源**：本仓是唯一事实源，各宿主装的是副本；更新 = `git pull` + 按宿主重导入。
- **判例台账只追加**：新判例写 `rules/lessons.md`，一条 = `[日期][来源单号] 规则：…`，禁止改写历史条目（规则废弃就新增一条废止说明）。
- **入库权**：任何角色/外部 Bot 的新经验先汇报给调度（总管），由调度审核后 commit 入库并写 CHANGELOG——防止未核验的经验污染台账。
- **版本**：`main` 分支 + `vX.Y.Z` tag；外部宿主可钉版本。

## 永不进库的内容

- 任何凭据：token、密码、数据库连接串、TAPD/API key（脚本一律用 `<占位符>` 或环境变量）；
- 任务态数据：工单状态、TAPD 单生命周期、临时产物；
- 内网地址与账号：测试环境基址、账号名用占位符（如 `<TEST_BASE_URL>`、`<TAPD_WORKSPACE_ID>`）。

## 版本

当前 `v1.8.0`（2026-12-23），演进见 `CHANGELOG.md`；稳定基线 checkout 对应 `vX.Y.Z` tag。
