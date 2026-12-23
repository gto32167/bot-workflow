# 项目画像 —— HiStore（Hishop_JSLS / JSLS 即时零售，.NET）

> 单仓。.NET 10 + DDD + CQRS + PetaPoco + MySQL + Redis。权威细则=仓根 AGENTS.md 与各层目录 AGENTS.md，冲突以仓内为准。

## 阅读入口

理解模块职责第一入口：`CONTEXT.md`（领域术语表）+ `docs/prd/<module>.md`（产品行为唯一真相）+ 目标层目录下 AGENTS.md；结算业务全貌 `docs/settlement-overview.md`。符号/调用链/继承一律 `rg -n` 定位后按区间 Read，不读整文件。

## 分层落点（受影响模块分析用）

| 目录 | 职责 |
|------|------|
| `1.Infrastructure/` | 缓存、事件、存储、Hangfire、PetaPoco |
| `2.Domain/` | 领域模型，按 `{Xxx}Domain` 分模块 |
| `3.Application/` | 应用服务、DTO、Handler、QueryService |
| `4.UI/` | API 控制器 |
| `6.Client/` | 前端 6 端（命令/代理/坑点见其 AGENTS.md） |
| `tests/` | xUnit：Domain.{Xxx}.Tests / Application.{Xxx}.Tests / WebUI.Tests / Infrastructure.Tests |

- 层间引用方向由 `check.sh arch layer-matrix` 强制，禁在 csproj 新增跨层引用；
- 落点：领域规则/计算器→`2.Domain`；编排/DTO/QueryService→`3.Application`；HTTP 入口/权限→`4.UI`；技术设施→`1.Infrastructure`。

## 代码规范底线

- 禁 CAP / MediatR / MassTransit / AutoMapper / AutoFixture / Bogus（`check.sh arch` 包引用 + `BannedSymbols.txt` 编译期报错）；
- 金额不用 float/double；禁拼音命名；库存实体不回流 `Stock` 字段；禁 `DateTime.Now`；
- 行尾 LF、告警即错误、分析器全开、中央包版本（Directory.Packages.props）；
- 存量问题只降不升（棘轮 `scripts/ratchets.baseline` 只准下调，上调须手工编辑并写理由）。

## 构造器/注入纪律（DI）

- 标记接口（IDomainService/IRepository/IApplication/IQueryService/IHandler）反射扫描全注册 Singleton；单例目标→主构造函数注入；
- 请求级/瞬态（Database、IQueryDatabase、IHiContext、IEventCenter、微信/企微/抖音/物流/支付等第三方客户端）→只 `Resolve<T>()` 调用时解析，不得注入单例构造函数；
- 订单主链路有循环依赖：每环至少保留一条方法体 `Resolve`，禁全部改构造注入；
- `ResolveLegacy<T>()` 兼容构造新代码禁用；聚合根内的 `Resolve` 是结构性下限，不清零。

## ORM 与库存口径

- PetaPoco（NetRube 分支），映射用 Mapster；实体 Code First 规则见 `2.Domain/AGENTS.md`；
- 唯一库存源=`StoreProductInfo.Stock`，唯一写入口 `2.Domain/ProductDomain/Repository/StockRepository.cs`；缓存键 `ProductConst.Stock(storeId, ...)` 写后必须 `Clear()` 失效。

## 构建与定向测试

- 新克隆先 `bash scripts/doctor.sh`（环境自检，只检不装）；
- 提交/推送前唯一验证入口：`bash scripts/check.sh`（卫生+密钥+架构+棘轮+格式+全量测试；分阶段 `check.sh hygiene|secrets|arch|ratchet|format|test`）；hooks/CI 均为它的封装，检查不过改代码，禁 `--no-verify`；
- 定向测试：`dotnet test tests/{Xxx}.Tests --filter "FullyQualifiedName~<类名>"`；集成测试 MySQL `bash scripts/test-mysql.sh up` 起常驻实例；
- TDD 强制范围：Domain/Application 业务改动、QueryService 读侧筛选/排序/统计口径、出口 DTO 字段（契约测试 `tests/WebUI.Tests/Contracts/`）、Controller 新增动作权限与属主校验——先写失败测试（红→绿→重构）；纯 CRUD 仓储与前端不强制；
- 测试失败对照 `scripts/known-failing.txt`：清单外失败才阻断，清单内恢复通过要删行。

## 判包特征

dotnet 程序集 dll 特征（新类型/新成员存在性）+ 服务日志特征；主站点本地跑 `dotnet run --project 4.UI/WebUI/WebUI.csproj`。

## 前端与部署

- 前端 `6.Client/` 六端，生产构建 `bash 6.Client/build-linux.sh [admin|store|liveadmin]`（部署内部调用）；
- 部署铁律：先获取→再提交推送→后部署（`deploy-test.sh` 前置检查强制，推送被拒先解决再部署）；测试站多人共用；站点/路径/凭据见仓内 `deploy-test.sh --help` 与 `.deploy.env`（不入库，禁外发）。

## TAPD 与提交

- TAPD workspace：38179520（即时零售）；**只修名下的**（current_owner=当前使用者），非名下不改码不动 TAPD；
- 动手改 TAPD 前先与用户确认；fixer/评论作者用当前使用者，不写死在文档；
- commit：`<gitmoji> type(scope): 主题`（hooks commit-msg 强制）；只提交本任务文件清单，禁 `add -A`；
- PRD 回写：新功能部署后、缺陷修复改变产品行为时回写 `docs/prd/<module>.md` 并登记 TAPD 单号；纯技术改动不动。
