# FDE 需求 intake 模板包（fde-intake-kit）· 兼容性说明

- **产出**：产品A（FDE 需求工程·规格设计）
- **日期**：2026-12-21
- **提炼来源**：`xueguo-projects\qianjin-3.0\tasks\req-021-seckill-marketing\`（13 件套旗舰实例）+ 职责链纪律（12-21 用户拍板）+ 12-14 团队纪律（规格唯一事实来源）
- **状态**：草稿 v0。入 E:\bot-workflow 仓前须经总管审核，入库 commit+tag 由总管把关；本轮不碰 git。

## 一、kit 文件清单

| 文件 | 内容 | 主要出处 |
|---|---|---|
| `01-spec-template.md` | spec.md 骨架模板（含 FR/AC/变更记录表占位） | req-021 `spec.md` 全文结构（L1-222） |
| `02-clarify-log-template.md` | clarify-log.md 格式模板（决策表+遗留开放点） | req-021 `clarify-log.md`（L1-53） |
| `03-clarify-questions-template.md` | 澄清问题清单模板（一轮编号提问、附推荐答案） | req-021 D-033 方案甲乙式拍板；req-022 草案 ⚠️Q1-Q5 开口格式 |
| `04-ac-writing-standard.md` | AC 可测化写作规范（含正反例） | 正例取自 req-021 `spec.md` AC-001~017（L175-193）；反例自造对照 |
| `05-change-log-template.md` | 变更记录表模板（日期/来源/变更/落点四列） | req-021 `spec.md` L143-173 |
| `fde-intake-sop.md` | FDE 需求 intake 六步 SOP | 职责链（12-21 用户拍板）+ req-021 全周期实践 |

## 二、与其他规格体系的关系（兼容性）

### 1. 与 xueguo req-* 体例（本 kit 的母体）

- 本 kit 直接从 xueguo req-021 体例提炼，**新规格默认按本 kit 产出**，落 `xueguo-projects\<项目>\tasks\req-XXX-slug\`（spec.md + clarify-log.md + 变更记录表为最小三件套；contracts/impact/tasks/verify 按需增配，体例见 req-021 13 件套）。
- requirements 母文件（如 `requirements\req-021-seckill-marketing.md`）保留原样：母文件放需求原话与拆解，规格口径以 tasks 下 spec 三件套为唯一事实来源。

### 2. 与 specs/ 编号库（speckit 体例，001-034）

- 现状（索引 v0 · U1）：specs/ 全库 34 件均**无变更记录表、无 clarify-log**，12-14「规格唯一事实来源」纪律在该库整体缺位；本 kit 不向 specs/ 库新增内容。
- 查重时仍必须扫 specs/（其 001-034 覆盖订单/履约/支付等多个活域），命中即引用其路径与结论，但**口径冲突时以带治理件（clarify-log+变更记录）的 spec 为准**。
- specs/ 库与 xueguo req-* **同号不同域（索引 v0 · U3）**：引用编号时必须带体系前缀（`specs/021` vs `req-021`）。新规格编号规则：`{{编号规则:待拍板——沿用 xueguo req-递增 或 开新前缀}}`，模板中以占位符出现，不擅自定论（见 §四）。

### 3. 与 openspec（changes/specs 结构）

- 现状（索引 v0 · U6）：openspec 体系自 2026-06-15 后无归档记录，archive 与 specs 均为空，属空转状态。
- 本 kit 不默认走 openspec；存量 `fix-rider-cart-max-buy-quantity` 变更按原体系保留。openspec 是否退役/归档 `{{openspec处置:待拍板}}`。

### 4. 与 Apifox / TAPD

- spec 中接口契约变更须回流 Apifox（gw 契约走 gw-apifox-docgen 流程，见 req-023 spec 治理条款）；缺陷定性拍板引用 TAPD 单号写入 clarify-log 决策表「来源」列。
- BUG 验证流转 TAPD 时处理人改「项目部测试田雪奎」（12-12 团队纪律），与本 kit 不冲突。

## 三、适用边界

- 本 kit 只管「需求原话 → spec 三件套 → AC 交测试班」这一段（SOP 六步）；实施/验证/发布阶段用各班既有流程，不在此重复。
- 拍板门前不出终稿、不派实施（12-21 职责链硬约束，SOP 第 4 步门禁）。

## 四、待拍板占位符索引（不擅自定论）

模板中出现的 `{{...:待拍板}}` 占位符，均对应索引 v0 已知问题，须用户拍板后回填并登记变更记录表：

| 占位符 | 对应索引 v0 问题 | 说明 |
|---|---|---|
| `{{编号规则:待拍板}}` | U3/U4（双体系撞号、req-018 双规格） | 新规格编号采用什么前缀与递增规则 |
| `{{权威源:待拍板}}` | U5（多落点权威源不清） | 同一需求五套落点时以哪份为准 |
| `{{openspec处置:待拍板}}` | U6（openspec 空转） | openspec 体系退役、归档或维持 |
| `{{specs库治理:待拍板}}` | U1（specs/ 全库无变更治理） | 存量 34 件是否补治理件、由谁补 |

## 变更记录

| 日期 | 来源 | 变更 | 落点 |
|---|---|---|---|
| 2026-12-21 | 总管工单（第二单：模板包+流程固化） | 创建 fde-intake-kit v0（草稿，待总管审核后入 bot-workflow 仓） | 本文件及 kit 全部模板 |
