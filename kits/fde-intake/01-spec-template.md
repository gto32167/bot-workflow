# 模板 01 · spec.md 骨架（req-021 体例）

> **出处**：结构逐节对应 `xueguo-projects\qianjin-3.0\tasks\req-021-seckill-marketing\spec.md`（222 行），出处以 `← req-021 spec.md §章节（行号）` 标注。使用时删除注释行，`{{}}` 为占位符。

---

```markdown
# REQ-{{编号:待拍板}} {{需求名称}}规格

> 规格状态：draft → confirmed（{{已确认范围}}）；记录人：{{产品A}}。
> 需求来源：{{访谈纪要/TAPD 单号/一线反馈原话的存档路径}}；需求原话全文见 requirements 母文件，口径以本规格与 clarify-log.md 为唯一事实来源。
> 口径优先级（2026-12-14 团队纪律）：PRD 已停止维护；PRD 与本规格不一致处，以本规格及 clarify-log.md 决策表（D-xxx）为准，被覆盖的 PRD 原文保留并标注「被 D-xxx 覆盖」，变更历史见文末「规格变更记录」。
> ← req-021 spec.md L1-5 头部

## Problem Statement

{{一段话：这个需求解决什么业务问题、现状为什么不行、不做会怎样}}
← req-021 spec.md §Problem Statement（L7）

## 现状盘点（{{日期}} 源码核对）

{{可选节：涉及仓/表/既有链路的盘点结论；纯新需求可省}}
← req-021 spec.md §现状盘点（L11）

## Success Metrics

{{可度量的成功判据 1-3 条}}
← req-021 spec.md §Success Metrics（L35）

## User Stories

### US-1 {{角色}}能{{做什么}}（Priority: P1）
{{故事正文：谁、在什么场景、要什么结果、为什么}}
← req-021 spec.md §User Stories（L44）

## Functional Requirements

### FR-001 {{功能域名称}}
- {{业务语言写的规则，一条一行；每条规则末尾用【】标注口径来源：拍板日期、拍板人、D-xxx、TAPD 单号}}
- {{被后续拍板覆盖的原口径保留原文并标注：【PRD 原文，被 D-009 覆盖：改为……】}}
← req-021 spec.md §Functional Requirements（L51）；覆盖标注法见 FR-010（L131）

### FR-002 …（按域编号递增）

## 规格变更记录（本规格为需求唯一事实来源，PRD 已停止维护）

> 约定：任何口径变更（用户/产品/测试拍板、缺陷单定性）落地时，必须同步更新本规格对应 FR/AC 与 clarify-log 决策表，并在下表登记日期、来源、变更内容。
← req-021 spec.md §规格变更记录（L143-145），表体模板见 kit 05

| 日期 | 来源 | 变更 | 落点 |
| --- | --- | --- | --- |

## Acceptance Criteria

- AC-001：{{一条可独立验证的行为断言；写法遵守 kit 04《AC 可测化写作规范》；口径来自决策表的标注 D-xxx}}
← req-021 spec.md §Acceptance Criteria（L175-193）

## Non-Goals

- {{明确不做的事；挂账现状（暂不处理但已知）也写在这里并标注 D-xxx}}
← req-021 spec.md §Non-Goals（L195-203）

## Constraints

- {{技术/合规/依赖约束}}
← req-021 spec.md §Constraints（L205）

## Verification Evidence Plan

- {{验证证据计划：哪些 AC 由什么手段验证（接口级/UI 级/并发模拟/回归对照）}}
← req-021 spec.md §Verification Evidence Plan（L214）
```

---

## 使用纪律（从 req-021 实践提炼）

1. **最小三件套**：spec.md + clarify-log.md + 本文件内变更记录表；contracts/impact/tasks/verify 按需增配（req-021 为 13 件套全配）。
2. **口径溯源**：FR 每条规则末尾【】标注口径来源；被覆盖口径保留原文+「被 D-xxx 覆盖」标注，不删原文（req-021 FR-010、AC-003 演示了这一写法）。
3. **拍板前状态恒为 draft**：confirmed 只能在用户拍板门（SOP 第 4 步）通过后改。
4. **同需求多落点时**，在本文件头部加一行：`权威源：{{权威源:待拍板}}`（索引 v0 · U5，不擅自定论）。
