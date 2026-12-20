---
title: "Free Claude Code 是什么：「月 13 亿免费 token」到底怎么回事"
date: 2026-12-11
tags: ["Claude Code", "免费额度", "AI 网关", "开源项目"]
description: "独立开源项目 Free Claude Code 把 Claude Code 接到 DeepSeek、Kimi、NVIDIA NIM 等多家免费层。「13 亿 token」是多家额度聚合，不是单账号保证额度。已研究、未实测（2026-12-11 口径）。"
youtube: "https://youtu.be/bGbG1tF_DmA"
shorts: "https://youtube.com/shorts/x7hWkXo_W14"
x: "https://x.com/laoji2024/status/2131698465147412944"
draft: false
---

日期：2026-12-11
状态：已研究、未实测（未在本机安装运行）
仓库：https://github.com/alishahryar1/free-claude-code
数据快照：约 78,752 Star、12,274 Fork（2026-12-11 仓库页面）

## 它是什么

Free Claude Code（FCC）是一个开源本地代理，不是 Anthropic 官方产品，项目自己也声明与 Anthropic 无关、未获背书。

它保留 Claude Code 等编程工具的界面和工作流（读文件、改代码、跑命令），但把请求转发给你配置的其他模型供应商，例如 DeepSeek、Kimi、NVIDIA NIM、OpenRouter 或本地模型。

```text
Claude Code / Codex / OpenCode 等界面
        ↓
Free Claude Code 本地代理
        ↓
DeepSeek / Kimi / NVIDIA NIM / OpenRouter / 本地模型等
```

## 为什么热门

- 宣称支持 12 种编程工具（harness）和 61 家模型供应商。
- 宣称每月 13 亿以上免费 token，钩子很强。
- 支持自动重试、限流、并发控制、模型与 API Key 自动故障切换，请求失败可切备用模型。
- Windows/macOS 有桌面入口，装好后可用 `fcc-claude` 等命令启动对应工具。

## “月 13 亿 token”怎么理解

这不是一个账号直接拿到 13 亿 token，而是多家供应商免费额度的加总宣传数字。实际使用要分别注册、申请 API Key，并受每家的请求频率、每日额度和模型限制约束。项目文档也写明：免费额度和限制由各供应商控制，随时可能变化；配置备用模型后，一次失败请求可能先后消耗多家供应商额度。

准确说法：工具免费开源，模型额度来自各平台当前提供的免费层；“永久免费”不成立。

## 适合谁 / 怎么上手

适合：想省一部分模型费用、愿意折腾配置的开发者；可作日常脚本和代码修改的备用工具。
上手难度：中等。Windows 官方方式是在 PowerShell 运行项目安装脚本，再从开始菜单打开 Free Claude Code，配置供应商 Key 后用 `fcc-claude` 启动。远程安装脚本建议先看内容再运行，不要无脑复制执行。

## 真实限制与安全风险

- 代码和提示词会发送给你选择的模型供应商，钱包私钥、RPC Key 等敏感内容不要让它接触。
- 本地代理要开启 Proxy Authentication（项目文档建议在 Admin 里启用），不要把代理端口暴露到公网。
- 免费层限流和模型质量参差，稳定性不如付费主力模型，不建议直接替代主力。
- 许可证页面显示 Other/NOASSERTION，README 徽章标注 AGPL v3；如要二次分发或商用，先核对仓库 LICENSE 原文。

## 我的判断

值得当免费备用编程工具试，尤其适合 Solana、Polymarket 脚本这类日常修改；但别信“永久”和“13 亿随便造”，先拿非敏感项目验证限流、质量和故障切换，再决定是否长期用。
