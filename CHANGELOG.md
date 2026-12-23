# Changelog

格式参考 Keep a Changelog；日期为本地日期。

## [1.8.0] - 2026-12-23

项目画像机制（用户拍板）：流程骨架与语言/项目绑定解耦，bot-workflow 正式支持 .NET 项目（HiStore JSLS）。

- `profiles/`（新目录）：画像机制——flows 骨架保持语言无关，分层落点/构建命令/规范底线/TAPD/提交规范等项目事实下沉到 `profiles/<project>.md`；README 含新项目接入最小模板；
- `profiles/hishop-java.md`（新）：千金4.0 Java 画像（承接原 flows 内嵌的仓职责、api/core/dao/server 落点、Spring 构造器纪律、JDK8 底线、Maven 定向构建、jar 判包特征、前端三仓路由与 Apifox 契约）；
- `profiles/hishop-jsls.md`（新）：HiStore JSLS .NET 画像（四层落点、Resolve/注入纪律与循环依赖、check.sh 唯一验证入口、dotnet test 定向测试、TDD 强制范围、gitmoji 提交、TAPD 38179520 只修名下）；
- `flows/backend-dev.md`：阅读入口/模块分析/落点/硬规/定向构建五处改画像引用，语言绑定内容迁出；
- `flows/bugfix.md`：定向测试命令、测试对接人两处改画像引用；
- `flows/verification.md`：规范检查、判包产物特征两处改画像引用；
- `flows/frontend.md`：框架路由、契约文档、发版顺序三处改画像引用；
- SKILL.md / README.md：开工前置加「先读当前项目画像」，路由表与目录结构同步；
- `rules/lessons.md` 历史判例不动（只追加纪律），新判例注明适用项目。

## [1.7.0] - 2026-12-23

测试流程与效率专项（req-024 全流程实战检验输出）：通道地基前置、时间盒降级、脚本结构化——GUI 轮最大效率损耗（通道工程侵占断言时间）成文为硬纪律。

- `flows/testing.md`：新增「GUI 通道地基检查=开工第 0 步」（30 秒四项探测：服务端口/信任开关/单实例单安装/automator 连通探针；地基项登记为状态型环境资产）+「通道时间盒」（修复尝试限 10 分钟，超限降级人工目检清单，清库/双验证/判定/回填由测试角色接手）+「用例脚本结构化纪律」（数据驱动禁 patch 生成物）；
- `rules/lessons.md`：新增三判例——开发者工具双安装错配识别特征与解法、测试通道时间盒、用例回填脚本数据驱动纪律。

## [1.6.3] - 2026-12-23

用例与环境强关联机制（用户定硬要求）：环境配置做全局前言只在小需求碰巧可用，大需求/多环境必脱节。

- `flows/testing.md`：粒度标准升级为「粒度+环境关联标准」五条——原三条（环境准备章节/步骤引用资产/验证点写明）保留，新增：环境资产编号化 ENV-xx（操作型/数据型/**状态型**）、用例必带「环境依赖」列（可汇总准备清单、可反查影响）、环境场景=ENV 组合（SC-xx，同一用例跨场景预期分支）；判例原型升级为 req-024 用例 v3（18资产+3场景+31用例）。

## [1.6.2] - 2026-12-23

小程序用例粒度标准（用户定硬要求）：小程序域用例步骤必须写到「工具可照做」粒度。

- `flows/testing.md`：新增「小程序用例粒度标准」——公共工具操作抽环境准备章节（构建/导入登录/编译模式配置表含 scene 编码规则/通用验证法含 SQL 原文与坑位）、用例步骤引用模式名+参数原文禁模糊动词、验证点写明面板名/请求名/字段名；判例原型=req-024 分享来源用例 v2。

## [1.6.1] - 2026-12-23

DeskDive 实战反馈两连修：人机使用权交接信号（结束必弹框）+ UI 级验证询问制（人工决定跑不跑）。

- `rules/gui-ops-safety.md`：新增 §四「开始/结束双信号」——自动化开始前对话明示范围，收尾必发桌面弹框+对话消息双信号，物理接管暂停即收手禁 stop 硬拉（判例支撑）；
- `flows/bugfix.md`：新增 §六「UI 级验证询问制」——UI 测试默认不自动执行、修复收尾询问人工决定；逻辑型/紧急单默认跳过，展示/渲染类建议跑仍由人工拍板，工单明示优先；
- `flows/verification.md`：UI 检查点前置询问制引用，不跑时人工目检清单兜底不变；
- `rules/lessons.md`：追加两条 DeskDive 判例（物理接管暂停禁 stop 硬拉/结束双信号弹框纪律）。

## [1.6.0] - 2026-12-23

DeskDive 从「能看」深化到「会动」：GUI 操作安全纪律成文（三档授权制），操作级用法与小程序场景补齐。

- `rules/gui-ops-safety.md`（新）：三档授权（只读默认授权/写入须工单明示「范围=XXX」/禁做档一次一句单条明示）+ 写操作前后成对留痕 + 盲操作禁令（读屏流不在位即中止序列）+ 宿主示例；
- SKILL.md 路由表新增「GUI 截图/点击/键盘操作」行；
- flows/verification.md：act→observe 交互达态链（操作→截图→断言，写入档验态须授权）；
- flows/testing.md：交互步骤三档授权 + 小程序域（微信开发者工具截图断言同口径，上传/发版禁做）；
- flows/frontend.md：开发者工具逐页截图自检（编译预览只读档，上传/发版禁做档）；
- flows/bugfix.md：UI 图证统一归 `.tmp/verify-<单号>/`。

## [1.5.0] - 2026-12-23

新增「UI 图证」方法论：GUI 自动化以**可选能力槽**入框架——各宿主（DS Bot=deskdive-mcp / Grok=原生桌面操作 / CLI 类=视通道）各自实现，无通道一律降级人工目检；工具名不进方法论正文。

- SKILL.md 贯穿纪律「证据导向」追加证据类型：UI 级断言=截图留痕（通道可用时；不可用降级人工并标注）；
- flows/testing.md §五：UI 级项按通道有无两档执行，UI 项纳入第六章三档管理；
- flows/verification.md 第6步：UI 检查点「截图+断言描述」入报告，人工目检保留为无通道兜底；
- flows/frontend.md：交付自检增补（build 后截图自检，可选增强）+ 页面层通道化增注；
- flows/bugfix.md：UI 类 BUG 交付附「修复前/修复后」对比图证；
- kits/project-bootstrap/bootstrap-sop.md ④ 降级对照表新增「桌面 GUI 操作/截图证据（可选）」行；
- rules/lessons.md 追加判例：DeskDive terminated 排障（读屏流依赖）。

## [1.4.0] - 2026-12-22

新增「用例进场时点」方法论（测试班起草，总管审核入库）——用例环节从靠自觉转为硬规则。

- `flows/testing.md` 新增第六章：进场锚点（AC 交接=开工令，与开发并行）/ 提测前下限（提测后出用例=破例须登记）/ 档位三档（全量·增量·最小集，对应 ai-qa-prd-workflow full·generation-only+execution-only·smoke-only）/ 无 AC 硬闸（判阻塞上报回溯，出口仅三种，禁止静默跳过）；
- `kits/fde-intake/fde-intake-sop.md` 第⑥步增补时序锚点一行，与 testing.md 六章互引。

## [1.3.0] - 2026-12-22

新增 project-bootstrap 开工套件：新项目可复制性收官——导入仓 + 照清单走到 = 作战状态（方法论层齐备，岗位经角色映射表换算）。

- `kits/project-bootstrap/bootstrap-sop.md`：五节开工 SOP（T+0 六决策 / 目录规划含「规格体例只一套」红线与千金反例 / 班底配置含通用角色↔DS Bot 角色映射表 9 行与最小·标准两档裁剪 / 宿主接入降级对照 DS Bot·Grok·Devin 三列 / 升级条款五步进化回路）；
- `kits/project-bootstrap/index-template.md`：需求索引空表模板（七列域总表+三值口径判定+已知未知带证据格式），千金索引为填好的示范样本引用；
- SKILL.md 路由表新增「新项目开工/框架首次导入」一行。

## [1.2.0] - 2026-12-22

fde-intake kit 规则落定版：四处流程占位符经用户拍板（全甲）回填，kit 从「含待拍板占位」转「规则齐备可用」。

- 编号规则：新规格沿用 xueguo req- 递增，specs/ 旧编号引用强制带 `specs/` 前缀；
- 权威源规则：clarify-log+变更记录表齐全的 spec 为权威口径源，无治理件落点须先补治理再引用；
- specs/ 库：只读封存为历史规格库，引用其口径一律按「待澄清」对待；
- openspec：退役封存（存量项目由总管/产品岗执行迁移，本仓只固化规则）；
- README §四 占位符索引表改「已拍板结论表」；SOP 第①②⑤步口径同步。

## [1.1.0] - 2026-12-21

新增需求工程线（FDE intake kit），来源：千金项目维护期方法论提炼（总管审核入库）。

- `kits/fde-intake/` 七件：README（总览+兼容性说明）、五份模板（spec 骨架 / clarify-log / 澄清问题清单 / AC 可测化写作规范含 4 正例 5 反例 / 变更记录表）、`fde-intake-sop.md`（需求原话→查重→编号澄清→拍板门→spec 三件套→AC 交接测试班，六步各带过门判据）；
- SKILL.md 路由表新增「需求原话→澄清→规格」一行；
- 已知待拍板占位符 4 处随 kit 入库（编号规则/权威源/openspec 处置/specs 库治理），拍板后回填升版。

## [1.0.0] - 2026-12-17

初版。内容来源：DS Bot 千金团队 2026-12 月实战批次（秒杀营销 REQ-021、互斥口径 D-10、组合价专项、PRD V1.3 小程序测试战役等）的调度、开发、修BUG、验证、前端、测试六线沉淀。

- SKILL.md 入口路由 + 五条贯穿纪律；
- flows 六篇：dispatch-sop / backend-dev / bugfix / verification / frontend / testing；
- rules/lessons.md 判例台账 v1（28 条，含 DB 直查双 id 列陷阱、同形字符值、判包纪律、夹具核对、零残留、三态判定、双版评论、并行提交夹带、脚本化改码两坑、m2 构件互踩等）；
- templates/reports.md 报告模板集（开发四项/修BUG四项/验证三项/人工目检清单/双版评论/状态表）；
- scripts 探针模板与安全边界；
- INSTALL.md 四类宿主安装法（DS Bot / 通用 skills 目录 / Grok / Devin）。
