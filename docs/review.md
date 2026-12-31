# Python SDK 交付与 Review

## 交付范围

本仓库使用与 TypeScript SDK 相同的公开接口清单。本轮新增 96 个管理操作和 43 个应用操作，保留已有 341 个操作。固定版本与文件摘要见 [baseline.json](../openapi/baseline.json)。

| 项目 | 基线 |
|---|---|
| TypeScript commit | `dc5e45436fb23bd08c837b12588ff1d926afc51c` |
| 服务契约 commit | `7adf3f22dce8d4f0cd587c2246bce91e47b79f8e` |
| 公开操作 | 480，Admin 307 个、App 173 个 |
| 组件 schema | 769，来自 7 份 OpenAPI 契约 |
| 运行环境 | Python 3.11+ |
| 包标识 | `qwenwork-enterprise 0.1.0` |

原始 OpenAPI、选择清单、资源映射、normalized schema、运行时操作元数据和 SHA-256 摘要均在本仓库。生成、测试与运行不依赖父目录或相邻 checkout。显式同步新基线的维护脚本例外。

## 本地验证

- 19 个 unittest 测试；其中一个测试逐个调用 480 个生成方法。
- 每个公开方法均经本地模拟 HTTP 服务执行，核对 HTTP method、路径及编码，响应按契约样本返回；流式方法实际消费 SSE。
- 行为回归覆盖凭据与错误、重试边界、流协议或取消/超时。操作覆盖率代表生成方法可调用，不能推导为每种参数组合、业务权限或错误分支均已验证。
- 生成漂移、fixtures 漂移和快照摘要检查；原生构建和独立消费者检查见本次交付记录。
- 对外系统未执行写入；未把任何真实密钥复制到新仓库。

## API 与实现选择

同步客户端与 asyncio 适配器；TypedDict 模型和原生 dict；Response.data 返回协议数据。三个 SDK 保持资源分组、路径和协议字段一致，按语言习惯表达方法、参数、响应与错误；不追求 JavaScript Promise/withResponse 语法等价。

asyncio 使用工作线程执行同步 HTTP。取消已建立连接会关闭该连接；DNS、连接建立和响应头等待阶段的取消受传输超时约束。token_provider 是同步回调。

所有请求支持 JSON / 二进制或契约声明的 multipart。签名上传与业务 API 分离认证，上传辅助方法使用内存中的 bytes。SSE 保留未知事件，Native 流要求终止帧，Managed 流允许正常 EOF。订阅结束不等于服务端会话完成。

## Review 入口

| 文件 | 关注点 |
|---|---|
| `openapi/baseline.json` | 基线与摘要 |
| `scripts/generate.py` | 原生资源、请求和模型生成 |
| `scripts/sync_baseline.py` | 显式固定 commit 的契约更新 |
| `scripts/generate_fixtures.py` | 从 schema 派生的 wire 样本 |
| `scripts/ci.py` | CI 核心逻辑和本地复验入口 |
| `docs/usage.md` / `examples/` | 调用、构建和取消语义 |
| `tests/cases.json` | 全操作覆盖的样本数据 |

## 验证边界

本次完成源码、模拟服务、构建与安装验证；没有执行真实企业服务的认证联调，也没有验证线上数据权限、服务版本差异或包注册表发布。生产集成应使用独立测试凭据和数据验证，不能把模拟测试结果表述为生产验证。

Python/Go 无第三方运行时依赖；Java 依赖 pom.xml 固定的 Jackson。本节仅记录本地检查结果。远程流水线状态以对应提交的 CI 记录为准。

本机验证环境：macOS arm64，Python 3.13.3、Go 1.27.0、JDK 25.0.2；Java 编译目标为 release 17。最低版本由项目配置和 CI 声明，本机没有逐一运行最低版本环境。

## 首次交付时的产物验证（2026-12-08）

- wheel 离线安装成功，示例在独立目录仅从已安装包导入并运行。
- sdist 经标准 `pip wheel --no-build-isolation --no-deps --no-index` 重建成功；重建 wheel 与原 wheel 的 SHA-256 一致。
- 本地产物：`dist/qwenwork_enterprise-0.1.0-py3-none-any.whl`、`dist/qwenwork_enterprise-0.1.0.tar.gz`。

复验入口为 `python3 scripts/verify_package.py`，CI 会在原生测试和构建后执行。三个仓库的生成、fixture 与摘要检查均通过。原 TypeScript 仓库工作区保持干净。
