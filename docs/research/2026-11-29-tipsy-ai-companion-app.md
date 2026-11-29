# Tipsy Chat（Tipsy AI）产品研究

- 研究日期：2026-11-29
- 研究对象：**Tipsy Chat: Live Your Story**（市场常称 Tipsy AI / Tipsy AI Tavern）
- 官方域名：[tipsy.chat](https://tipsy.chat)
- 一句话结论：Tipsy 把"AI 角色扮演"做成了**角色库 + 创作者经济 + 多模态剧情 + 按条计费的宝石机器**；它验证了 30+ 女性向长线叙事的付费力【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)，也把"记忆越深越贵、订阅仍计量"的产品债暴露得一览无余。

> 阅读说明：本文的事实性陈述在句末标注来源类型与链接；设计判断与推测标明【推断】。【官方】= 官方站点/条款/帮助页；【应用商店】= App Store / Google Play 页面或其文案（含第三方镜像转引）；【媒体报道】= 科技媒体、数据机构转引；【用户反馈】= 商店评论或社区讨论；【推断】= 笔者基于证据的判断，不是事实。

---

## 0. 研究对象与消歧

市场上叫 "Tipsy" 的产品不止一个：

- 市场上存在同名但不同品类的产品（如饮酒社交类），本文不逐一列举；
- 搜索结果中还有 `tipsychat.net`、`tipsychats.com` 等同名站点，均非官方域名（官方为 `tipsy.chat`），本文不采用其内容；
- Google Play 上还有一个名为 "Tipsy AI: Fantasy Chats" 的**无关应用**，由另一家美国俄亥俄州公司运营（据评测方核对）【媒体报道】[Bot & Bae](https://botandbae.com/tipsy-chat-review/)。

【推断】本文研究的是其中体量最大、商业化最成功的一个：**Tipsy Chat: Live Your Story**。

- App Store 名称：Tipsy Chat: Live Your Story，副标题 "AI Stories & RPG"，Seller 为 LIGHTSPEED INTELLIGENCE PTE. LTD.【应用商店】[CompanionHunt 对下架前商店页的记录](https://companionhunt.com/news/tipsy-chat-app-store/)
- 运营主体：LIGHTSPEED INTELLIGENCE PTE. LTD.，新加坡 3 Temasek Avenue #21-00 Centennial Tower【官方】[Terms of Service](https://tipsy.chat/terms-of-service)
- 官方域名：[tipsy.chat](https://tipsy.chat)
- 中国媒体称其背后为**北京星河觉醒智能科技有限公司**（英文常称 Awaken AI），但官方条款只披露新加坡主体，股权关系未获官方确认【媒体报道】[虎嗅](https://www.huxiu.com/article/4900289.html)、[36氪](https://www.36kr.com/p/4083792724633984)

**一个必须提前说明的状态**：截至 2026-11-29，Tipsy 的 iOS 版已从 App Store 消失（[App Store 页面](https://apps.apple.com/us/app/tipsy-chat-live-your-story/id6572296119) 现跳转 Today），Apple 的公开查询接口返回 0 条结果【官方】[Apple lookup](https://itunes.apple.com/lookup?id=6572296119&country=us)；官网仍可访问；据 2026-10-30 的追踪，Android 版仍在 Google Play，Web 版可用【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。因此本文部分商店信息来自下架前的存档记录与第三方转引，下文会逐条标注。

---

## 1. 摘要

- **它是什么/定位**：一个 18+ 的 AI 角色扮演与互动故事平台，官方自称 "Tipsy AI Tavern"，主张 "Live Your Story"；不是"一个 AI 男友/女友"，而是"**角色库 + 创作者经济 + 多模态剧情**"——用户从公共角色库选角色，或自建角色/多角色世界，商店文案强调实时生图、生视频、语音通话、ScenePlay、角色日记与创作者分成【官方】[About Us](https://tipsy.chat/about-us)、【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。
- **目标用户**：18+；2025 年下半年从男性向转向女性向，媒体称其付费用户以 **30+ 轻熟龄女性**为主【媒体报道】[36氪/娱乐资本论](https://www.36kr.com/p/4083792724633984)。
- **核心循环**：发现角色 → 聊天（每条消息消耗宝石）→ 关系等级/日记/剧情节点 → 生图/生视频/语音 → 创作者发布角色并获得 3% 宝石分成 → 更多角色供给【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
- **变现**：订阅（3 档）+ 宝石内购 + 按消息计量。订阅只给月度蓝宝石额度，**不包含无限聊天**；记忆上限越高，每条消息越贵【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **规模信号**：2026 上半年收入 1,520 万美元（Appfigures，全球 AI 陪伴第 2）【媒体报道】[36氪](https://www.36kr.com/p/3975377407062537)；2026 年 8 月 MRR 约 1,700 万美元、DAU 不足 50 万（Sensor Tower，媒体转引）【媒体报道】[虎嗅](https://www.huxiu.com/article/4900289.html)；2026 年 7 月 ARR 已超 1 亿美元【媒体报道】[ARR Club](https://www.arr.club/tipsy/tipsy-arr-surpasses-100m-with-global-presence)。
- **差异化**：多模态（图/视频/语音/ScenePlay/Interactive Cinema）+ 极深角色创建（10 万字符描述、100 万字符背景、10 个世界书 JSON）+ 创作者分成，三者叠加形成供给飞轮【官方】[创建页](https://tipsy.chat/create)、[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)、【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。
- **最大教训**：需求真实、付费力强，但"按条计费 + 记忆收费 + 订阅仍计量"制造了持续差评，也是它最容易被替代的地方【用户反馈】[Chrome-Stats 评论汇总](https://chrome-stats.com/d/id6572296119/reviews)。
- **第二教训**：内容供给是冷启动与留存的飞轮——3% 分成、邀请码、发布世界，让创作者成为低成本获客与内容更新引擎【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)、【媒体报道】[Tech 星球](https://m.sohu.com/a/1105834921_250147)。
- **第三教训**：平台合规是单点故障。iOS 下架后，Tipsy 只剩 Web 与 Android；而它的 NSFW 政策（ToS 禁色情 vs 产品有 Limitless 开关）本身就是一颗定时炸弹【官方】[Terms](https://tipsy.chat/terms-of-service)、【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。
- **对 blur 的三句话**：把**角色档案/长期记忆**做成免费基础设施，而不是付费滑块；把**隐形管线**做成体验，而不是把模型成本转嫁给用户；用 **SillyTavern V2 角色卡 + 世界书 + 语言指纹**接住 Tipsy 最硬核的那批创作者。

---

## 2. 产品基本盘

| 维度 | 事实 | 来源 |
|---|---|---|
| 产品名 | Tipsy Chat: Live Your Story；旧称 Tipsy AI Tavern | 【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119) |
| 运营主体 | LIGHTSPEED INTELLIGENCE PTE. LTD.（新加坡） | 【官方】[Terms of Service](https://tipsy.chat/terms-of-service) |
| 关联主体 | Waffo.com Limited（香港，授权分销商）；LUMIEN COMPANY LIMITED（英国，网站支付 merchant of record） | 【官方】[Terms of Service](https://tipsy.chat/terms-of-service) |
| 中国母公司 | 北京星河觉醒智能科技有限公司（媒体据招聘资料披露；官方未确认） | 【媒体报道】[虎嗅](https://www.huxiu.com/article/4900289.html) |
| 成立/团队 | 公司 2024 年成立；媒体称团队 80% 来自耶鲁/北大/复旦，半数曾任职字节、阿里等 | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984) |
| 融资 | 媒体称已完成四轮、累计数千万美元，投资方包括五源资本、经纬创投、金沙江创投（据招聘资料，未获公司确认） | 【媒体报道】[虎嗅](https://www.huxiu.com/article/4900289.html) |
| iOS 上线 | 2024-08-15 | 【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119) |
| Android 上线 | 说法不一：2024 年 8 月（Insightrackr）vs 2025 年 1 月底（36氪），未定论 | 【媒体报道】[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social)、[36氪](https://www.36kr.com/p/4083792724633984) |
| 平台 | Web / iOS / Android / RuStore | 【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 主要市场 | 美国贡献收入最高；早期增长来自墨西哥/西班牙等西语市场；俄罗斯走 RuStore | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)、[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social) |
| iOS 状态 | 2026-10-22 前后从 App Store 消失；截至 2026-11-29 美/加/英/日等店面均无法访问 | 【官方】[Apple lookup 返回 0 条](https://itunes.apple.com/lookup?id=6572296119&country=us)；【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/) |
| 语言 | 商店文案自相矛盾：旧版称 10+ 种，新版称 20+ 种；官方站点有繁体中文（zh-tw）界面 | 【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119)、[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)；【官方】[zh-tw 创建页](https://tipsy.chat/zh-tw/create) |
| 定位 | 18+ AI 角色扮演与互动故事平台，"AI 酒馆" | 【官方】[About Us](https://tipsy.chat/about-us) |
| 目标受众 | 18+；媒体称 2025H2 转向女性向，付费用户以 30+ 女性为主 | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984) |

### 2.1 规模信号（全部为第三方估算，口径不一）

| 指标 | 数值 | 时间 | 来源 |
|---|---|---|---|
| App Store 评分 | 4.6 星 / 约 11,700 个评分 | 2026-10-08 存档 | 【应用商店】[CompanionHunt 转引](https://companionhunt.com/news/tipsy-chat-app-store/) |
| Google Play | 4.1 星 / 约 5.2–5.8 万条评价；100 万+ 安装 | 2026-10 | 【应用商店】[AdultAICompanions 转引](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)、[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/) |
| 半年收入 | 1,520 万美元（全球 AI 陪伴第 2） | 2026 H1 | 【媒体报道】[36氪 转引 Appfigures](https://www.36kr.com/p/3975377407062537) |
| 月经常性收入 | 约 1,700 万美元 | 2026-08 | 【媒体报道】[虎嗅 转引 Sensor Tower](https://www.huxiu.com/article/4900289.html) |
| ARR | 1 亿美元+ | 2026-07 | 【媒体报道】[ARR Club](https://www.arr.club/tipsy/tipsy-arr-surpasses-100m-with-global-presence) |
| DAU / MAU | DAU < 50 万；MAU 约 307–328 万 | 2026-08 | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)、[Tech 星球](https://m.sohu.com/a/1105834921_250147) |
| ARPPU / 付费率 | ARPPU 约 90–100 美元；付费率约 5% | 2026 | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984) |
| 创作者数 | 15 万+（商店文案） | 2026 | 【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119) |
| 估值 | 媒体称"数十亿美元" | 2026 | 【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)，**未验证** |

> 口径提醒：H1 总收入 1,520 万美元与 8 月单月 MRR 1,700 万美元并不矛盾——前者是上半年累计、后者是爆发后的单月经常性收入口径，不能直接相加或互推。但 7 月 ARR "$100M+" 与 8 月 MRR "$17M"（年化约 $204M）之间存在明显差距，说明第三方口径/时点并不一致，同样不宜直接换算。本文引用的收入/DAU 等经营数字均来自第三方估算，未见到官方财报或公告。

---

## 3. 核心体验拆解

### 3.1 Onboarding 与角色发现

- 首次进入是 **For You** 信息流；右上角标签筛选；点角色卡进入聊天；聊天框上方可选模型【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
- 首页同时承担 "showcase" 角色短视频：看到喜欢的角色，点 "Let Your Story Begin" 直接开聊【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
- 信息流标签包括 For You、Trending、Worlds、Latest、Popular、Following；Worlds 把多个角色放进同一设定【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)。
- 登录方式：邮箱、Google、Apple；注册时需填生日，并接收 Apple/Google 的年龄信号；必要时进入 k-ID 的人脸年龄估计/证件扫描/AgeKey【官方】[Age Verification](https://tipsy.chat/age-verification)。
- 这套 onboarding 的关键不是"注册"，而是**把发现成本压到一次点击**：视频封面 + 标签 + "Let Your Story Begin"。

### 3.2 角色创建：这是 Tipsy 最深的一道护城河

官方创建页给出的字段与上限（英文页与繁中页一致）：

| 字段 | 限制/说明 | 来源 |
|---|---|---|
| 类型 | 单角色 / 多角色故事（Multi-character） | 【官方】[创建页](https://tipsy.chat/create)、[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) |
| 名称 | 50 字符 | 【官方】[创建页](https://tipsy.chat/create) |
| 性别 | 必填 | 【官方】[创建页](https://tipsy.chat/create) |
| 背景 | 100 万字符；可上传 **10 个世界书 JSON** | 【官方】[创建页](https://tipsy.chat/create) |
| 声音 | 角色配音 | 【官方】[创建页](https://tipsy.chat/create) |
| 生图参考图 | 1 张，用于生图、生视频与 Interactive Cinema | 【官方】[创建页](https://tipsy.chat/create) |
| 描述 | 10 万字符，公开可见 | 【官方】[创建页](https://tipsy.chat/create) |
| 开场白 | 2 万字符 | 【官方】[创建页](https://tipsy.chat/create) |
| HTML 样式 | 可对 Description / Opening 做富文本标签 | 【官方】[创建页](https://tipsy.chat/create) |
| 介绍视频 | 可选，≤100MB | 【官方】[创建页](https://tipsy.chat/create) |
| 标语/留言/标签 | 110 / 2,000 / 10 个标签 | 【官方】[创建页](https://tipsy.chat/create) |
| 可见性/分级 | 公开或私有；SFW 或 Limitless（18+） | 【官方】[创建页](https://tipsy.chat/create) |
| 成人确认 | 必须确认角色为 18+ 且不侵权 | 【官方】[创建页](https://tipsy.chat/create) |

这说明 Tipsy 的用户不是"选一个 bot 聊天"，而是在**写一张可发布、可变现的角色卡**。平台上的头部角色卡甚至包含"角色扮演指令 / 记忆规则 / 愿望规则 / 玩家自主权"等完整章节【用户反馈】[官方平台上的公开角色卡示例](https://tipsy.chat/chat/1790869297082511982)——这既是供给优势，也是创作门槛。

### 3.3 聊天机制

| 机制 | 说明 | 来源 |
|---|---|---|
| 模型选择 | 聊天页可选不同模型，每个模型标注预估宝石/条 | 【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)、[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 短期记忆 | Max Memory Limit 可调，免费用户也可用到 100 万 token（受支持模型） | 【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 长期记忆 | Pinned Memory：Standard 2k、Premium 3k；Free 与 Get a Taste 没有；用于钉住关键设定与剧情点 | 【官方】[套餐页](https://tipsy.chat/billing/plans)、[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 记忆成本 | 记忆上限越高、聊天越长、回复越长，每条消息越贵 | 【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 关系等级 | 聊天提升关系等级，解锁奖励 | 【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) |
| Inspirations | 建议回复/开场灵感；免费 3 条，Standard 起无限 | 【官方】[套餐页](https://tipsy.chat/billing/plans) |
| 用户身份卡 | "Role Cards"（用户扮演的人设）：免费 3、Get a Taste 10、Standard 20、Premium 无限 | 【官方】[套餐页](https://tipsy.chat/billing/plans)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| 生图 | 聊天内生成，约 80 宝石/张；付费档优先、无水印 | 【媒体报道】[AdultAICompanions 实测](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| 生视频 | 同一宝石池，单条明显高于图片 | 【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| 语音通话 | 角色有 assigned voice，可通话/语音输入；ElevenLabs 提供语音 | 【官方】[Privacy Policy Annex A](https://tipsy.chat/privacy-policy)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| ScenePlay | 带选项的"电影化"分支剧情，节点配生成视觉 | 【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/) |
| Interactive Cinema | 创建页提到"互动影院"，用参考图驱动；具体玩法未在官方帮助页展开 | 【官方】[创建页](https://tipsy.chat/create)，细节**未验证** |
| Live Studio | 官方指南目录列出的功能，推测用于把聊天片段做成竖屏视频 | 【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)，细节**未验证** |
| 角色日记/剧情节点 | 随剧情解锁角色日记、故事时刻与新互动 | 【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/) |
| Time Corridor | 按时间整理的历史会话，可切列表/卡片视图 | 【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) |
| 回溯/分享/Reels | 支持回溯消息、分享与下载聊天、发布 Reels | 【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) |
| Limitless | 18+ 内容开关；iOS 需先在网页账号里开启，App 内才显示 | 【官方】[首页](https://tipsy.chat)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |

### 3.4 UI/UX 模式（从官方描述与公开页面可见）

- **角色卡即货架**：封面、标语、标签、分级、关系等级，一眼判断"要不要点进去"【官方】[创建页](https://tipsy.chat/create)。
- **成本前置**：输入框在发送前显示预估宝石消耗；Gem History 逐条记账【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。这是"透明"，也是"算计感"的来源。
- **进度游戏化**：关系等级、角色日记、剧情节点，把"聊天"包装成"养成"【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。
- **多模态即奖励**：关键时刻生图/生视频/语音通话，是情绪峰值，也是付费峰值【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)。
- **竖屏内容外循环**：Live Studio/Reels 把聊天高光转成可分享短视频，天然适配 TikTok/Reels 获客【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。

### 3.5 技术与模型

- 官方隐私政策 Annex A 列出的第三方 AI 提供方：**Google**（文本/图像/视频 + 内容安全）、**AWS**（文本）、**xAI**（文本）、**OpenAI**（图像 + 内容安全）、**ElevenLabs**（语音）【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 官方商店文案（镜像）称使用 **Claude Sonnet** 等模型；但隐私政策未列 Anthropic，【推断】可能是经 AWS Bedrock 接入，**具体链路未验证**【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119)、【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 公司设有 post-training 团队，目标是提升**人设一致性、情绪连贯性与成本竞争力**【媒体报道】[ARR Club](https://www.arr.club/tipsy/tipsy-arr-surpasses-100m-with-global-presence)。
- 成本策略：日常闲聊用低成本模型，复杂剧情/情绪识别/长期记忆/关系转折才用强模型【媒体报道】[Tech 星球](https://m.sohu.com/a/1105834921_250147)。这是"分层调用"，不是"单一最强模型"。

---

## 4. 商业模式

### 4.1 订阅档位（价格来自美区 App Store，权益来自官方套餐页）

| 档位 | 月费（US） | 年费（US） | 每月蓝宝石 | 角色卡（用户身份） | 置顶记忆 | Inspirations | 其他 |
|---|---|---|---|---|---|---|---|
| Free | $0 | — | 0 | 3 | 无 | 3 | 可创建角色、按条付宝石 |
| Get a Taste | $4.90 | $46.90 | 1,200 | 10 | 无 | 3 | — |
| Standard | $14.90 | $94.90 | 4,000 | 20 | 2k | 无限 | 无水印下载、部分档位优先生成 |
| Premium | $44.90 | $299.00 | 15,000 | 无限 | 3k | 无限 | 保存聊天、全部功能 |

- 权益与额度来源：【官方】[套餐页](https://tipsy.chat/billing/plans)。
- 价格来源：【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)（2026-10 读取美区 App Store 内购列表，含年费）；【媒体报道】[Bot & Bae](https://botandbae.com/tipsy-chat-review/) 给出同样的月费。
- **价格未能在官方页面复核**：官方套餐页只展示权益与 "$0.0/mo"，具体价格由客户端/商店下发；App Store 页面已于 2026-10 下架，无法直接核对【官方】[套餐页](https://tipsy.chat/billing/plans)。各区域价格不同，以上仅为美区。

### 4.2 宝石内购（美区）

| 宝石包 | 价格（US） | 备注 |
|---|---|---|
| 500 | $1.49 | 仅首购 |
| 1,000 | $5.90 | |
| 2,000 | $9.99 | |
| 4,000 | $19.90 | |
| 8,000 | $38.90 | |
| 15,000 | $69.90 | |
| 50,000 | $199.00 | 单价最优 |

来源：【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)、[Bot & Bae](https://botandbae.com/tipsy-chat-review/)（均转引 2026-10 美区 App Store 内购列表）。Android 端内购区间更宽，最高见 $649.99【应用商店】[APK 镜像站转引 Google Play](https://apkrewind.com/en/details/com-tipsyturbo-app/271)。

### 4.3 什么被付费墙挡住

- **每一条消息**：即使订阅，也要消耗宝石；订阅只提供月度蓝宝石额度，不包含无限聊天【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **记忆**：置顶记忆从 Standard 起才是权益；记忆上限越高，单条越贵【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **多模态**：生图、生视频、语音通话都走宝石池【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **身份卡槽位**：3 / 10 / 20 / 无限，按档位卖【官方】[套餐页](https://tipsy.chat/billing/plans)。
- **便利性**：优先生成、无水印下载、保存聊天记录、无限 Inspirations【官方】[套餐页](https://tipsy.chat/billing/plans)。

### 4.4 转化与留存机制

- **每日签到 / 任务 / 金币兑换 / 活动**：免费获得红宝石；红宝石永久有效，蓝宝石按月清零【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **蓝宝石"不用即焚"**：【推断】订阅用户会被推着在刷新日前消费，天然提高使用频次【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **关系等级 / 角色日记 / 剧情节点**：把"聊得多"转化为可见进度，是留存核心【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。
- **创作者分成**：他人花在你角色/多角色故事上的宝石，创作者拿 **3%**，以 Tipsy Coins 发放【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)；评测方也读到同一比例【媒体报道】[Bot & Bae](https://botandbae.com/tipsy-chat-review/)。
- **邀请码**：新手任务里可填邀请码换宝石，形成低成本拉新【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
- **无广告**：官方把"free from ads"作为卖点【官方】[About Us](https://tipsy.chat/about-us)。

### 4.5 单位经济（第三方估算）

- ARPPU 约 90–100 美元，付费率约 5%，MRR 约 1,700 万美元——**用不到 50 万 DAU 撑起 1,700 万美元月收入**，说明它做的是"高客单、低渗透"【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)、[虎嗅](https://www.huxiu.com/article/4900289.html)。
- 成本侧靠模型分层：便宜的模型接日常，强模型只用在关键剧情【媒体报道】[Tech 星球](https://m.sohu.com/a/1105834921_250147)。
- 但"订阅仍计量"会把高客单用户推向疲劳：评论中反复出现"$44.90 的 Premium 几天就用完"【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)。

---

## 5. 增长与分发

### 5.1 商店存在与 ASO

- App Store：名称 "Tipsy Chat: Live Your Story"，副标题 "AI Stories & RPG"，Lifestyle 类；下架前 18+、4.6 星、约 11,700 个评分、美区 Lifestyle 第 27 名【应用商店】[CompanionHunt 转引存档](https://companionhunt.com/news/tipsy-chat-app-store/)。
- Google Play：包名 `com.tipsyturbo.app`，开发者账号 "krachdev"（个人开发者名 + 达拉斯地址，与新加坡主体不一致），100 万+ 安装、Mature 17+、约 4.1 星【应用商店】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)、[Bot & Bae](https://botandbae.com/tipsy-chat-review/)。
- 商店文案高频词：AI character、AI roleplay、anime、RPG、fanfiction、AI companion、story；主打 "Live Your Story"、"AI Tavern"、"20+ languages"【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。【推断】这是一套典型的"品类词 + 题材词 + 情绪词"ASO 组合。
- 2026-10-30 Google Play 美区娱乐类畅销榜第 7【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。

### 5.2 社媒与 KOL

- 官方账号矩阵：Discord、Instagram、TikTok、YouTube、Facebook、X，均在 About 页列出【官方】[About Us](https://tipsy.chat/about-us)。
- 具体粉丝数/互动率**本次未能核验**（TikTok/IG/YouTube 页面在当前网络环境下不可访问）。
- TikTok 创作者分发 + **个人邀请码**：创作者发推广视频、带自己的邀请码，形成"内容—拉新—分成"闭环【媒体报道】[Tech 星球](https://m.sohu.com/a/1105834921_250147)。
- 第三方创作者平台记录约 21 位创作者发布过 Tipsy 赞助内容【媒体报道】[Bot & Bae 转引 Modash](https://botandbae.com/tipsy-chat-review/)。

### 5.3 买量

- 早期以自然流量为主；2026-08-24 起 Meta 活跃广告快速增加，2026-10 达到近千条【媒体报道】[Tech 星球 转引 Airbridge](https://m.sohu.com/a/1105834921_250147)。
- 同期月收入 90 天内增长约 21 倍、达到 1,130 万美元（Airbridge 估算）【媒体报道】[Tech 星球](https://m.sohu.com/a/1105834921_250147)。
- 2026-09 的渠道结构：排除广告资料库数据后，**AppLovin 占 77.20%**，是主要获量渠道；活跃素材量在 9 月 25 日达到峰值【媒体报道】[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social)。
- 创意套路：一条素材用 "Pick your handsome chat buddy" 展示角色轮换；另一条用 "after another bad date / I'm so tired of real guys / glad I have TipsyChat" 把"现实约会挫败 → AI 陪伴"讲成 15 秒故事【媒体报道】[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social)。
- 投放素材以角色卡/剧情片段为主，配合竖屏视频与 Reels 外循环【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。

### 5.4 区域策略

- 2025-08 的爆发主要来自**墨西哥、西班牙等西语市场**，单月新增 35 万+、下载环比近 10 倍【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)。
- 2026 年重心转向**北美**：36氪称 9 月美国用户贡献收入超过 50%【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)。
- 但 Insightrackr 对 2026-09 的监测显示：下载来源为墨西哥 22.18%、美国 21.62%、智利 7.70%；**收入 94.96% 来自美国**【媒体报道】[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social)。这与 36氪的"超过 50%"**不一致**——同为第三方估算，口径与样本不同，无法判断哪个更接近真实；两者共同支持的结论只有"新兴市场拉新、美国变现"。
- 支持 RuStore（俄罗斯），说明其渠道策略覆盖非 Google 生态【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- 欧洲：英国是第三大素材投放地（5.39%），但公开数据没有欧洲收入拆分；隐私政策单列 EEA/UK 的 GDPR 权利，说明欧洲是合规重点市场【媒体报道】[Insightrackr](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social)、【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 东南亚：本次未发现专门的运营/投放证据；20+ 语言覆盖不等于本地化运营，**未验证**。
- 多语言：官方商店文案称 20+ 种，旧文案称 10+ 种，存在不一致【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)、[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119)。

### 5.5 中国区

- 未发现 Tipsy 在中国大陆应用商店的上架记录；官方站点有繁体中文（zh-tw）界面，未发现简体中文版本【官方】[zh-tw 创建页](https://tipsy.chat/zh-tw/create)。
- 中国媒体把它归入"AI 陪伴出海"赛道，主要市场在北美/欧洲/西语区【媒体报道】[36氪](https://www.36kr.com/p/4083792724633984)。
- 【推断】短期不会以独立 App 进入大陆市场：产品定位 18+、含成人内容开关、且依赖海外模型/支付渠道。

---

## 6. 内容安全与合规

### 6.1 年龄门槛与年龄验证

- 条款与社区指南均要求 18+，且所有角色必须为 18+【官方】[Community Guidelines](https://tipsy.chat/community-guidelines)。
- 年龄验证分三步：填生日 → 读取 Apple/Google 的年龄信号 → 必要时由 k-ID 做人脸年龄估计、证件扫描或 AgeKey【官方】[Age Verification](https://tipsy.chat/age-verification)（页面更新于 2026-11-05）。
- 验证结果会保留到账号删除；自拍/证件在验证完成后删除【官方】[Age Verification](https://tipsy.chat/age-verification)。
- 这是一次明显的"补课"：2026-10 的评测还称其"仅自我声明 18+"，而 11 月的官方页面已写明 k-ID 验证【媒体报道】[Bot & Bae](https://botandbae.com/tipsy-chat-review/)、【官方】[Age Verification](https://tipsy.chat/age-verification)。【推断】与 App Store 下架、各地年龄法规收紧直接相关。

### 6.2 NSFW 政策：官方文本与产品行为互相矛盾

- Terms 与 Community Guidelines 明文禁止 obscene/pornographic content【官方】[Terms](https://tipsy.chat/terms-of-service)、[Community Guidelines](https://tipsy.chat/community-guidelines)。
- 但产品有 **Limitless** 18+ 开关，创建角色时可选择 Limitless 分级；首页直接提示 "Enable to show Limitless on iOS"【官方】[首页](https://tipsy.chat)、[创建页](https://tipsy.chat/create)。
- 评测称 Google Play 版本是 SFW-only，成人内容只在 iOS/Web/APK 可用【媒体报道】[Bot & Bae](https://botandbae.com/tipsy-chat-review/)。
- 结果：**同一产品存在两套内容规则**——法律文本一套、产品行为一套，执行尺度随模型/地区/审核波动。这是它最大的合规风险，也是 App Store 下架的最合理解释之一（但官方未说明原因）。【推断】

### 6.3 审核与举报

- 自动化检测 + 必要时人工复核；可移除内容、限制功能、封号【官方】[Terms](https://tipsy.chat/terms-of-service)。
- 举报入口：App 内举报或 legal@mail.tipsy.chat；儿童性剥削相关内容 48 小时内初审，并向 NCMEC CyberTipline 或执法机构报告【官方】[Community Guidelines](https://tipsy.chat/community-guidelines)。
- 声明遵守 18 U.S.C. §2257 / 28 C.F.R. Part 75 记录保存要求【官方】[Terms](https://tipsy.chat/terms-of-service)。

### 6.4 隐私与数据

- 收集：邮箱、用户名、生日、支付信息、聊天内容、语音、参考图、prompt、生成内容【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 用途包含"训练我们的 AI/ML 模型"，且**未描述 opt-out**；年龄验证数据明确不用于训练/广告【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 数据处理方：Google、AWS、xAI、OpenAI、ElevenLabs（均在美国）【官方】[Privacy Policy Annex A](https://tipsy.chat/privacy-policy)。
- 官方 FAQ 称聊天"传输与静态加密"，仅在自动标记/用户举报/法律要求时由人工读取；但第三方指出这与"五家供应商处理 + 可用于训练"存在张力【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)。
- 账号删除：立即停用，30 天后永久删除；但"热门公开角色"可被平台保留并继续运营【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
- 用户内容授权：永久、全球、可转授、可商业化的 license【官方】[Terms](https://tipsy.chat/terms-of-service)。

### 6.5 商店与监管摩擦

- **iOS 下架**：2026-10-22 前后从 App Store 消失；截至 10-30，Apple lookup 在美/英/加/澳等 53 个店面均无结果；Tipsy 与 Apple 均未说明原因【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。
- **Apple 指南更新**：2026-10-16 Apple 修订 App Review Guidelines，1.2 条进一步明确 UGC 内容与"收到通知后未整改"的处理；媒体将其解读为针对 AI 生成内容与隐藏功能【官方】[Apple Developer News](https://developer.apple.com/news/?id=92th7e5i)、【媒体报道】[虎嗅](https://www.huxiu.com/article/4900289.html)。媒体普遍将两者并置，但**没有证据证明直接因果**【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。
- **Google Play**：截至 2026-10-30 仍在架，Mature 17+；与 App Store 18+ 的评级不一致【应用商店】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。
- **RuStore**：作为俄罗斯渠道保留，订阅/退款规则单独处理【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
- **法律条款**：加州法、AAA 仲裁、集体诉讼弃权；退款由 Apple/Google 决定，当前周期不退【官方】[Terms](https://tipsy.chat/terms-of-service)、[订阅条款](https://tipsy.chat/subscription/terms)。

---

## 7. 用户口碑

> 以下为用户评论的**转述**，不是逐字引用；来源为商店评论聚合与评测方转引，属于二手【用户反馈】。

| 主题 | 正面 | 负面 | 代表转述 |
|---|---|---|---|
| 故事与角色 | 沉浸、可自定义、角色有个性、剧情可主导 | 长聊后重复场景、忘设定、答非所问 | 大意是：角色第三天求婚、第四天就忘了——一位用户把记忆断层写成了剧情【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews) |
| 创作工具 | 角色/世界创建深、可发布、创作者有分成 | 学习成本高、缺少记忆机制教程/tooltip | 大意是：官方没有教程，只能自己研究记忆机制【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews)；分成机制见【官方】[创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) |
| 付费 | 每日签到能白嫖、无广告 | 宝石消耗快、订阅仍计量、$44.90 档几天见底 | 大意是：订阅了却感觉不到价值，像变相收钱【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews)、【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)；无广告见【官方】[About Us](https://tipsy.chat/about-us) |
| 稳定性 | 更新频繁、支持响应快 | 崩溃/掉线/登录失效，失败回复仍扣宝石 | 有用户称 outages 浪费了已花的宝石【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews)；支持响应见【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| 内容尺度 | Limitless 能满足成人向 | 过滤器时松时紧、同一场景可能被拒 | 评测实测约 1/5 的场景被拒或软化【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) |
| 广告观感 | — | "thirst trap"式投放让人反感 | 有用户因社媒广告太擦边而转投其他产品【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews) |

**综合判断**：好评集中在"故事感/角色感/创作深度"，差评集中在"钱"和"记忆"。这两点恰好是 blur 可以用产品架构直接对冲的。

---

## 8. 对 blur 的设计启示

> 本节使用 `GLOSSARY.md` 的术语：角色卡、角色档案、世界书、用户身份卡、陪伴密度、隐形管线、防 AI 味、语言指纹、长期记忆、短期记忆、人设崩塌。

### 8.1 三个战略判断

1. **Tipsy 卖的不是"聊天"，是"可计费的关系进度"。** 关系等级、角色日记、ScenePlay、生图/生视频，都是把"关系"切成可售卖节点。blur 不应该卖进度条，而应该卖**关系本身的连续性**——这恰好是 Tipsy 最弱的地方。
2. **Tipsy 的护城河是供给，不是模型。** 它的模型来自 Google/AWS/xAI/OpenAI【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)，谁都能买；真正难复制的是 15 万创作者、头部角色卡和"发布—分成—再创作"的循环【应用商店】[App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119)、【官方】[创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。blur 的护城河应是**角色资产的可移植性 + 人设稳定性**，而不是"我们接了更强的模型"。
3. **Tipsy 的 iOS 下架证明：平台合规是产品架构问题，不是法务问题。** 内容分级、年龄验证、Web 兜底、数据留存，必须在 v1 就写进架构，而不是等审核被拒再补【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。

### 8.2 逐项映射

| blur 术语 | Tipsy 的做法 | 判断 | blur 应该怎么做 |
|---|---|---|---|
| **角色卡** | 平台内表单：50 字符名、10 万字符描述、2 万字符开场、100 万字符背景、10 个世界书 JSON、HTML 样式、声音、参考图、介绍视频 | 很深；【推断】私有格式、手写成本高、不能带走 | 做 **SillyTavern V2 PNG/JSON 导入 + 可视化编辑 + 导出**；让角色卡成为用户资产，而不是平台囚笼 |
| **角色档案** | 从公开资料看，没有独立的永久人格层；人格靠模型上下文 + 付费 Pinned Memory（2k/3k） | 【推断】人格锚点被记忆预算挤压，长聊容易崩（评论证据） | 档案独立于上下文，每轮强制注入；免费、不可被挤出、不可被"记忆上限"截断 |
| **世界书** | 有 "World Book"（10 个 JSON）+ Worlds 多角色；头部角色卡手写"记忆规则/愿望规则" | 有雏形，但触发机制与调试不透明 | 关键词触发 + 命中可见 + 冲突检测 + 多角色 World；把世界书做成"可测试、可版本化"的 |
| **用户身份卡** | "Role Cards" = 用户扮演的人设；3/10/20/无限，按档位卖 | 把"我是谁"做成配额，压制沉浸 | 免费无限；身份卡与长期记忆绑定；支持一人多身份、跨角色复用 |
| **陪伴密度** | 未见主动消息/延迟/回复长度配置；产品是"随叫随到" | 明显缺位 | 主动消息、延迟范围、回复长度、打扰时段四件套；把"有人在等你"做成核心体验 |
| **隐形管线** | 反向：把模型、记忆上限、每条宝石成本全暴露给用户 | 透明但破坏沉浸，制造"算计感" | 隐藏模型与成本；内部按任务分层调用；UI 只呈现"角色在思考/在忙" |
| **防 AI 味** | 无专门层；评论高频"重复、复读、AI slop、出戏" | 明显短板 | 每轮做复读检测、总结腔检测、人格跳脱检测；把"不 AI"做成品牌承诺 |
| **语言指纹** | 从创建页看，只有自由文本描述 + 示例对话，没有结构化规则 | 靠创作者手工，不可复用 | 行为化语言样本 + 规则（口头禅触发条件、句长、回避词、标点习惯）；可导入导出 |
| **长期记忆** | token 窗口 + Pinned Memory；记忆越多越贵 | 反向激励：关系越深，聊天越贵 | 系统自主判定写入、免费、可查看/可删除；用"关系里程碑"而不是"宝石余额"呈现 |
| **短期记忆** | Max Memory Limit 可调（最高 1M token） | 可调，但把 token 管理推给用户 | 自动管理；用户只感知"记得/不记得"，不需要懂 token |
| **人设崩塌** | 长聊忘记、角色换工作、第 4 天忘记求婚 | 核心未解 | 角色档案 + 长期记忆 + 防 AI 味三件套；把"人设稳定性"做成可验证的指标 |

### 8.3 值得抄的五件事

1. **角色卡即货架**：视频封面 + 标语 + 标签 + 分级，让发现成本趋近于零【官方】[创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
2. **Inspirations**：给 3 条建议回复，解决"第一句话不知道说什么"的空白焦虑；这是低成本、高转化的 onboarding 设计【官方】[套餐页](https://tipsy.chat/billing/plans)。
3. **关系等级 + 角色日记 + 剧情节点**：把"聊得多"变成可见进度，比纯聊天更耐玩【应用商店】[Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/)。
4. **创作者分成 + 邀请码**：3% 宝石分成、邀请码拉新，让创作者成为内容供给与获客的双引擎【官方】[创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
5. **关键节点多模态**：不是每条消息都生图，而是在情绪峰值生成一张图/一段视频/一次通话，作为奖励与付费点【媒体报道】[AdultAICompanions](https://adultaicompanions.com/en/reviews/tipsy-chat-ai)。

### 8.4 必须避开的五件事

1. **按条计费 + 订阅仍计量**：这是 Tipsy 差评的第一来源；用户会把"聊天"感知为"打车计价"【用户反馈】[Chrome-Stats](https://chrome-stats.com/d/id6572296119/reviews)。
2. **记忆按 token 收费**：等于惩罚"关系深"的用户；长期记忆应是基础设施，不是增值包【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)。
3. **把模型/成本暴露给用户**：模型选择器 + 每条估价，短期透明、长期出戏；用户不该为"用哪个模型"做决策【官方】[创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)。
4. **NSFW 政策自相矛盾**：ToS 禁色情、产品开 Limitless，等于把审核风险留给运气【官方】[Terms](https://tipsy.chat/terms-of-service)、[首页](https://tipsy.chat)。
5. **单一商店依赖**：iOS 下架后只剩 Web/Android；blur 应从第一天就做 Web 兜底 + 账号/资产可迁移【媒体报道】[CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/)。

### 8.5 Tipsy 没做完、blur 可以占的空白

1. **真正的长期陪伴**：主动消息、陪伴密度、跨月记忆、关系里程碑。从公开功能看，Tipsy 主要是"你来找我"，blur 可以做"我也会找你"。
2. **角色资产的工程化**：ST V2 导入、世界书调试器、语言指纹编辑器、角色卡版本管理——接住 Tipsy 最硬核的创作者。
3. **可信隐私**：不训练、可删除、端到端、模型供应商透明；Tipsy 的"E2E 声明 vs 五家供应商"是现成的反面教材【官方】[Privacy Policy](https://tipsy.chat/privacy-policy)。
4. **非性化的深水区**：【推断】Tipsy 靠 Limitless 拉动付费，却因此承受商店/监管风险；blur 可以做"PG-13 但情感浓度高"的长线叙事，换取更稳的分发。
5. **人设稳定性**：把"不崩"做成可验证的指标（长对话回归测试、角色口吻一致性评分），这是 Tipsy 评论里最痛的点，也是最适合用工程解决的。

### 8.6 如果只做三件事

1. **把 角色档案 + 长期记忆 做成免费、默认、不可关闭的"人格底座"**，直接对标 Tipsy 的"记忆付费滑块"。
2. **把 隐形管线 做成体验**：用户永远看不到模型和 token，只看到角色在思考；内部用分层模型控成本（Tipsy 已经证明这条路可行）。
3. **用 ST V2 角色卡 + 世界书 + 语言指纹 做创作者冷启动**：让 SillyTavern 社区的角色资产一键搬进来，形成"可移植的角色卡"心智。

---

## 9. 证据强度与未解问题

### 9.1 证据强度自评

- 一手来源：官方 About/Terms/Privacy/Community/Age/订阅 FAQ/订阅条款/套餐页/创建页/繁中创建页/创作者指南 PDF/首页，共 12 个页面；Apple lookup 接口 1 个；Apple 开发者公告 1 个。
- 二手来源：5 篇评测/追踪/数据解读、5 篇中文科技媒体/数据解读、3 个商店文案/数据镜像、1 个评论聚合。
- 最大限制：**Google Play 在当前网络环境不可直接访问**，其安装量/评分/文案均经第三方转引；**App Store 页面已下架**，评分与内购价格来自下架前的第三方读取；**未能登录产品实测**，聊天细节依赖官方指南 + 评测方实测。

### 9.2 未解问题

| 问题 | 为什么重要 | 现有证据 | 状态 |
|---|---|---|---|
| iOS 下架的真实原因 | 决定 blur 的合规红线与商店策略 | Apple/Tipsy 均未说明；[Apple 10-16 指南更新](https://developer.apple.com/news/?id=92th7e5i)；[CompanionHunt 时间线](https://companionhunt.com/news/tipsy-chat-app-store/) | **未验证** |
| 下架后 DAU/收入/留存 | 判断"失去 iOS"对大盘的实际伤害 | 只有下架前估算：[36氪](https://www.36kr.com/p/4083792724633984)、[虎嗅](https://www.huxiu.com/article/4900289.html) | **无法确认** |
| 北京星河觉醒与新加坡实体的股权关系 | 判断团队、资金来源与长期投入 | [虎嗅](https://www.huxiu.com/article/4900289.html)、[36氪](https://www.36kr.com/p/4083792724633984)；官方 [ToS](https://tipsy.chat/terms-of-service) 只列新加坡主体 | **部分验证** |
| 融资额与估值 | 判断竞争强度与补贴能力 | [虎嗅](https://www.huxiu.com/article/4900289.html)（据招聘资料）；[36氪](https://www.36kr.com/p/4083792724633984)（估值"数十亿美元"） | **未验证** |
| 实际使用的模型与版本 | 判断成本、质量与可复制性 | [App Store 文案镜像](https://spark.mwm.ai/en/apps/id/6572296119) 称 Claude Sonnet；[隐私政策](https://tipsy.chat/privacy-policy) 列 5 家供应商 | **部分验证** |
| NSFW 的真实边界与执法尺度 | 判断内容策略与审核成本 | [ToS](https://tipsy.chat/terms-of-service) 禁止 vs [首页](https://tipsy.chat) Limitless 开关；[评测](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) 称约 1/5 场景被拒 | **矛盾，未验证** |
| 记忆机制的写入/触发细节 | 判断技术差距与可追赶性 | [订阅 FAQ](https://tipsy.chat/subscription/faq)、[套餐页](https://tipsy.chat/billing/plans) 只有用户可调上限与 Pinned Memory 额度 | **未验证** |
| 付费率/ARPPU/留存曲线 | 判断商业模式可持续性 | [36氪](https://www.36kr.com/p/4083792724633984)：约 5% 付费率、$90–100 ARPPU（媒体估算） | **未验证** |
| 中国大陆可用性 | 判断市场机会 | [zh-tw 创建页](https://tipsy.chat/zh-tw/create) 证明有繁中；无大陆商店记录 | **未发现** |
| 创作者分成的结算门槛/周期 | 判断 creator economy 的可复制性 | [创作者指南](https://cdn.tipsy.chat/docs/creators-guide-en.pdf)：官方 3%，结算细节未展开 | **部分验证** |
| Google Play 是否仍在线 | 判断 Android 渠道现状 | [CompanionHunt](https://companionhunt.com/news/tipsy-chat-app-store/) 10-30 追踪称仍在架；本次无法直连 | **待复核** |

---

## 10. 来源清单

> 所有链接访问日期均为 **2026-11-29**，除非另注。类型按【官方】/【应用商店】/【媒体报道】/【用户反馈】标注。

| # | 来源 | 类型 | 支持内容 |
|---|---|---|---|
| 1 | [tipsy.chat](https://tipsy.chat) | 【官方】 | 官网存在、Limitless 开关、"Supported Cards" |
| 2 | [About Us](https://tipsy.chat/about-us) | 【官方】 | 定位、AI Tavern、无广告、公司主体、社媒矩阵 |
| 3 | [Subscription FAQ](https://tipsy.chat/subscription/faq) | 【官方】 | 免费/付费差异、记忆、蓝/红宝石、退款、RuStore |
| 4 | [Subscription Terms](https://tipsy.chat/subscription/terms) | 【官方】 | 自动续费、取消、退款归商店 |
| 5 | [Terms of Service](https://tipsy.chat/terms-of-service) | 【官方】 | 18+、禁止内容、2257、内容授权、仲裁 |
| 6 | [Privacy Policy](https://tipsy.chat/privacy-policy) | 【官方】 | 数据收集、训练、五家 AI 供应商、删除与保留 |
| 7 | [Community Guidelines](https://tipsy.chat/community-guidelines) | 【官方】 | 18+、禁止色情、举报、NCMEC |
| 8 | [Age Verification](https://tipsy.chat/age-verification) | 【官方】 | k-ID、Apple/Google 年龄信号、AgeKey |
| 9 | [创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) | 【官方】 | 功能地图、关系等级、3% 创作者分成、邀请码 |
| 10 | [套餐页](https://tipsy.chat/billing/plans) | 【官方】 | 四档权益、蓝宝石额度、角色卡/置顶记忆配额 |
| 11 | [创建页](https://tipsy.chat/create) | 【官方】 | 角色字段与字符上限、世界书 JSON、分级 |
| 12 | [繁中创建页](https://tipsy.chat/zh-tw/create) | 【官方】 | 中文本地化、世界书/互动影院字段 |
| 13 | [App Store 页面](https://apps.apple.com/us/app/tipsy-chat-live-your-story/id6572296119) | 【应用商店】 | 截至 2026-11-29 已 404/跳转 Today，证明下架 |
| 14 | [Apple lookup API](https://itunes.apple.com/lookup?id=6572296119&country=us) | 【官方】 | `resultCount: 0`，证明美区无 listing |
| 15 | [Apple Developer News, 2026-10-16](https://developer.apple.com/news/?id=92th7e5i) | 【官方】 | 1.2 条 UGC 内容审核更新（媒体解读为针对 AI 生成内容） |
| 16 | [Bot & Bae 评测](https://botandbae.com/tipsy-chat-review/) | 【媒体报道】 | 价格表、平台差异、创作者 3%、评论综述 |
| 17 | [AdultAICompanions 评测](https://adultaicompanions.com/en/reviews/tipsy-chat-ai) | 【媒体报道】 | 实测 14 天、价格/档位、记忆/图像成本、评论转述 |
| 18 | [CompanionHunt 下架追踪](https://companionhunt.com/news/tipsy-chat-app-store/) | 【媒体报道】 | 下架时间线、53 个店面、下架前评分/排名 |
| 19 | [Chrome-Stats 评论汇总](https://chrome-stats.com/d/id6572296119/reviews) | 【用户反馈】 | 好评/差评主题、代表性评论 |
| 20 | [36氪/娱乐资本论](https://www.36kr.com/p/4083792724633984) | 【媒体报道】 | 北京星河觉醒、DAU/MAU/MRR/ARPPU、女性向转向 |
| 21 | [虎嗅](https://www.huxiu.com/article/4900289.html) | 【媒体报道】 | 公司/融资、iOS 下架、Sensor Tower MRR |
| 22 | [Tech 星球（搜狐转载）](https://m.sohu.com/a/1105834921_250147) | 【媒体报道】 | 盈利、Meta 买量、TikTok 邀请码、模型分层 |
| 23 | [ARR Club](https://www.arr.club/tipsy/tipsy-arr-surpasses-100m-with-global-presence) | 【媒体报道】 | ARR $100M+、Awaken AI、post-training 团队 |
| 24 | [App Store 文案镜像（Spark）](https://spark.mwm.ai/en/apps/id/6572296119) | 【应用商店】 | 上线日期、150,000 creators、Claude Sonnet、10+ 语言 |
| 25 | [Google Play 文案镜像](https://tipsy-chat-character-ai-chat.apk.cafe/) | 【应用商店】 | 20+ 语言、ScenePlay、语音、角色日记、创作者变现 |
| 26 | [Insightrackr 2026-09 榜单](https://blog.insightrackr.com/docs/blog_Sep-2026-Top-AI-Social) | 【媒体报道】 | Google Play 上线时间、9 月收入/下载排名、AppLovin 77.20%、美国收入 94.96%、素材创意 |
| 27 | [APK Rewind](https://apkrewind.com/en/details/com-tipsyturbo-app/271) | 【应用商店】 | Google Play 包名/开发者、100 万+ 安装、Mature 17+、内购 $1.49–$649.99 |
| 28 | [36氪 转引 Appfigures/Decrypt](https://www.36kr.com/p/3975377407062537) | 【媒体报道】 | 2026 H1 全球 AI 陪伴收入榜、Tipsy 1,520 万美元 |
| 29 | [公开角色卡示例](https://tipsy.chat/chat/1790869297082511982) | 【用户反馈】（用户内容） | 头部角色卡的"角色扮演指令/记忆规则/玩家自主权"写法 |

---

### 附：本文没有做的事

- 没有注册/登录 Tipsy 实测聊天，因此"回复质量、延迟、记忆实际表现"主要依赖评测方的一手体验转述。
- 没有抓到 Google Play 原始页面（网络不可达），安装量/评分/文案均经镜像或媒体转引。
- 没有拿到 Tipsy 的官方融资公告、官方下架声明或官方价格页，因此相关数字均标注为媒体报道/未验证。
