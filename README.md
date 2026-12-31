# QwenWork Enterprise Python SDK

QwenWork Enterprise 的 Python SDK。在应用中创建 AI 会话、调用企业智能体、读取流式事件、上传文件，以及管理企业资源。提供同步和异步客户端，支持自动分页和请求取消。

[使用示例](examples/) · [API 操作列表](docs/operations.md)

## 安装

支持 Python 3.11+，没有第三方运行时依赖。在项目的虚拟环境中从源码安装：

```sh
git clone https://github.com/qwen-work/qwenwork-enterprise-sdk-python.git
python3 -m pip install ./qwenwork-enterprise-sdk-python
```

分发包名为 `qwenwork-enterprise`，Python 导入名为 `qwenwork_enterprise`。

## 选择客户端并准备凭据

| 客户端 | 适用场景 | 认证凭据 |
| --- | --- | --- |
| `QwenWorkApp` / `AsyncQwenWorkApp` | 用户会话、企业智能体、文件、定时任务 | 用户 Access Token |
| `QwenWorkAdmin` / `AsyncQwenWorkAdmin` | 用户、部门、应用等企业管理 | 企业 API Key |

从企业管理员或应用认证流程获取企业 API 地址和凭据。可以访问的资源由凭据权限决定；Admin API Key 应保留在服务端。

`base_url` 填写 HTTPS origin，例如 `https://your-api.example`，不包含 API 路径或查询参数。本地开发允许 loopback 地址使用 HTTP。以下示例读取环境变量：

```sh
export QWENWORK_BASE_URL="https://your-api.example"
export QWENWORK_ACCESS_TOKEN="your-user-access-token"
# 使用 Admin 客户端时设置：
export QWENWORK_OPENAPI_API_KEY="your-server-api-key"
```

## 创建智能体会话

```python
import os
from qwenwork_enterprise import QwenWorkApp

with QwenWorkApp(
    os.environ["QWENWORK_BASE_URL"],
    access_token=os.environ["QWENWORK_ACCESS_TOKEN"],
) as app:
    agents = app.agents.list({"limit": 20}).data["data"]
    if not agents:
        raise RuntimeError("没有可用的智能体")
    agent = agents[0]

    session = app.sessions.create({
        "agent": {"type": "agent", "id": agent["id"], "version": agent["version"]},
        "initial_events": [{
            "type": "user.message",
            "content": [{"type": "text", "text": "帮我制定一份项目计划"}],
        }],
    }).data
    print(session["id"], session["status"])
```

`app.agents` 和 `app.sessions` 使用 SDK 支持的 Claude Managed Agents 兼容 API，请求发送到你的 QwenWork 企业地址。SDK 自动提供协议版本 Header，Agent loop 在平台执行。

首条消息已随创建请求提交，响应表示任务已受理，不代表执行完成。省略 `initial_events` 可创建空闲会话。以下会话、流和上传片段放在上面的 `with` 块内，继续使用 `app`、`agent` 和 `session`。发送后续消息：

```python
app.sessions.events.send(session["id"], {
    "events": [{
        "type": "user.message",
        "content": [{"type": "text", "text": "补充交付时间安排"}],
    }],
})
```

需要动态提供凭据时，使用 `QwenWorkApp(base_url, token_provider=get_access_token)`，其中 `get_access_token()` 是应用自己的同步回调，返回 Token。它与 `access_token` 二选一；SDK 不负责申请或刷新 Token，401/403 不会触发身份切换。

## 查看部署和运行记录

在上面的 `with` 块内，使用同一用户的客户端查询智能体的部署及运行记录。

```python
page = app.deployments.list({"agent_id": agent["id"], "limit": 10}).data
if page.get("data"):
    runs = app.deployment_runs.list({
        "deployment_id": page["data"][0]["id"], "limit": 10,
    })
    print(runs.data["data"])
```

创建会话、发送事件和手动运行部署支持可选幂等键。通过 `options=RequestOptions(idempotency_key=key)` 传入非零 UUID，每次新操作生成一个，重试同一请求时复用原值。省略幂等键时，SDK 不会自动重试这些写入。

## 读取流式事件

```python
from qwenwork_enterprise import RequestOptions

with app.sessions.events.stream(
    session["id"], options=RequestOptions(idle_timeout=120),
) as stream:
    for frame in stream:
        print(frame["event"], frame["data"])
    checkpoint = stream.last_event_id
```

未知事件类型会被保留。使用 `stream.last_event_id` 保存恢复检查点，通过 `RequestOptions(last_event_id=checkpoint)` 重新订阅；该检查点与 `frame["data"]["id"]` 中的事件 ID 不同。处理完事件再继续迭代，按事件 ID 去重，并保存检查点。

事件流断开时，SDK 不会自动重连或重发消息。退出循环后关闭流只结束订阅，不会取消服务端任务。正常 EOF 只表示订阅关闭，需要结合会话状态和事件判断任务结果。历史事件使用 `app.sessions.events.list(session_id)`。

## 使用异步客户端

```python
import asyncio
import os
from qwenwork_enterprise import AsyncQwenWorkApp

async def main():
    async with AsyncQwenWorkApp(
        os.environ["QWENWORK_BASE_URL"],
        access_token=os.environ["QWENWORK_ACCESS_TOKEN"],
    ) as app:
        page = await app.sessions.list({"limit": 20})
        print(page.data)
        async for session in app.sessions.iterate({"limit": 20}):
            print(session["id"])

asyncio.run(main())
```

异步流使用 `stream = await app.sessions.events.stream(session_id)`，再通过 `async with stream` 和 `async for frame in stream` 消费。异步客户端以工作线程执行 HTTP；取消 asyncio task 会关闭已建立的响应连接。DNS、连接建立和响应头等待阶段的取消受传输超时约束，Token 回调应及时返回。

## 使用 QwenWork 原生协议

`app.native.sessions` 提供原生会话、Prompt、回合、文件和产物 API：

```python
native_session = app.native.sessions.create({
    "agent_id": agent["id"],
    "initial_prompt": {"text": "总结本周进展"},
}).data
print(native_session["session_id"])
```

`agent_id` 可选，`initial_prompt` 必填并在环境准备好后自动执行。后续消息使用 `app.native.sessions.prompts.create(session_id, {"text": "..."})`。原生流入口为 `app.native.sessions.events.stream`；它的事件 ID 检查点与 Managed Agents 检查点不能混用。

## 上传文件

```python
from qwenwork_enterprise import RequestOptions

file = app.drive.upload_file(
    "项目笔记".encode("utf-8"),
    "/docs/notes.txt",
    mime_type="text/plain",
    options=RequestOptions(idempotency_key="unique-key-for-this-upload", timeout=120),
)
print(file["path"])
```

传入文件内容 `bytes`；读取本地文件可使用 `Path("notes.txt").read_bytes()`。`path` 是用户虚拟云盘中的绝对路径。每次逻辑上传使用独立幂等键，重试同一次上传时保留原键。

辅助方法依次创建上传会话、上传内容并完成登记，不包含自动分片和断点续传。失败时，`UploadError.stage` 和 `UploadError.upload_session_id` 提供失败阶段及已知会话 ID。

## 管理调用与分页

```python
import os
from qwenwork_enterprise import QwenWorkAdmin

with QwenWorkAdmin(
    os.environ["QWENWORK_BASE_URL"],
    api_key=os.environ["QWENWORK_OPENAPI_API_KEY"],
) as admin:
    page = admin.users.list({"page": 1, "page_size": 20})
    print(page.data, page.request_id)
    for user in admin.users.iterate({"page_size": 50}):
        print(user)
```

`.list()` 读取单页，`.iterate()` 按需请求后续页，`break` 可停止分页。App 的 Agent、会话和历史事件列表也提供分页迭代。

## 请求选项与错误处理

资源方法使用 snake_case 名称，依次接收路径参数和请求参数，`options` 为关键字参数。协议字段保留 `page_size`、`initial_prompt` 等名称。普通调用返回 `Response`，通过 `.data`、`.status`、`.headers`、`.request_id` 读取结果；二进制响应的 `.data` 为 `bytes`。`qwenwork_enterprise.models` 提供 TypedDict 类型，数据以字典表示，保留未知字段和显式 `None`。

以下片段在已创建的 `app` 上调用：

```python
from qwenwork_enterprise import APIError, RequestOptions

try:
    result = app.sessions.list(
        {"limit": 20}, options=RequestOptions(timeout=15, max_retries=1),
    )
    print(result.data, result.request_id)
except APIError as error:
    print(error.status, error.code, error.request_id)
    raise
```

时间单位为秒。默认总请求超时 30 秒，符合重试条件的请求最多重试两次。非幂等写入、认证错误和业务冲突不会自动重试；需要幂等键的操作通过 `RequestOptions(idempotency_key=...)` 传入。

`APIError` 提供 `status`、`code`、`details`、`request_id`、`headers` 和 `body`。可进一步捕获 `AuthenticationError`、`PermissionDeniedError`、`RateLimitError`、`APITimeoutError` 或 `APIAbortError`。同步调用可传入 `RequestOptions(cancellation=Cancellation())`，由持有该对象的代码调用 `.cancel()` 取消请求。

## 帮助

更多方法见 [API 操作列表](docs/operations.md)。反馈问题请提交 [Issue](https://github.com/qwen-work/qwenwork-enterprise-sdk-python/issues)，附上 SDK 版本、请求 ID 和去除凭据后的复现代码。

本项目采用 [Apache License, Version 2.0](LICENSE)。
