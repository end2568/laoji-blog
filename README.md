# 老纪AI实测 blog（内容枢纽）

Hugo 静态站。定位：**内容枢纽**——每天一个「普通人出海 + AI」选题，blog 文章讲透，YouTube 视频走流程，X 帖子聊判断，三处互相引流。

当前状态：**已上线 https://blog.bengousol.com**（2026-12-19 部署到 Cloudflare Pages 项目 laoji-blog，自定义域 Active、SSL 已启用，首页与 DSH Go 文章页验证可打开，首批 8 篇）。域名 blog.bengousol.com 为用户选定（bengousol.com 已在用户 Cloudflare 账号、活跃免费套餐）。每日 GitHub 监控任务已包含 blog 同步步骤（导入、构建、打包 zip）；2026-12-20 用户选定 Git 仓库自动部署：本地 git 已初始化（main 分支，首 commit），待用户 GitHub 建仓+Cloudflare Pages 连接 Git 后，push 即自动上线；连接完成前仍为手动 zip，文章不得说成已上线。注意：直传创建的 Pages 项目不能转 Git 集成，需新建 Git 连接的 Pages 项目再迁移自定义域。

## 目录

```
blog/
├── hugo.toml               # 站点配置（baseURL = https://blog.bengousol.com/）
├── content/
│   ├── about.md            # 关于页（X @laoji2024、YouTube 老纪AI实测）
│   └── posts/              # 文章（frontmatter 含 youtube/x 字段）
├── layouts/                # 自写极简模板（首页列表/文章页/标签/关于）
├── static/css/style.css    # 中文排版 + 深色模式
├── archetypes/posts.md     # 新文章模板
└── scripts/import-intro.py # 每日监控介绍 → blog 文章一键导入
```

## 本地运行

需要 Hugo extended（Cloudflare Pages 构建镜像自带，本地装一个即可）：

```bash
cd ~/workspace/blog
hugo server        # 预览 http://localhost:1313
hugo --minify      # 构建到 public/
```

## 文章结构（引流设计）

每篇文章 frontmatter：

```yaml
---
title: "..."
date: 2026-12-19
tags: ["开源项目", "出海AI"]
description: "一句话摘要，首页和搜索引擎显示"
youtube: ""   # 配套视频链接，有就填，文章顶部自动嵌入播放器
x: ""         # 配套 X 帖子链接，有就填，文章顶部和文末自动显示
draft: false
---
```

- `youtube` 有值 → 文章顶部嵌入播放器 + 「在 YouTube 观看」链接，blog 流量导回视频。
- `x` 有值 → 文章顶部和文末显示 X 帖子链接，引导去 X 讨论。
- 每篇文章末尾固定「关注老纪」区：X @laoji2024、YouTube「老纪AI实测」、本文配套视频/帖子。
- 未实测文章保留明确标注，数字注明核对日期——这是账号定位的一部分，不要为了引流删掉。

## 引流打法（同一选题三处分发）

每日 GitHub 监控产出一份详细介绍（含 X 草稿 + Shorts 脚本），同一选题分发三处，互相带链接：

| 渠道 | 形态 | 带什么链接 | 目的 |
|---|---|---|---|
| blog | 详细文章（去素材段落） | 顶部嵌入 YouTube 视频、链接 X 帖子；文末关注区 | 沉淀长尾搜索流量，内容枢纽 |
| X @laoji2024 | 单帖/短线程 | 帖子末尾带 blog 文章链接（「详细版在 blog」） | X 流量导向 blog 深读 |
| YouTube 老纪AI实测 | 长视频/Shorts | 简介第一行 + 置顶评论带 blog 文章链接 | 视频流量导向 blog，补图文细节 |

流程顺序（建议）：

1. **早上**：GitHub 监控出详细介绍 → `scripts/import-intro.py` 转 blog 文章（先发布，youtube/x 留空）。
2. **当天**：X 发帖，末尾带 blog 链接 → 回填文章 frontmatter 的 `x` 字段，重新部署。
3. **视频发布后**（YouTube 有人工审核门）：简介和置顶评论带 blog 链接 → 回填文章 `youtube` 字段，重新部署，文章顶部自动出现播放器。
4. 实测补充、数据更新直接改文章正文并注明日期，不要另开新帖纠正——blog 是唯一事实源，X/YouTube 链接都指向它。

注意：X 新号带外链可能影响分发，帖子正文先讲判断和数字，链接放末尾或第一条回复，观察数据再调整。YouTube 简介在频道未完成验证前不能放外部链接（EP01 时的限制），验证通过后再加。

## 每日新文章一键加入

```bash
python3 scripts/import-intro.py ~/workspace/goals/laoji2024-x-30/files/2026-12-20-项目名-intro.md
```

脚本自动去掉 X 草稿/Shorts 脚本段落、保留实测补充、生成 frontmatter。之后补 `description` 和 `tags`，构建检查，部署。视频/X 帖出来后回填 `youtube`/`x`。

## 部署到 Cloudflare Pages（域名已定 blog.bengousol.com）

域名：**blog.bengousol.com**（用户 2026-12-19 选定，不新购域名）。bengousol.com 已在用户 Cloudflare 账号（活跃、免费套餐，NS 为 boyd/venus.ns.cloudflare.com）。2026-12-19 DoH 只读核查：blog 子域名当前无 A/AAAA/CNAME 记录，绑定不覆盖已有服务。Pages 项目名建议：**laoji-blog**（得到 laoji-blog.pages.dev）。

### 方式 A：直接上传 zip（最快，首选）

1. Cloudflare 控制台 → Workers & Pages → Create → Pages → Upload assets，项目名填 `laoji-blog`。
2. 上传 `blog-public.zip`（zip 根目录直接是 index.html 等文件，不要多套文件夹）。重新打包：`hugo --minify && cd public && zip -qr ../blog-public.zip .`
3. 部署后先访问 `laoji-blog.pages.dev` 验证首页、文章页、标签页。

### 方式 B：Git 仓库自动部署（长期推荐）

1. 把 `blog/` 推到 GitHub 仓库（public/ 不入库，已在 .gitignore）。
2. Workers & Pages → Create → Pages → Connect to Git，选仓库，项目名 `laoji-blog`。
3. 构建设置：Framework preset 选 Hugo；Build command `hugo --minify`；Build output directory `public`；环境变量 `HUGO_VERSION=0.152.2`。

### 绑定自定义域名 blog.bengousol.com

1. Pages 项目 laoji-blog → Custom domains → Set up a custom domain，填 `blog.bengousol.com`。
2. 因 bengousol.com 的 DNS 就在同一 Cloudflare 账号，控制台会自动添加 CNAME 记录（名称 `blog` → `laoji-blog.pages.dev`，橙云代理），确认即可，不要手动改其他记录。
3. 等证书自动签发（几分钟），访问 https://blog.bengousol.com 验证首页、文章页、标签页、RSS（/index.xml）。

### 部署前检查清单

- [x] 域名已定 blog.bengousol.com，子域名当前无记录
- [x] baseURL 已改 https://blog.bengousol.com/ 并重新构建、打包 zip
- [ ] 文章里 youtube/x 字段该填的已填
- [ ] 上传 zip / 绑定自定义域后线上验证

## 维护约定

- 只写自己跑过的，不喊单；未实测明确标注，数字注明核对日期。
- 不带推广/邀请链接；仓库链接只放官方仓库。
- 文章是唯一事实源：纠错和实测补充更新原文并注明日期。
