# 项目画像 —— 千金4.0（HiStore Java 多仓工作区）

> 工作区：多仓聚合，HiStore-gw/base/trade/order/report/starter 等仓。Java + Spring Boot + Maven 多模块。权威细则=各仓 AGENTS.md 与工作区技能（xueguo-workflow 路由），冲突以仓内为准。

## 阅读入口

理解模块职责第一入口：各仓 `docs/analysis/*.md`。

## 仓职责（受影响模块分析用）

| 仓 | 职责 |
|----|------|
| gw | 网关聚合 |
| base | 用户权限平台配置 |
| trade | 商品营销购物车预下单 |
| order | 订单支付售后 |
| report | 报表 |
| starter | 父 POM 公共组件 |

## 模块内落点

契约/DTO/枚举→`api`；业务规则/编排→`core`；持久化→`dao`；装配启动→`server`；≥2 场景明确复用才沉淀 common/starter。契约定义放 api，不进 core/dao；业务规则不进 util/security/server。

## 代码规范底线

- JDK 8 语法（禁 var 等高版本语法）；
- 注释/日志中文 UTF-8 无乱码无占位符，新增类/方法/字段必须有注释；
- 禁魔法值：常量入常量池类并注明用途；
- 方法入参与返回值非空校验；核心方法出入参打日志；
- **禁删代码**——确需删除必须单独说明原因并报备。

## 构造器/注入纪律

Spring 托管类只保留唯一生产构造器（构造器注入表达必需依赖）；测试侧用工厂/Mockito 注入，不得反向推动生产类加重载构造器。

## 构建与定向测试

- 在具体子仓内执行 Maven，禁在工作区根目录构建；
- 定向编译/测试：`mvn -pl <module> -am`（编译）、`mvn -pl <module> -am -Dtest=<类名> test`；
- 全量测试遇存量失败：按当前 HEAD 建干净 worktree 复跑归因（`flows/backend-dev.md` §三口径）。

## 判包特征

jar 类特征（新类/新方法在 jar 中的存在性）+ 服务日志特征。

## 前端与契约

- 前端三仓（管理端 pc-vue / 商家端 pc-vue / 商城 uni-app）内置 fe-agent-workflow 框架，经工作区根 `.agents/skills/histore-*-frontend` 适配技能路由，禁绕过框架直写；
- 接口契约变更同步刷新 Apifox 导入文档（`docs/apifox/*.zh.openapi.json` + mock 示例）；
- 发版顺序典型：后端 trade 先发，admin-pc 后发。

## TAPD 与提交

- TAPD workspace：35080558；
- 流转 resolved 时处理人改测试对接人：项目部测试田雪奎；
- commit：`fix(模块): 描述（TAPD-单号）` / `feat(模块): 描述`；只本地 commit，禁 push / merge / amend；
- 测试目录被 .gitignore 忽略的仓：grep/git log 搜不到测试文件须直查文件系统；提交测试须 `git add -f`。
