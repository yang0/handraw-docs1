# Amazon Quick 经 Magpie 接入其他 Agent 的 AI 执行手册

把本文件交给有终端访问权限的 AI。它可以据此在用户电脑上安装桥接插件、发起账号授权、验通 Magpie 网关，再将用户指定的 Claude Code、Codex、OpenCode 或自定义 API 客户端接入 Quick。

**给执行 AI 的任务示例**

> 按这份手册把我的 Amazon Quick 接入 Magpie，再接入 Claude Code。需要我登录时打开授权页并提示我。完成后告诉我基础对话、客户端路由和额度扣减分别验证到了哪一步。

```text
目标 Agent → 本机 Magpie 网关 → AWS Quick 桥接插件 → 用户授权的 Amazon Quick 账号
```

## 执行范围

- **输入**为用户授权使用的 Quick 账号和要接入的客户端。若用户只要求安装测试，完成网关测试即可。若用户明确要求接入某个客户端，继续完成该客户端的配置与验证。
- **实现**使用社区插件 `magpie-aws-quick-bridge`。插件通过 Quick 的非公开接口发请求。2026-12-03 在 macOS 上实测通过的组合是 Magpie `0.1.4936`、插件 `0.3.17` 和 Quick 个人账号。其他环境按下述验收条件逐步判断。 [桥接项目](https://github.com/DaBinBinah/magpie-AWS-Quick-bridge) · [Magpie 维护者说明](https://github.com/yetone/magpie/issues/7450)
- **人工步骤**是由账号本人在浏览器完成登录、验证码或组织 SSO。AI 负责发起并等待回调。保护密码、验证码、OAuth 回调地址及令牌，交付记录只写登录状态。

## 1. 检查本机环境

1. 找到并启动 Magpie。如果未安装，从官网下载当前系统对应的安装包。用户需要可登录的 Amazon Quick 账号。Quick 桌面端可用于核对账号和用量，桥接插件通过浏览器授权。 [Magpie 下载](https://usemagpie.ai/) · [Quick 桌面端指南](https://docs.aws.amazon.com/quick/latest/userguide/getting-started-desktop.html)
2. 确认 Magpie CLI 和当前网关。以下 Shell 示例使用 Bash 或 Zsh，依赖 `curl` 和 `jq`。如果 CLI 已在 PATH，直接用 `magpie`。macOS 上也可以用应用包内的二进制。其他系统可用桌面界面执行安装和登录，并用当地终端或 HTTP 客户端发同等请求。

```sh
# macOS 应用装在默认位置且 magpie 未加入 PATH 时，在当前终端中临时使用此函数。
magpie() { /Applications/magpie.app/Contents/MacOS/magpie "$@"; }

# 记录 Magpie 版本。先用默认端口探测，若不可达则从 Magpie 界面读取实际端口。
magpie --version
magpie_url='http://127.0.0.1:3425'
curl -fsS --max-time 5 "$magpie_url/api/hello"
```

**通过条件**为 `/api/hello` 返回 `name: magpie` 和版本。若自定义了端口，修改 `magpie_url`，后续所有请求使用该地址。从执行工具所在的环境发出请求。如果 AI 环境和 Magpie 所在主机不同，先解决本机访问，再尝试推理。 [Magpie 网关发现与协议](https://usemagpie.ai/docs/integrate)

## 2. 安装并确认插件已加载

先检查插件列表。如果已有这个桥接插件且正常提供 `aws-quick`，记录其版本并复用。若另一个插件也占用 `aws-quick`，先确认目前是哪一个在提供服务。涉及替换用户已有供应商时，由用户决定保留哪一个。

```sh
# 先查看已安装项和 aws-quick 供应商状态。列表可能显示账号信息，汇报时只摘取所需字段。
magpie plugin list

# 仅在缺少插件时安装。固定到已通过基础对话测试的版本。
magpie plugin add magpie-aws-quick-bridge@0.3.17
magpie plugin list
```

桌面端的等价入口是 **Magpie → 插件 → 添加插件**，输入 `magpie-aws-quick-bridge`。按包名安装时，记录界面显示的实际版本。如果列表显示加载失败，先查看该插件的错误并解决，再进入授权。 [Magpie 插件安装与同名供应商规则](https://usemagpie.ai/docs/plugins)

**通过条件**为桥接插件已启用，且列表中显示 `aws-quick (Amazon Quick)`。

## 3. 发起登录并核对模型

如果 `aws-quick` 账号已登录，先确认它是用户打算使用的账号，再跳到模型检查。否则用 **Magpie → 插件 → Amazon Quick → 登录**，或运行下方命令。个人账号选择 **Personal**，企业账号按组织要求选择 **Enterprise** 并填写必要的区域信息。

```sh
# 保持该终端会话运行，等待浏览器完成授权并返回登录结果。
magpie plugin login aws-quick
```

浏览器需要操作时，将控制交给用户并说明登录后如何返回。等待用户授权或程序确认回调，再继续。若浏览器提示过期，重新发起一次登录。若该环境无法接收浏览器回调，请用户在运行 Magpie 的电脑上通过桌面插件页完成授权。

```sh
# 只读取模型目录。用于区分插件已登录与模型已经可以发给客户端。
curl -fsS --max-time 5 "$magpie_url/v1/models" |
  jq -er '.data[].id | select(startswith("aws-quick/"))'
```

**通过条件**为 Magpie 显示已登录，且目录中出现 `aws-quick/fast` 或其他可用的 Quick 模型。以实际目录为准。实测账号还列出了 `balanced`、`smart` 和 `auto`，它们是 Quick 模式。 [插件登录和模型说明](https://github.com/DaBinBinah/magpie-AWS-Quick-bridge)

## 4. 发一条请求并核对调用来源

先记录 Quick 的 **Mission Control → Activity** 用量，或通过插件读取当前值。测试请求会触发一次实际 Quick 调用。优先选目录中已有的 `aws-quick/fast`。如果该账号只有其他模式，将命令中的模型 ID 换成目录中的实际值。

```sh
# 记录测试前 Quick 额度。查询失败时仍可继续做网关测试，并标注额度不可读。
magpie quota aws-quick

# 发送无敏感内容的短请求。Bearer 值是本机请求标识，可用于在 Magpie 日志中定位。
(
  set -o pipefail
  curl -sS --max-time 35 "$magpie_url/v1/chat/completions" \
    -H 'Authorization: Bearer magpie-quick-smoke-test' \
    -H 'Content-Type: application/json' \
    --data '{"model":"aws-quick/fast","messages":[{"role":"user","content":"只回复 QUICK-OK，不要调用任何工具。"}],"max_tokens":32,"stream":false}' |
    jq -e 'if .error then error(.error.message) else {model, reply: .choices[0].message.content} | select(.reply == "QUICK-OK") end'
)
```

在 **Magpie → Usage / Requests** 找到本次 `quick-smoke-test` 记录。也可在 CLI 用 `magpie usage --csv --last 10m` 查找测试时点的记录，仅摘取对应的客户端、供应商、模型和状态。

**网关通过条件**为返回 `QUICK-OK`，且相应请求的实际供应商为 `aws-quick`、状态为 `200`。只看到模型名或回复不足以确认上游，需核对请求记录。 [Magpie 网关和请求记录](https://usemagpie.ai/docs/integrate)

```sh
# 调用后重新检查用量。留意 CLI 是否提示间隔太短而显示了缓存值。
magpie quota refresh aws-quick
```

**额度验收单独记录。** AWS 官方在 Quick 的 **Mission Control → Activity** 显示用量，并以 Agent Hours 计量。插件可能以 credits 或百分比显示。短请求前后读数相同、缺少基线或只能读到缓存时，写「额度扣减未核实」。不要为强行看到变化而连续发请求，也不要把请求成功写成已证实扣减。 [AWS Quick 计量与用量](https://aws.amazon.com/quick/pricing/)

## 5. 接入用户指定的 Agent

1. **Magpie 已识别的工具。** 在 **Magpie → Agents** 找到目标客户端，记录原模型和供应商，给它选择刚验通的 Quick 模型。Magpie 会写入相应客户端配置。Claude Code 和 OpenCode 重新开会话，Codex 桌面端如仍显示旧模型列表则重启应用再开新会话。 [Magpie 客户端配置](https://usemagpie.ai/docs/start)
2. **可自定义 API 的工具。** 新增一个指向本机 Magpie 的供应商，按下表选择客户端支持的协议。模型填完整 ID，例如 `aws-quick/fast`。本机 API Key 可填 `magpie-myclient` 一类标识，用于区分请求来源。按实际端口替换示例。 [Magpie 网关参数](https://usemagpie.ai/docs/integrate)

| 客户端协议 | Base URL | 完整接口地址 |
| --- | --- | --- |
| OpenAI Chat Completions | `http://127.0.0.1:3425/v1` | `http://127.0.0.1:3425/v1/chat/completions` |
| OpenAI Responses | `http://127.0.0.1:3425/v1` | `http://127.0.0.1:3425/v1/responses` |
| Anthropic Messages | `http://127.0.0.1:3425` | `http://127.0.0.1:3425/v1/messages` |

3. 在目标客户端的新会话发一个短提示。核对 Magpie 请求记录中的客户端名、实际供应商 `aws-quick` 和状态 `200`。若用户需要日常编程，再分别测试流式回复、多轮和一次只读工具调用。一个客户端通过后，再继续下一款。

**客户端通过条件**为请求确实由该客户端发出，并经 Magpie 的 `aws-quick` 供应商成功返回。只保存了模型设置时，状态记为「已配置，未验证」。

## 6. 排错与回退

| 现象 | 排查顺序 |
| --- | --- |
| 网关无法连接 | 启动 Magpie，核对本机地址及端口，用 `/api/hello` 再确认 |
| 插件显示已安装但模型缺失 | 检查插件加载错误、启用状态、供应商冲突及登录结果 |
| `401` 或上游会话失效 | 核对是否为 Quick 授权问题。若确认登录已过期，重新发起授权 |
| `404` 或模型找不到 | 对照 `/v1/models` 中的完整 ID、Base URL 和协议路径 |
| `429` 或上游报限额 | 查看 Quick 用量与重置状态，暂停继续发送测试请求 |
| 只有某一个客户端失败 | 先确认网关测试结果，再检查目标客户端选中的供应商、新会话及所用协议 |

需要撤回时，先将本次切换的客户端恢复到记录的原配置，重开会话并验证原模型。若插件本身也需要撤回，在 Magpie 插件页退出该 Quick 账号，再停用或移除本次安装的插件。

## 执行结果如何交付

- **环境与登录**写实际 Magpie 和插件版本、网关地址、Quick 登录状态。
- **网关验证**写实际模型、回复、日志供应商和 HTTP 状态。
- **客户端验证**逐个列出已通过、仅配置或待处理的客户端。遇到阻塞时说明卡在哪一步以及需要谁完成什么。
- **额度验证**写检查时点和可见变化。读数不变时写「未观察到扣减」，查询不可用时写「未核实」。
