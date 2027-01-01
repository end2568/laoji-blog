---
title: "一句话让AI做个能玩的小游戏：GitHub今日第一的agent-sprite-forge，我在Antigravity里实测9分46秒做出猫躲陨石"
date: 2027-01-01T10:00:00+08:00
tags: ["开源项目", "AI游戏", "Antigravity", "实测"]
description: "agent-sprite-forge是给Claude Code/Codex/Grok/Antigravity的Agent技能包，一句话生成2D游戏美术和可玩游戏，不用API key。16,222 Star今日+1,260，实测9分46秒做出可玩小游戏。"
youtube: ""
x: ""
draft: false
---

> 状态：**已实测**。2027-01-01 在 Antigravity 里实际安装运行，9 分 46 秒做出可玩小游戏。

## 一句话

agent-sprite-forge 是一套给 AI 编程助手用的技能包：你用一句话描述想要的游戏，它指挥你的 AI 助手生成角色精灵图、地图、动作帧，最后拼出一个浏览器里能直接玩的 2D 游戏。不用另外申请 API key，用你已经在付的 Claude Code / Codex / Grok / Antigravity 订阅就行。

- 仓库：https://github.com/0x0funky/agent-sprite-forge
- 数据（2027-01-01）：16,222 Star，当日 +1,260，GitHub Trending 第 1。

## 实测过程

我在 Antigravity 里派了个任务：克隆仓库、按 README 装技能、做一个最小可玩的 2D 小游戏。结果：

1. **安装**：5 个技能装好——codeart2d（代码像素画）、generate2dmap（生成地图）、generate2dmedia（生成媒体）、generate2dsprite（生成精灵图）、video2dsprite（视频转精灵图），检查显示 in-sync，诊断 overall OK。
2. **成品**：《陨石喵喵躲》——橘猫左右奔跑躲陨石，方向键移动、空格冲刺跳跃，手机有触控按钮。11 张 PNG 精灵图（猫的待机/奔跑 4 帧、陨石、爆炸、金鱼、爱心）全部加载成功，无报错，实测能玩，结算 504 分坚持 30.4 秒。
3. **耗时**：全程 9 分 46 秒，包括克隆、装依赖、生图、写游戏、质检。
4. **打开方式**：单文件版 HTML 双击用浏览器打开就能玩，不用起服务器。

## 和即梦这类 AI 生视频有什么区别

即梦、可灵生成的是**视频**——看完就完了，改一帧要重新抽卡。agent-sprite-forge 生成的是**游戏资产+可玩程序**：精灵图是透明底的 PNG，可以反复用、可以改、可以塞进你自己的游戏或素材包里卖。做短剧选即梦，做小游戏、做素材、做可交互内容选它。

## 适合谁、不适合谁

**适合**：想做小游戏副业的人（微信小游戏、抖音小游戏、独立站引流游戏）；卖素材包/模板的人（精灵图、地图瓦片可以打包上架）；已经在用 Claude Code/Codex/Antigravity 的人，边际成本几乎为零；不会画画但想做游戏的普通人。

**不适合**：没有 AI 编程助手订阅的人（它本身不带模型）；想做 3D 大作的人（它只做 2D）；完全不想碰电脑操作的人（装技能、看文件路径还是需要一点动手能力）。

## 三个坑（实测踩到的）

1. **技能发现路径**：README 的安装方式装到 `~/.agents/skills`，但 Antigravity 当前会话的发现路径是 `~/.gemini/config/`，新会话里技能能不能被自动发现要留意，可能需要手动指路径。
2. **生图路由**：它默认的生图路由需要配 API key，没配就返回 no-route。这次是靠 Antigravity 内置生图跑通的。如果你用的助手没有内置生图，要么配 key，要么换路线。
3. **可选依赖缺失**：没装 ffmpeg，video2dsprite（视频转精灵图）没测成；没有 Blender，HD-2D 风格没测。核心的精灵图和游戏生成不受影响。

## 我的判断

值得试。理由很简单：今天 GitHub 第一、涨幅 +1,260 不是刷的，是真有人在用；实测 9 分 46 秒从零到可玩游戏，普通人副业的门槛被打到地板。变现路径也清楚：小游戏素材包、给商家接单做营销小游戏、游戏本身挂流量。先拿它做一个自己想玩的小游戏练手，别一上来就想变现。

仓库链接：https://github.com/0x0funky/agent-sprite-forge
