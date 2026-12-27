---
title: "普通人出海用 AI，卡在 LinkedIn 不会写、英文一发就像 AI 写的？这个开源技能包把 12 个运营动作装进了 Claude Code"
date: 2026-12-27
tags: ["开源项目", "出海AI", "LinkedIn", "Claude Code"]
description: "linkedin-skills 未实测介绍：给 Claude Code/Codex 的 12 个 LinkedIn 运营技能，写帖回评论去 AI 味，先草稿后批准不碰账号；免费开源但烧自有订阅，自动发布可选件有封号风险。"
youtube: ""
x: ""
draft: false
---

> 状态：**未实测**。以下为仓库 README 核对（2026-12-27），没有实际安装、没有用它写过或发过 LinkedIn 帖子，文案质量、去 AI 味效果、算法判断都没有验证。
> 仓库：https://github.com/sergebulaev/linkedin-skills
> 数据（2026-12-27 仓库页核对）：7,277 Star / 1,119 Fork / 178 次提交 / 80 个 Release，2026-04-14 创建，MIT 许可证。今日 GitHub Trending daily 在榜（第三方榜单收录）；12-21 第三方快照约 6,700 Star，一周涨约 570。

## 一句话

linkedin-skills 是给 Claude Code / Codex 的 12 个 LinkedIn 运营技能：写帖、写评论、回评论、审稿、去 AI 味、拆爆款钩子、排一周内容、改个人主页——全部先出草稿、等你批准才动，不自动发布。

## 它帮普通人出海解决什么问题

普通人出海找客户、找工作、做个人品牌，LinkedIn 是绕不过去的一站，但卡点很具体：英文能看懂、写不出来；让 AI 直接写，一眼就是 AI 味——leverage、delve、排比三连、破折号满天飞，海外读者和平台的垃圾内容过滤都反感；更别说评论区互动、主页转化、每周发什么，这些运营动作没人教。

这个技能包把运营拆成 12 个可调用的动作，装进你已经在用的 Claude Code 或 Codex，终端里说人话就行，README 明确写「不用写代码」。关键设计是**批准门**：每个技能先给草稿、等你点头，默认只是生成文本让你自己复制粘贴到 LinkedIn，不接管你的账号。写帖时它还会把「你的观点缺失」的地方标成 `[MY TAKE]` 让你填，而不是替你编观点；引用原话逐字保留。

## AI 结合点在哪

- **不是新模型，是给现有 Agent 装的技能包**：本质是 12 份 SKILL.md 加 Python 辅助脚本，推理还是你自己的 Claude / Codex 订阅或额度。AI 在里面干的是写作、审稿、拆结构、排计划这些活。
- **去 AI 味（Humanizer）**：按段落密度查 2026 年 AI 高频词、揭晓式过渡、碎句堆叠、排比三连，破折号是限量不是禁用。README 自己把话说清：**不保证骗过 AI 检测器**，任何改写都不能可靠做到——这句诚实话值得加分。
- **越用越像你**：它会从你改过的稿子里提炼你的语气规则（rubric），但每条规则都要你 explicit 点头才写入，存在你本地的 `linkedin-memory/` 文件夹，纯文本、你能自己改。审稿用干净上下文按你的规则打分。
- **可选的数据层**：评论、点赞者这些 LinkedIn 数据默认靠你粘贴；接 Apify（抓取服务）后能按链接自动读，接 Publora 后能直接发布，接 Pixfaro 能生成配图——都是可选的第三方付费服务，不是本体功能。

## 为什么最近热门

仓库 2026-04 创建，靠「技能包」这个形态吃到了 Claude Code / Codex 生态的红利：80 个 Release、迭代勤，12-21 约 6,700 Star 到今天 7,277，一周约 +570，今天进 Trending daily。同团队还做了 X、Instagram、YouTube、TikTok、Threads、Facebook 的同款技能包，互相引流。热的原因对普通人也成立：LinkedIn 运营是出海刚需，而「先草稿后批准、不碰账号」正好绕开了自动化封号的恐惧。注意 Fork/Star 比约 15%，对技能包来说偏高，说明不少人在自己改。

## 核心玩法/原理

1. **12 个技能分工**：Post Writer（20 种 2026 钩子公式、给 2-3 个不同角度的钩子选）、Comment Drafter、Reply Handler（能扫完整条评论串批量拟回复）、Post Audit、Humanizer、Hook Extractor（拆爆款帖的钩子公式成空白模板）、Content Planner（7 天计划含发布时间和评论目标）、Engagement Monitor、Profile Optimizer、Employee Advocacy、Repurposer（把推文/视频/博客改成 LinkedIn 原生帖）、Interviewer（采访你建 Story Bank，没发过帖的人也能用）。
2. **语气规则写死在包里**：具体数字胜过形容词、评论 200-350 字符、帖子 900-1,300 字符、禁用 leverage/delve/unlock 等 AI 词——这些是作者的经验口径，不是 LinkedIn 官方规则，当参考别当圣经。
3. **记忆在本地**：你的语气档案、Story Bank、规则库、已批准帖子都存本地文件夹，插件更新不会覆盖；没有自己的服务器（作者自述，未审计）。
4. **可选三件套**：Apify 读数据（免费层每月 $5 额度，抓取约 $1-5/千条，作者估日常运营月花费 $2 以内）、Publora 自动发布（免费层 15 帖/月）、Pixfaro 生成配图（按张收费）。不接也能用，代价是手动粘贴和手动发布。

## 适合谁

- 想在 LinkedIn 找海外客户、找工作、做个人品牌的普通人：跨境卖家、独立开发者、自由职业者，尤其已经在用 Claude Code / Codex 的——装上就能用，边际成本几乎为零。
- 从没发过帖的人：Interviewer 先采访你的经历建素材库，不需要有历史帖子。
- 不适合：没有 Claude/Codex 付费订阅的人（claude.ai 网页版技能需要 Pro 及以上付费计划）；指望它全自动涨粉的人——它默认不发布、不加好友、不私信，社区版 outreach 技能也只是拟草稿；英文素材完全没有、也不愿意提供真实经历的人，`[MY TAKE]` 会一直空着，写出来还是空话。

## 怎么上手（难度和前置条件）

- Codex CLI：两条命令 `codex plugin marketplace add sergebulaev/linkedin-skills` + `codex plugin add linkedin-skills@linkedin-skills`。难度低。
- Claude Code：`/plugin marketplace add sergebulaev/linkedin-skills` + `/plugin install linkedin-skills@linkedin-skills`；或直接 clone 仓库当工作目录打开，技能自动激活。Windows 上 clone 路线有符号链接坑：需要开发者模式或管理员 shell 加 `git config core.symlinks true`，否则技能一个都加载不了——README 给了 junction 替代命令。
- claude.ai 网页 / 桌面版：Customize → Plugins → Add marketplace 粘仓库名同步，再从 Discover 添加；需要付费计划且开启代码执行。README 提醒同步只是进目录、还要点 + 才算装上，这是最容易卡的一步。
- 其他 Agent：`npx skills add sergebulaev/linkedin-skills` 一条命令通吃读 SKILL.md 的 Agent。
- 前置条件说白了就一条：你得先有能用的 Claude Code / Codex（或同类 Agent）订阅。技能包本身免费，但它不提供模型。

## 真实成本

- 技能包 MIT 开源、免费，没有订阅费。
- 真实成本是你已有的 AI 订阅：Claude Pro/Max 或 Codex 对应额度，写帖审稿都烧自己的量。已经在付费的人边际成本约等于零；没订阅的人，这是先买订阅再谈的工具，别被「免费开源」误导。
- 可选件：Apify 免费层每月 $5 额度（作者口径日常够用，超了按 $1-5/千条）、Publora 免费 15 帖/月、Pixfaro 配图按张收费（最便宜模型 $0.004/张起）。三件都不接，功能完整度约八成，差在手动粘贴。

## 限制与安全/封号风险

- **默认形态风险低，但可选件把风险带回来**：只出草稿、你手动发，基本没有封号面。一旦接 Publora 自动发布或 Apify 批量抓取，就进入 LinkedIn 条款灰区——第三方工具代发、抓取点赞者/评论者做 ICP 分组，平台随时可能限制账号。我的建议：先用纯草稿模式，自动发布想清楚再开。
- **「算法规则」是作者经验，不是官方**：20 种钩子公式、900-1,300 字符甜点区、AI 词黑名单，都没有 LinkedIn 官方背书，平台规则一变就可能过时。Humanizer 不保证过检测器，README 自己承认了，别拿它当隐身衣。
- **内容真实性靠你自己**：它标 `[MY TAKE]` 不编观点是好设计，但你填进去的数字和经历它不核实；编造业绩发出去，翻车的是你的账号。
- **技能包供应链**：SKILL.md 本质是给 Agent 的指令加脚本，装之前值得扫一眼脚本和 `.env` 要求；Apify/Publora/Pixfaro 的 Key 存在本地 `.env`，别把这个文件夹同步到公开仓库。作者在 README 里推自家 Publora/Pixfaro 生态，有利益关联，看推荐时打个折。
- **中文用户注意**：整套规则是英文 LinkedIn 语境（AI 词表、字符数、钩子公式），写中文帖效果未验证；它解决的是「英文运营」问题，不是翻译问题。

## 我的判断（值不值得试）

值得试，前提是你已经在用 Claude Code 或 Codex。它把 LinkedIn 运营里最耗人的「写什么、怎么不像 AI、评论怎么回、主页怎么改」拆成了现成动作，而且批准门和本地记忆的设计是对的——AI 出草稿、人做决定、账号不交出去。没订阅的人不值得为它单独买订阅；想全自动涨粉的人它也满足不了，默认就不自动。验证方法很便宜：装上后拿你一篇真实经历让它写帖、再让 Humanizer 审一遍，看 `[MY TAKE]` 标得准不准、去 AI 味后还像不像你说话，半小时有结论。（未实测，以上为 README 核对后的判断。）

仓库链接：https://github.com/sergebulaev/linkedin-skills

---
