# Tipsy Chat 角色系统与记忆模型：数据形状研究

- 研究日期：2026-11-29
- 研究对象：**Tipsy Chat: Live Your Story**（[tipsy.chat](https://tipsy.chat)）
- 关联文档：[Tipsy Chat 产品研究](./2026-11-29-tipsy-ai-companion-app.md)（本文不重复商业、增长、合规）
- 研究范围：只查角色卡、角色档案/人格锚点、世界书、用户身份卡、会话、长期记忆、关系/日记/剧情节点的**实体关系与字段形状**；商业、增长、合规不在本文重复。
- 方法：官方页面、官方 PDF、公开角色页、Web 客户端公开静态资源（JS bundle）中的界面文案与接口定义。**未登录、未调用私有接口、未提交任何写操作。**
- 证据标记：
  - **【已证实】** 官方页面/PDF/公开角色页原文，或公开客户端代码中可直接读到的字段名、接口路径、界面字符串。
  - **【推断】** 基于上述证据的判断，不是官方声明。
  - **【未验证】** 访问不到、只有二手转述，或服务端实现无法从公开资源确认。

> 阅读提醒：客户端代码里的接口路径只能证明“客户端会这样调”，不能证明服务端一定这样存。凡是涉及“服务端如何检索/注入/持久化”的结论，本文一律标【推断】。所有来源访问日期均为 **2026-11-29**。

---

## 1. TL;DR

Tipsy 的实际数据形状是**“角色中心 + 账号级资产 + 会话级上下文 + 角色级置顶记忆”的混合模型**：

- **Character** 是中心实体。单角色和多角色故事（Worlds）共用同一套角色创建/存储路径；多角色故事的内部标记是 `character_type=2`、`role_character_ids`（最多 20 个成员角色），并额外带一个故事级用户身份（`user_role_name` / `user_role_profile`）【已证实】（客户端）+【推断】。
- **World Book** 不是角色内嵌 JSON，而是**账号级独立实体**：可私有/公开/内容保护，可被多个角色/故事引用，引用时按 `pinned_version` 锁版本；角色详情里会提示“Character uses vX. Showing latest vY.”并提供 Update【已证实】（客户端）。
- **Role Card** 是**账号级身份卡定义**（`profile_card`），但每个角色会在 `character_memory` 里保存一份该角色的用户档案副本；会话里还可以再有一份“当前角色卡副本”，并出现“副本与中心不一致，是否同步”的提示。身份卡数量 3/10/20/无限是**拥有数量**，不是同时启用数；一个会话同时只有一个生效身份【已证实】（客户端）+【推断】。
- **一个角色可以有多条会话**：`/conversation/list` 返回 `active_conversation` + `saved_conversations`，可切换、重命名、删除；新会话会保存旧会话。Time Corridor 是“按时间排列的最近聊天列表”，不是单条会话内部的时间线【已证实】。
- **长期记忆没有单一归属**：聊天上下文按会话；Pinned Memory 按**角色**（一个用户在该角色下只有一段 `pin_memory_content` 文本）；角色日记按**角色 + 日期**；关系等级在 UI 上是**按会话**（新会话会重置），但接口只传 `character_id`。这是 Tipsy 最容易被误读的地方【已证实】（客户端）+【推断】。
- **Pinned Memory 的 2k/3k 是字符数，不是 token**。它是用户手写的一段文本，不是系统自动写入的记忆条目列表，也不是独立于上下文的人格层；它会进入 token 预算并影响每条消息的宝石消耗【已证实】（客户端）+【官方 FAQ】。
- **没有找到角色卡版本化的证据**。客户端没有角色版本字段/版本提示；有版本概念的是 World Book（`published_version` / `pinned_version`）和多角色故事的 `version_change`。角色编辑看起来是原地更新 + 审核，是否影响旧会话无法从公开资源确认【未验证】。

**仍然没有一手证据的问题**：世界书上传 JSON 的顶层 schema 与是否兼容 SillyTavern；世界书关键词匹配的扫描范围/优先级/多书冲突；角色编辑是否影响已有会话；关系等级到底存在会话还是角色上；角色日记/每日总结是否会被重新注入提示词；Role Card 切换对历史消息是“改写”还是“仅显示层更新”；各模型的具体费率与上下文窗口。

---

## 2. 实体关系图

### 2.1 文本图（带证据强度）

```
Account（账号）
├─ RoleCard / profile_card ................ 账号级身份卡定义（1..n）
│    └─ 被复制/绑定到 CharacterMemory ..... 每个角色一份用户档案副本
│         └─ 被复制到 Conversation ........ 每个会话一份“当前角色卡副本”
├─ WorldBook ............................. 账号级世界书（1..n，可公开/保护/私有）
│    └─ Character ↔ WorldBook ............ 多对多引用；每个角色锁一个 pinned_version
└─ Character ............................. 角色/多角色故事（1..n）
     ├─ (character_type=2) MemberCharacter  多角色故事最多 20 个成员
     ├─ Conversation .................... 1..n（1 条 active + 多条 saved）
     │    ├─ Message ..................... 1..n
     │    └─ PersonaCopy ................. 会话级角色卡副本
     ├─ CharacterMemory .................. 角色级：pinned_memory + user_profile 副本
     ├─ RelationshipState ................ UI 上按会话；接口按 character_id
     ├─ DiaryEntry ....................... 角色 + 日期（用户日记 + 角色日记）
     └─ Plot / StoryCard ................. 角色级用户创作剧情卡（不是进度节点）
```

### 2.2 关系与证据强度

| 关系 | 基数 | 证据强度 | 关键证据 |
|---|---|---|---|
| Account → RoleCard | 1:n | **强** | `/user/profile_card/{set,list,get,delete,set_default}`；Role Card Center |
| Account → WorldBook | 1:n | **强** | `/world_book/{create,list/mine,list/favorite,delete}`；`mine` / `Reference Existing` |
| Character ↔ WorldBook | m:n，按角色锁版本 | **强** | `world_book_ids`、`reference/list?character_id`、`pinned_version`、`reference/upgrade` |
| Character → Conversation | 1:n，1 active + saved | **强** | `/conversation/list` 返回 `active_conversation` + `saved_conversations` |
| Conversation → PersonaCopy | 1:1（当前副本） | **强** | `character_memory/add_user_profile` 可带 `conversation_id`；UI 说“current role card copy” |
| Character → CharacterMemory | 1:1（按用户） | **强** | `get_pin_memory` / `update_pin_memory` / `get_user_profile` 都只传 `character_id` |
| Character → RelationshipState | 1:1 或 1:n（不明确） | **中** | UI 说“in this chat”“new chat 会重置”；接口只传 `character_id` |
| Character → DiaryEntry | 1:n（按日期） | **强** | `/user/character/chat_diary/get` + `diary_date`；无 `conversation_id` |
| Character → Plot/StoryCard | 1:n | **强** | `/plot/create` 传 `character_id`；`/plot/list/character` |
| Character(type=2) → MemberCharacter | 1:n，≤20 | **强** | `role_character_ids`、`You can only select up to 20 characters` |

---

## 3. 逐项证据

### 3.1 角色卡（Character）：字段、上限、运行时入口、版本

#### 结论

Tipsy 的角色卡是一张**可发布、可变现、带 HTML 表现层和多角色变体**的卡；字段上限非常深，但**没有独立的“角色档案”实体**，也没有用户可见的角色版本。运行时把一组静态字段打包成 snapshot 传给聊天服务；真实聊天里各字段的注入顺序/模板不可见。

#### 3.1.1 官方创建页字段与上限

来源：【官方】[创建页](https://tipsy.chat/create)、[繁中创建页](https://tipsy.chat/zh-tw/create)。

| 字段 | 上限/说明 | 证据 |
|---|---|---|
| 类型 | 单角色 / 多角色故事（Multi-character） | 【已证实】创建页、创作者指南 |
| 名称 | 50 字符 | 【已证实】`0/50` |
| 性别 | 必填；male / female / non-binary | 【已证实】创建页 + 创作者指南 |
| Background | 1,000,000 字符；有 `show_background` 公开开关 | 【已证实】`0/1,000,000`；代码 `background` + `show_background` |
| World Book | 0/10；上传 JSON（编辑器另支持 TXT） | 【已证实】`World Book0/10`、`Upload JSON` |
| Sound | 角色配音 | 【已证实】创建页 |
| Reference Image | 0/1；用于生图、生视频、Interactive Cinema；为空时用封面图 | 【已证实】创建页原文 |
| HTML Styling | 对 Description & Opening 做富文本标签 | 【已证实】创建页 |
| Description | 100,000 字符；公开可见 | 【已证实】`0/100,000` |
| Opening | 20,000 字符 | 【已证实】`0/20,000` |
| 介绍视频 | 可选，≤100MB | 【已证实】创建页 |
| Tagline | 110 字符 | 【已证实】`0/110` |
| Creator's Note | 2,000 字符 | 【已证实】`0/2,000` |
| Tag | 0/10 个 | 【已证实】`0/10` |
| 可见性/分级 | 公开/私有；SFW / Limitless（18+） | 【已证实】创建页 |
| 成人确认 | 必须确认角色为 18+ 且不侵权 | 【已证实】创建页 |

创建页没有露出、但客户端表单里存在的进阶字段【已证实】（客户端）：

| 字段 | 上限/说明 | 证据 |
|---|---|---|
| Scenario | 3,000 字符 | 创建表单校验 `ey.length>3e3` |
| Example Dialogues | 20,000 字符 | `maxLength:2e4`、`charDialogStyle` |
| Reply Setting | 2,000 字符 | `maxLength:2e3`、`reply_requirement` |
| Conversation Style | 预设/自定义风格键 | `conversation_style`、`/character/get_conversation_style` |
| Output Format | HTML/CSS + 叙事节奏等 | `output_format_config`；文案见下 |
| Card Tagline | 与公开 Tagline 分开存储 | `card_tagline` |

> 原文（创建页）："World Book0/10 / Upload JSON"；"Reference Image0/1 / Used as the reference for image generation, video generation, and Interactive Cinema. If left empty, your cover image will be used."；"HTML Styling / Rich tags for Description & Opening"。

#### 3.1.2 多角色 / Worlds：不是独立“世界表”，而是角色的一种类型

【已证实】（客户端）创建提交时：

```js
character_format: 2 === eM ? "multi_character" : "character"
```

并且只有 `character_type=2` 时才带 `role_character_ids`；成员上限 20：

```js
// 多角色成员选择
2 === V && new Set(Q || []).size > 20
// 文案
"You can only select up to 20 characters"
```

多角色故事还有自己的标题、简介、背景、Opening、故事级用户身份、世界书、plot 文件、默认模型和最小记忆：

- "A unique title for your story."
- "A brief description of your story. This will be displayed on the story card and home page."
- "Describe anything you want about your story, such as the setting, world building, characters, plot elements, or any other details. You can also upload a novel or script directly."
- "Enter the name of the character the user will play in the story."
- "The user’s identity, personality, and background will be known to other characters as part of the story."
- "Stories use a different default model than characters. Each multi-role story also has a minimum memory length that cannot be set below its required value."
- "This character's own Greeting is not used in multi-character chats."

【推断】（强）Tipsy 的 “World” 是**多角色故事的展示名**，底层仍是一条 Character 记录（`character_type=2`），带 `role_character_ids`、`user_role_name`、`user_role_profile`、`chat_group`。公开路由 `/world/:game_id`、创作页 `/create/story`、聊天页 `/chat/story/...` 都在指向同一个东西。没有看到独立的 `world` 表或 `world_id` 字段。

#### 3.1.3 运行时入口：测试聊天的 snapshot 是最直接的字段证据

【已证实】（客户端）创建页的 Test Chat 会构造如下对象，并在字段变化时带 `snapshot_revision` / `generation` 更新：

```js
{
  version: 1,
  character_id,
  name,
  description,
  opening,
  background,
  gender,
  scenario,
  conversation_style,
  dialog_style,
  world_book_keys,
  plot_file_key,
  reply_requirement
}
```

这说明至少测试聊天把以下字段当作一个整体快照消费：**description、opening、background、scenario、conversation_style、dialog_style、world_book_keys、plot_file_key、reply_requirement**。真实聊天页的历史请求则是：

```js
POST /chat/history
{
  character_id,
  sequence: "0",
  size: 10,
  language_code,
  chat_mode: "group_chat",
  render_html: true,
  include_media: true
}
```

【推断】真实聊天由服务端按 `character_id` 解析角色字段并拼提示词；客户端看不到注入顺序。`description` 更像公开货架文案，`background` 更像长背景/设定；计费文案只说“character background”计入 token，没有说 description，进一步支持这个分工。

#### 3.1.4 HTML 样式如何进入运行时

【已证实】（客户端）HTML 不是只存在描述里，而是有独立的富文本字段：

- `tagline`（富文本 Description）/ `greeting_rich_text`（富文本 Opening）
- `optimization_code` / `output_format_config`
- 聊天历史请求带 `render_html: true`
- 角色页会渲染 `<h2>`、`<strong>`、内联颜色、`<hr>` 等；公开角色页可直接观察到【官方】[公开角色页](https://tipsy.chat/chat/1790869297082511982)

界面原文：

> "Style the description card with HTML. Wrap it in `<html-box></html-box>` for JavaScript support and better rendering."
>
> "Style your opening with HTML — put dialogue in `<message></message>`, narration in `<narration></narration>`, and any visual card in `<html-box></html-box>` (required for JavaScript)."
>
> "If your HTML contains JavaScript code, you must wrap it with `<html-box></html-box>` tags. JS can only run inside html-box."

【推断】HTML 主要进入**表现层**（客户端渲染），同时 `<message>` / `<narration>` 的结构可能被用于提示词格式；具体是否把 HTML 原样送模型，公开资源无法确认。

#### 3.1.5 Voice / Reference Image

【已证实】（客户端）角色保存时：

```js
voice_param: { voice_id, speed }
voice_selection: {
  source: "official" | "custom",
  voice_param: { voice_id, speed },
  custom_voice_id, speed
}
voice_supported
default_greet_voice
```

- 官方指南说明：引号内对白用角色主声音读，单引号表示配角/内心独白，不用主声音读【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) 第 3.2 节。
- Reference Image 保存为 `reference_image_key` / `reference_image_url` / `reference_image_source` / `reference_image_cover_key`；为空时回退封面【已证实】（客户端）+【创建页】。

#### 3.1.6 角色是否有版本概念？

**结论：没有找到角色卡版本化的证据。**

- 客户端没有 `character_version`、`published_version`、`character.version` 之类的角色字段；也没有“角色已更新到 vX”的提示。
- 有版本概念的是 **World Book**：`published_version` / `pinned_version` / `has_update` / `reference/upgrade`，详情页原文 "Character uses v{{pinned}}. Showing latest v{{latest}}."【已证实】（客户端）。
- 多角色故事在最近聊天项里有 `version_change`，说明 story/game 有版本变更信号；但这不等于单角色卡版本【已证实】（客户端）。
- 创作者指南的政策是：“If your public character has a large number of users, we do not allow major changes that may affect the user experience...”【官方】[Creator's Guide](https://tipsy.chat/creators-guide)。这更像**审核/稳定性政策**，不是技术版本锁。

【未验证】角色编辑是否会让已有会话立即使用新描述/新开场；从公开资源看不到会话级角色快照或版本锁。对比之下，World Book 的版本锁是明确存在的。

#### 3.1.7 角色卡导入：Tipsy 实际接的是 Character.AI，而不是 SillyTavern

【已证实】（客户端）客户端存在一条“从其他平台导入聊天”的流程，文案：

> "Unsupported format. Use an HTML or JSONL chat, or a JSON or PNG character card."
>
> "Use **CAI Tools** to directly collect your chat from other platforms and export it as JSONL. Then download the character card too (Character → Download → Character Card)."
>
> "Supported formats: HTML / JSONL / JSON / PNG (character card only). Maximum file size: 20 MB, or 50 MB for a saved page"
>
> "Group chats can't be imported yet."
>
> "Example messages can't be imported. In CAI Tools, export the chat as Tavern or Readable format."

这说明 Tipsy 支持 **JSON/PNG 角色卡 + HTML/JSONL 聊天记录** 的导入，但入口围绕 **CAI Tools**（Character.AI 导出工具），不是 SillyTavern。客户端 bundle 里没有看到 `SillyTavern`、`character_book`、`spec_version`、`first_mes` 等 ST V2 字段的直接解析代码。

【推断】Tipsy 的导入器可能是服务端做格式识别与字段映射；它可能兼容部分 ST 风格 PNG/JSON，但公开客户端没有证据。对 blur 的含义：**“接住 SillyTavern 创作者”仍是空白**，Tipsy 目前抢的是 Character.AI 迁移用户。

---

### 3.2 角色档案 / 人格锚点：Tipsy 有没有独立于聊天的永久人格层？

#### 结论

**没有独立的 CharacterProfile 实体。** Tipsy 的人格层就是角色卡上的静态字段（description / background / scenario / conversation_style / dialog_style / reply_requirement），它们在运行时被打包进上下文；没有单独的“档案”表、没有不可变快照、没有版本。

**Pinned Memory 不是人格锚点，也不是系统自动写的剧情记忆。** 它是**每个角色一段、用户手写、按字符计上限的文本**，可以放“关键角色设定和剧情节点”，但结构上只是上下文里的一段 pinned 文本，会占用 token 并影响宝石消耗。

#### 3.2.1 Pinned Memory 的真实形状

【已证实】（客户端）接口：

```js
POST /character_memory/pin_memory/limit   { character_id } -> { pin_memory_limit }
POST /character_memory/get_pin_memory     { character_id } -> { pin_memory_content }
POST /character_memory/update_pin_memory  { character_id, pin_memory_content }
```

关键点：

- **只有一个 `pin_memory_content` 字符串**，不是数组，没有条目 id/title，也没有 conversation_id。
- 取/存都只传 `character_id`；没有“第几条 pin”的概念。
- 客户端默认 fallback 是 `2e3`（2000）。
- 输入框计数直接用字符串长度：

```js
w = m.length
b = pin_memory_limit
_ = w > b   // 超限
```

- 界面文案把单位标成 **characters**：

> "2k Pinned Memory" / "3k Pinned Memory" / "4k Pinned Memory"
>
> "characters"
>
> "Anything beyond the limit won't be remembered."

因此 **2k/3k 是字符数，不是 token**。这和“Max Memory Limit 用 token”是两套单位。

#### 3.2.2 谁写、写什么、存在哪

| 问题 | 答案 | 证据 |
|---|---|---|
| 谁写 | 用户手动写；没有自动写入/自动摘要写入的证据 | 弹窗只有文本框 + Save；无“自动生成/系统写入”入口 |
| 写什么 | FAQ 说“key character settings and plot points”；可以是人格设定，也可以是剧情点 | 【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq) |
| 存在哪 | 服务端 `character_memory`，按 `character_id`（+ 当前登录用户） | 【已证实】（客户端）接口 |
| 上限 | Standard 2k / Premium 3k 字符；Free 与 Get a Taste 无 | 【官方】[套餐页](https://tipsy.chat/billing/plans)、FAQ；客户端 `pin_memory_limit` |
| 是否进上下文 | 是；计费文案明确把 pinned memory 算进 token | 【已证实】（客户端）"This includes your active messages, character background, pinned memories, and the bot's replies." |
| 是否跨会话 | 接口只有 character_id，没有 conversation_id；**推断为同一角色的所有会话共享** | 【推断】（强） |
| 是否自动维护 | 没有自动写入/自动清理/条目化管理的证据；客户端只有手动编辑入口 | 【推断】 |

#### 3.2.3 它是不是“永久人格层”？

不是。理由：

1. 它和聊天历史、角色背景、bot 回复一起被列进 token 计费；它是**上下文的一部分**，不是上下文之外的独立层。
2. 它只有一段文本，没有结构化字段（没有“身份/语气/禁忌/关系”等分区）。
3. 它由用户手动维护；系统不会在长聊中自动重写它。
4. 它会影响每条消息的宝石成本；不是免费的人格底座。

【推断】Tipsy 的“人设稳定性”主要靠：角色卡 background/description + conversation_style/dialog_style/reply_requirement + 用户手动 pinned memory。长聊时，背景和 pinned memory 都会占用同一个 token 预算；角色卡背景越深，留给聊天历史的预算越少。

#### 3.2.4 2k/3k/4k 的差异

- 公开套餐页（2026-11-29）：Standard **2k Pinned Memory**、Premium **3k Pinned Memory**；Free / Get a Taste 锁定【官方】[套餐页](https://tipsy.chat/billing/plans)。
- 客户端套餐卡还出现 **4k Pinned Memory** 和 **Deluxe** 档；同一份代码里 Free/Get a Taste 的 memory 文案甚至写 **Up to 2M of memory**，而公开套餐页写 **Up to 1M of memory**【已证实】（客户端）。

【推断】客户端里存在多套套餐文案/实验（或未上线的 Deluxe 档）。本文以公开套餐页的 2k/3k、1M 为准；4k/2M/Deluxe 标为**未验证**，不能当作当前线上权益。

另外，关系奖励里出现 `pin_memory_` 类型和 "Memory Pin Limit ↑" 文案，说明高关系等级可能提高 Pinned Memory 上限；具体数值、是否与订阅上限叠加，未验证【已证实】（客户端）+【未验证】。

---

### 3.3 世界书（World Book）：格式、触发、归属、叠加

#### 结论

Tipsy 的 World Book 是**账号级独立实体**，不是角色内嵌的 `character_book`，也不是 SillyTavern 世界书。它的条目是扁平的自定义结构：`title` + 逗号分隔的 `keys` + `content` + `enabled` + `metadata.constant`。角色/故事通过 `world_book_ids` 引用它，并按 `pinned_version` 锁版本；世界书更新后，角色不会自动跟随，需要点 Update。

#### 3.3.1 实体字段

【已证实】（客户端）`/world_book/*` 接口与详情页映射：

```js
{
  world_book_id,
  title,
  description,
  cover_url,
  cover_key,
  source_file_key,
  status/visibility,          // private | public | protected
  review_status,
  published_version,
  entry_count,
  entries: [...],
  has_update,
  pinned_version,
  is_stale_grayed,
  linked_characters: [{ character_id, nickname, image_url, description }]
}
```

- `visibility`：`private` / `public` / `protected`（内容保护，读者看不到条目正文）【已证实】（客户端）。
- `linked_characters`：最多 10 个角色【已证实】（客户端）。
- 可收藏、可按 creator 列表、可搜索、可引用现有书【已证实】（客户端）。

#### 3.3.2 条目字段

【已证实】（客户端）编辑器与校验逻辑：

```js
{
  id,
  title,                 // 条目名，上限 200 字符
  keys,                  // 逗号分隔的字符串，不是数组；上限 10,000 字符
  content,               // 命中后注入的文本
  enabled,               // 是否启用
  metadata: { constant } // true 时不需要 keys，视为常驻条目
}
```

校验：

```js
e.enabled &&
(e.metadata?.constant === true || e.keys.split(",").some(k => k.trim())) &&
!!e.content.trim()
```

界面文案：

> "Separate multiple Keys with commas"
>
> "Write the world lore to inject when Key triggers"
>
> "Enable Entry"

这说明可见的触发机制是：**关键词命中 → 注入 content；`constant` 条目不需要关键词，按 UI 语义应为常驻注入**【推断】。没有看到 SillyTavern 的 `secondary_keys` / `selective` / `scan_depth` / `insertion_order` / `position` / `token_budget` / `case_sensitive` 等字段【已证实】（客户端）。

#### 3.3.3 上限

【已证实】（客户端）主 bundle 里的限制表：

```js
{
  books: 10,
  linkedCharacters: 10,
  title: 255,
  description: 200,
  entryTitle: 200,
  keys: 10000,
  fileBytes: 2097152,
  coverBytes: 5242880,
  background: 1000000
}
```

对应：

- 每个角色最多 **10 本**世界书（创建页 `World Book0/10`）。
- 每本世界书最多关联 **10 个角色**。
- 书名 255 字符、书简介 200 字符、条目标题 200 字符、关键词合计 10,000 字符。
- 上传文件 ≤ **2MB**；封面 ≤ 5MB。

#### 3.3.4 上传格式：JSON/TXT，但顶层 schema 不可见

【已证实】（客户端）：

- `Upload JSON`（`accept: ".json,application/json"`）
- `Upload TXT`（`accept: ".txt,text/plain"`）
- "Only TXT or JSON files are supported."
- "Only one TXT file can be attached. Multiple files are supported for JSON world books."
- "File size exceeds 2MB."
- "Detected {{count}} entries"
- "Invalid world book file"

上传后由服务端解析并返回已归一化的 entries；客户端只负责把返回的 entries 映射成 `{title, sourceFileKey, entries}`【已证实】（客户端）。

【未验证】上传 JSON 的顶层是数组、`{entries:[...]}`，还是 ST 的 `{entries:{uid:...}}`，从公开客户端看不到。可以确定的是**归一化后的内部形态**就是上面的扁平条目；不能确定它是否接受 ST V2 世界书。

#### 3.3.5 归属：账号级，不是角色级

【已证实】（客户端）：

- `world_book/list/mine`、`list/favorite`、`list/creator`、`create`、`delete`、`favorite`
- `world_book/character/link` / `unlink`，参数 `{ world_book_id, character_id }`
- `world_book/reference/list`，参数 `{ character_id }`
- 角色保存时用 `world_book_ids`；运行时快照用 `world_book_keys`

界面文案：

> "When you reference a public or content-protected World Book in your character or story, it appears on that character’s or story’s details page. Other creators can open the World Book’s details, add it to their favorites, and reference it in their own stories."

【推断】（强）World Book 属于**账号**，可被多个角色/故事引用；角色只持有引用和版本 pin，不拥有书本身。

#### 3.3.6 版本：角色锁 pinned_version

【已证实】（客户端）角色引用元数据里保存：

```js
referenceMeta[characterId][worldBookId] = {
  pinnedVersion,
  hasUpdate
}
```

世界书详情页：

> "Character uses v{{pinned}}. Showing latest v{{latest}}."

并提供 `Update` 按钮，调用 `world_book/reference/upgrade`（`{ world_book_id, character_id }`）。

【推断】每个角色对每本世界书锁一个版本；书更新后角色仍用旧版，直到用户/创作者点 Update。这正好对应 blur 草案里的“世界书绑定”，但 Tipsy 是**引用 + 版本 pin**，不是默认复制。

#### 3.3.7 多本世界书如何叠加/冲突

- 运行时 snapshot 传的是 `world_book_keys` 数组，最多 10 本【已证实】（客户端）。
- 没有看到优先级、冲突检测、互斥组、扫描预算的 UI【已证实】（客户端）。
- `constant` 条目可以常驻；普通条目按 key 触发【已证实】（客户端）。

【未验证】多本书同时命中时的插入顺序、token 预算、是否去重、是否按书顺序拼接。客户端没有暴露这些规则。

---

### 3.4 用户身份卡（Role Cards）：账号级、角色级还是会话级？

#### 结论

**定义是账号级；绑定是角色级；会话里还有一份副本。** 一个会话同时只有一个生效身份；3/10/20/无限是**拥有的身份卡数量**，不是同时启用数。中途可以换卡，但 UI 明确警告会影响故事连贯性；移除当前身份卡会“更新聊天历史里的个人信息”，说明历史不是按每条消息保存 persona 快照，而是会被追溯改写/更新【推断】（至少显示层；是否改写送给模型的历史文本未验证）。

#### 3.4.1 账号级定义

【已证实】（客户端）Role Card = `profile_card`：

```js
POST /user/profile_card/set
POST /user/profile_card/list
POST /user/profile_card/get
POST /user/profile_card/delete
POST /user/profile_card/set_default
POST /user/profile_card/check_image
```

字段（来自身份卡编辑器）【已证实】（客户端）：

| 字段 | 上限/说明 |
|---|---|
| nickname | 50 字符 |
| gender | male / female / non-binary |
| age | 18–127，整数 |
| user_like | 100 字符 |
| user_dislike | 100 字符 |
| appearance | 500 字符 |
| describe | 客户端只显示计数，未设 maxLength；服务端上限未知 |
| label | 50 字符（如 Lover / Enemy / Guardian） |
| role_pic | 头像 key/url |
| dialog_style | 角色卡也可带对话示例 |
| make_default | 设为新会话默认 |

【已证实】（客户端）数量守卫：

```js
// 伪代码，保留原代码的判断顺序；原代码用 plan_id 枚举
if (plan === Free) return count >= 3;
if (plan === GetATaste) return count >= 10;
if (plan === Standard) return count >= 20;
if (plan === Premium) return count >= 100;   // 注意：不是无限
// Deluxe 未设上限
```

公开套餐页写 Premium "Unlimited Role Cards"【官方】[套餐页](https://tipsy.chat/billing/plans)；客户端守卫仍把 Premium 卡在 100 张，Deluxe 才无上限【已证实】（客户端）。这可能是“名义无限 + 保护性上限”，也可能是未上线的 Deluxe 分层；实际线上权益未登录无法验证。

#### 3.4.2 角色级绑定：`character_memory` 里的用户档案副本

【已证实】（客户端）每个角色有一份“该角色记住的你”：

```js
POST /character_memory/get_user_profile         { character_id }
POST /character_memory/add_user_profile         { character_id, ...roleCard }
POST /character_memory/edit_user_profile        { character_id, ...roleCard, update_profile_card }
POST /character_memory/remove_user_profile      { character_id }
POST /character_memory/choose_user_profile      { character_id, profile_card_id }
POST /character_memory/update_latest_profile    { ... }
```

`get_user_profile` 返回的不只是角色卡 id，还包括 `nickname / gender / age / user_like / user_dislike / describe / role_pic` 等字段，以及 `profile_card_id`、`need_update`。客户端会把它和中心 Role Card 逐字段比较：

```js
d.nickname === u.nickname &&
d.gender === u.gender &&
d.age === u.age &&
d.user_like === u.user_like &&
d.user_dislike === u.user_dislike &&
d.describe === u.describe &&
d.role_pic === u.role_pic
```

这说明：**角色记忆里存的是身份卡的副本/绑定，而不是每次实时读中心卡**。中心卡改了，角色这边会出现 `need_update` / 同步提示。

#### 3.4.3 会话级副本：`conversation_id`

【已证实】（客户端）身份卡编辑器在会话内保存时：

```js
if (conversationId) {
  await add_user_profile({ ...roleCard, character_id, conversation_id })
} else {
  await edit_user_profile({ ...roleCard, character_id })
}
```

界面文案：

> "There are some differences between the current role card copy and the original one in the role cards center. Would you like to synchronize the modifications to the center before changing it?"
>
> "Are you sure you would like to remove the role card from this conversation? It will cause personal information in the chat history to be updated."
>
> "Are you sure you would like to delete this role card? Deleting it will not affect existing conversations."

【推断】（强）会话持有的是**当前角色卡副本**；删除中心卡不影响已有会话；会话副本可以反向同步到中心。一个会话同时只有一个当前副本。

#### 3.4.4 中途换卡与历史归属

【已证实】（客户端）：

> "Changing the role card mid-chat may affect story coherence. To avoid this, consider resetting the chat before switching cards."

> "Are you sure you would like to remove the role card from this conversation? It will cause personal information in the chat history to be updated."

【推断】Tipsy 不保留“每条消息当时的 persona 快照”；换卡/移除卡会**追溯更新历史里的个人信息**（至少是显示层，可能也包括送给模型的历史文本）。具体是全部消息重写，还是只改显示名/头像，无法从公开资源确认【未验证】。

#### 3.4.5 是槽位还是同时启用数？

- 3/10/20/无限是**账号下拥有的 Role Card 数量**；代码在创建时按 count 判断是否超限【已证实】（客户端）。
- 一个会话只有一个当前身份；`choose_user_profile` 是“选择当前使用哪张”【已证实】（客户端）。
- “Set as the default for new chats”只影响新会话默认值，不是同时启用多张【已证实】（客户端）。

---

### 3.5 会话（Chat / Session / Time Corridor）

#### 结论

**一个角色可以开多条会话。** `/conversation/list` 返回 `active_conversation` + `saved_conversations`；`/conversation/switch` 按 `conversation_id` 切换；还可以重命名、删除。Time Corridor 是**按时间排列的最近聊天列表**（List/Card 两种视图），不是单条会话内部的时间线。角色可以有“多条平行存档”，但不是完全独立：Pinned Memory 按角色共享，关系等级在新会话会重置，日记按角色+日期共享。

#### 3.5.1 多会话的接口证据

【已证实】（客户端）：

```js
POST /conversation/list   { character_id }
-> { active_conversation, saved_conversations[] }

POST /conversation/switch { conversation_id }
POST /conversation/rename { conversation_id, conversation_name }
POST /conversation/delete { conversation_id }
```

界面文案：

> "Start a new chat from here? Your current chat will be saved."
>
> "Save and Start New Chat"
>
> "Choose a message to start a new chat. Your current chat will be saved."
>
> "Save & New Chat"
>
> "Save & Switch to New Chat"
>
> "Create New Chat"
>
> "Save & Start a New Chat, View Saved Chats, and Reset OC have been moved to Chat Archives."

【推断】（强）同一角色下可以有多个会话；同一时间只有一条 active；旧会话进入 saved/archives，可切回。

#### 3.5.2 Time Corridor 是什么

【官方】[创作者指南 PDF](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) 第 9 页原文：

> "This page shows your recent chats and interactions, organized by time."
>
> "You can quickly find characters you chatted with today or earlier and tap any card to jump straight back into the conversation."
>
> "Switch between List View and Card View using the two buttons at the top right."

【推断】（强）Time Corridor 是**全局最近聊天列表**，按时间排序；不是“某一条会话内的时间线”。它的列表项带 `conversation_id`（最近聊天 item 的 test id 里可见），所以一条角色/会话可以是一个列表项；具体是“每个角色一条”还是“每条会话一条”，公开 PDF 没有说死，但接口支持后者。

#### 3.5.3 分支、回溯、分享、Reels

| 能力 | 证据 | 结论 |
|---|---|---|
| 从某条消息开新会话（分支） | "Choose a message to start a new chat. Your current chat will be saved." | 【已证实】存在“从消息起新 chat”的分支式操作；旧 chat 保存 |
| 回溯 | PDF："After backtracking, the chat will return to that moment, and all messages sent after that message, including the AI's memory, will be removed." | 【已证实】回溯是**破坏性**的：删消息 + 删 AI memory |
| What-If | `/chat/what_if/template/list`、`/chat/what_if/task/create`、`/chat/what_if/archive/list`；默认 600 gems；"Add your look to enter {{name}}'s What IF world." | 【已证实】独立的平行场景生成，不是主会话分支 |
| 分享/下载 | `/chat/share` `{ item_id, item_type, shared_msg_sequences, channel }`；PDF 第 31 页 | 【已证实】可选择消息分享/下载 |
| Reels | PDF 第 27/33 页：Live Studio → Create a Reel → My Moments → Publish；发布无需审核 | 【已证实】聊天高光可转 Reels |
| 对话树 UI | 没有看到树状分支/合并/命名分支的界面 | 【未验证】只有“从消息起新 chat”和回溯，没有完整树 |

#### 3.5.4 一个角色是“一条连续关系”还是“多条平行时间线”？

**都不是纯粹的。** 更准确的说法是：

- **存储上**：多条会话可以并存（active + saved），每条有自己的消息历史。
- **角色级锚点**：Pinned Memory 按角色共享；角色日记按角色+日期共享；角色卡是角色级；世界书是账号级、按角色引用并锁版本。
- **会话级状态**：当前上下文、消息历史、PersonaCopy 按会话。
- **关系等级**：UI 明确说“in this chat”，新 chat 会重置；所以关系进度更像**会话级**，不是跨会话连续。
- **旧会话**：保存后可切回，但切回时关系等级是否恢复、Pinned Memory 是否仍共享，公开资源只能支持“Pinned 共享”的强推断，关系恢复未验证。

【推断】Tipsy 的产品语义是“同一个角色，可以开多条平行故事线；每条线有自己的聊天记录和关系进度，但角色记得你手写钉住的东西”。这既不是“一条连续关系”，也不是“完全独立的时间线”。

---

### 3.6 长期记忆的归属：角色、用户-角色对，还是单条会话？

#### 结论

**没有单一归属，必须拆层看：**

| 记忆层 | 归属 | 证据强度 | 说明 |
|---|---|---|---|
| 聊天上下文 / 短期记忆 | **会话** | 强 | `/chat/history` 按当前 active conversation；回溯删 memory；新 chat 保存旧 chat |
| Max Memory Limit（token 上限） | **角色**（可全局默认） | 强 | `/chat_setting/get {character_id}`；"Apply to all characters" |
| Pinned Memory | **角色**（用户-角色对） | 强 | 接口只传 `character_id`；单段文本；跨会话共享【推断】 |
| 角色日记 / 每日总结 | **角色 + 日期** | 强 | `/user/character/chat_diary/get` + `diary_date`；无 conversation_id |
| 关系等级 | **会话**（UI） | 中 | UI 明说 in this chat / 新 chat 重置；接口只传 character_id |
| Role Card 用户档案副本 | **角色**（+ 会话当前副本） | 强 | `get_user_profile` 只传 `character_id`；`add_user_profile` 可带 `conversation_id` |
| 角色卡静态设定 | **角色** | 强 | description/background/scenario 等 |

#### 3.6.1 换一条 chat 后，角色还记得之前的对话吗？

**分层回答：**

- **Pinned Memory：记得。** 因为它是按 `character_id` 存的一段文本，没有会话维度；新 chat 仍会读同一段。客户端在新 chat 流程里还提示 "You can delete Pinned Memories manually if needed."，暗示它会延续，需要用户手动清理【推断】（强）。
- **原始聊天历史：不记得。** 新 chat 是新的 conversation；旧会话被保存，不会自动并入新会话的上下文【推断】（强）。回溯会删掉消息后的 AI memory，这一点是官方 PDF 明说的【已证实】（官方 PDF）。
- **角色日记/每日总结：可能记得。** 日记按角色+日期生成，跨会话存在；但它是否被重新注入提示词，公开资源没有证据【未验证】。
- **关系等级：不记得。** 新 chat 会重置【已证实】（客户端）。

#### 3.6.2 Pinned Memory 是跨 chat 共享，还是每个 chat 独立？

【已证实】（客户端）接口只有：

```js
{ character_id, pin_memory_content }
```

没有 `conversation_id`，也没有多条目 id。

【推断】（强）它是**同一角色的所有会话共享**的一段文本。若服务端按 active conversation 隐式存储，接口仍可能只传 character_id；但 `get_pin_memory` / `update_pin_memory` 都没有会话参数，且新 chat 提示“可手动删除 Pinned Memories”，更像角色级共享。

#### 3.6.3 这是不是“结构化长期记忆”？

从公开客户端看，不像：

- 没有记忆条目列表、没有条目 CRUD、没有检索分数、没有 embedding/索引字段。
- 只有：token 计数 + 一段 pinned 文本 + 每日 summary/diary 接口。
- 计费文案把 messages / character background / pinned memories / bot replies 全部算进 token。

【推断】Tipsy 的“长期记忆”主要是 **更大的上下文窗口 + 用户手写 pinned 文本 + 每日摘要**，不是带检索的结构化记忆库。每日 summary 是否用于后续提示词，无法确认。

---

### 3.7 关系等级 / 角色日记 / 剧情节点：per character、per chat，还是 per user-character pair？

#### 3.7.1 关系等级

【已证实】（客户端）+【官方 PDF】：

- UI："Your relationship level shows how close you've become with a character."
- UI："Are you sure? The Relationship Level in this chat will be reset to the beginning."
- UI："Your Relationship Level will reset to the beginning in the new chat."
- UI："Choose a starting point. Relationship Level will reset."
- 接口：`/user/character/relationship/get {character_id}`、`/reset {character_id}`、`/switch/status|update {character_id, is_enabled}`。
- PDF："The more Gems you spend on each message, the faster your relationship level increases."
- UI："relationship growth is based on gem consumption. Gem consumption is based on token usage and the selected model."
- UI："Relationship levels do not alter the character's core content, background, or responses."

【推断】**UI 语义是 per-chat；接口只暴露 character_id，服务端大概率用“当前 active conversation”补全会话维度。** 不能仅凭接口断言它是 per-character；也不能断言它是独立 per-conversation 存储。

关系奖励（每 5 级）：Letters、Past Events、Inner Thoughts、Exclusive Memories、Privileges；可在角色 Profile 的 Mailbox/Past/Monologue 查看历史奖励【官方 PDF 第 20 页】。关系等级不影响角色内容/回复【官方 PDF】。奖励类型里还有 `pin_memory_`，文案 "Memory Pin Limit ↑"，暗示关系等级可提升 Pinned Memory 上限；具体规则未验证【已证实】（客户端）+【未验证】。

#### 3.7.2 角色日记

【已证实】（客户端）：

- `/user/character/chat_diary/get` / `save`，参数含 `character_id`、`diary_date`；没有 conversation_id。
- `/user/character/chat_summary/get` / `calendar` / `update`，同样按角色+日期。
- UI："My Diary Today" / "Their Diary Today"；"No diary for this day yet"；"Their diary is being generated"；"Their diary is queued to generate"。
- 用户日记："Write down today's moment and the words you want to keep. Up to 1000 words."
- 角色日记解锁："Your Relationship Level has reached {{level}}. The Character Diary feature is now unlocked."
- 日历：`current_streak_days`、`total_chat_days`、anniversary/chat day 状态。

**结论：日记是 per character + per date，不是 per chat。** 它跨会话共享；但是否被注入后续对话，未知。

#### 3.7.3 剧情节点：Tipsy 的 `plot` 不是“关系进度节点”

【已证实】（客户端）`plot` 的真实创建参数：

```js
POST /plot/create {
  character_id,
  title,
  messages,
  is_public: false,
  nsfw: false
}
```

还有 `/plot/update`、`/plot/delete`、`/plot/list/character`、`/plot/list/self`、`/plot/list/creator`、`/plot/get`。

界面文案：

> "Unlock this story card for {{gems}} Gems?"
>
> "More chapters"
>
> "Story Cards"（创作者数据里的购买次数）

【推断】（强）`plot` 是**用户从聊天消息创作的剧情卡/故事卡**，可公开、可付费解锁，挂在角色下；它不是“关系等级解锁的剧情节点”，也不是每条会话的进度树。App Store 文案里的“剧情节点”更可能指这些 story cards / 章节，而不是系统维护的叙事节点。

另外还有 `plot_file`（创建表单里的 `plot_file_key`、`plot_file_name`、`plot_file_prefix`）：这是上传的长篇剧情/小说脚本文件，用于角色/故事背景；它和 `plot` 卡片不是同一个东西【已证实】（客户端）+【推断】。

#### 3.7.4 换会话/换身份卡后是否保留？

| 状态 | 换新会话 | 换身份卡 | 证据 |
|---|---|---|---|
| Pinned Memory | 保留（角色级） | 不涉及 | 【推断】（强） |
| 关系等级 | **重置** | UI 警告可能影响连贯性 | 【已证实】（客户端） |
| 角色日记 | 保留（角色+日期） | 不涉及 | 【推断】（强） |
| 剧情卡 / Story Cards | 保留（角色级） | 不涉及 | 【推断】（强） |
| 角色卡副本 | 新会话用默认/当前卡 | 当前副本可换；历史个人信息会被更新 | 【已证实】（客户端）+【推断】 |

---

### 3.8 模型选择与记忆成本：暴露了什么实现？

#### 结论

Tipsy 把“记忆”做成了**可计算的 token 预算**：聊天页可选模型，每个模型标注预估宝石/条；每条消息按 token 用量 × 模型费率计费；`Current Memory Usage` 包含消息、角色背景、Pinned Memory、bot 回复；`Max Memory Limit` 只是上限，不直接决定费用。【推断】这暴露出底层是**扁平上下文窗口 + pinned 文本**，不是隐藏的检索式记忆。

#### 3.8.1 官方口径

【官方】[订阅 FAQ](https://tipsy.chat/subscription/faq)：

> "Free users can also use up to 1M tokens of memory with supported models. The Max Memory Limit controls the maximum of Your Current Memory Usage. The more memory actually used, the more gems each message costs (even before you reach the limit)... Pinned Memory is a subscription benefit."

> "In addition to the model itself, three factors affect the cost of each message: the longer you chat, the larger your memory limit, and the longer the reply, the more it costs."

【官方】[套餐页](https://tipsy.chat/billing/plans)：各档 "Up to 1M of memory"；Standard 2k / Premium 3k Pinned Memory。

#### 3.8.2 客户端口径

【已证实】（客户端）：

- "On Tipsy, Memory is measured in tokens. A token is a small unit of text... This includes your messages, character background, pinned memory and the bot's replies."
- "Your Current Memory Usage" / "Max Memory Limit" / "Estimated Next Message"
- "This does not decide gem cost. It only restricts how far memory can grow."
- "With an {{memory}} memory limit, each message uses about {{gems}} gems"
- "Model Rate: The Gem cost per 10,000 tokens used."
- "20 Gems per 10k tokens (approx. 7,500 words)"
- "Formula: 1000÷10000×20=2 Gems"

模型选择页还会显示每个模型的预估宝石/条和关系点增益【官方 PDF 第 21 页】。

#### 3.8.3 记忆上限的形态

【已证实】（客户端）滑块范围是 `4K` 到 `1M`（代码里还有 `2M` 字符串），分段为 4/8/16/32/64/200/1000K；`Current Memory Usage` 取：

```js
Math.ceil(Math.min(usedTokens, model.max_position_embeddings, 1024 * memoryLimitK) / 1024) + "K"
```

这说明：

- 用户选的是 **K token 上限**；
- 实际用量受模型上下文窗口限制；
- 上限本身不决定费用，实际用量才决定；
- 角色背景、Pinned Memory、bot 回复都算在同一个预算里。

#### 3.8.4 这暴露了哪些实现？

【推断】：

1. **没有独立的“人格层预算”**：角色背景和聊天历史、Pinned Memory 共享同一个 token 预算。
2. **没有可见的检索/索引**：客户端只暴露 token 计数和一段 pinned 文本；没有 memory list、retrieval score、embedding 字段。
3. **“长期记忆”更像上下文管理**：更大的 Max Memory Limit + 用户手动 pin + 每日 summary/diary；不是结构化事实库。
4. **关系进度与付费耦合**：关系增长按宝石消耗计算，而宝石消耗按 token × 模型费率；选更贵的模型/更大的记忆会更快升级。这是产品设计，不是记忆实现。

【未验证】各模型的具体费率、上下文窗口、是否有服务端摘要/检索；公开客户端只给了公式和示例，没有完整价目表。

---

## 4. 与 blur 原型对照

> **2026-11-29 更新**：原型 v2 已按本文建议改为「世界书默认 pinned 引用 + fork 显式复制」「角色级 PinnedMemory + DiaryEntry」「账号定义 + 角色绑定 + 会话副本」。下表对照的是研究时的 v1 草案，保留它作为决策依据；v2 的当前形状以 `prototype/character-model` 分支上的原型为准。
>
> blur 研究时草案（`prototype/character-model` 分支上的 `prototypes/character-model/index.html`）：**CharacterCard 版本化模板 → CharacterProfile 不可变快照 → Session 绑定 profile + personaSnapshot + lorebookBindings；长期记忆默认 session-scoped；内嵌世界书在 profile 创建时复制。**

| # | blur 草案 | Tipsy 的证据 | 判断 | 对 schema 的具体建议 |
|---|---|---|---|---|
| 1 | CharacterCard 是可版本化模板，编辑后递增 `version`，档案不自动跟随 | Tipsy 没有角色版本字段/版本提示；角色编辑是原地更新 + 审核；只有 World Book 有 `published_version` / `pinned_version` | **不支持**（不是反对，是 Tipsy 没做） | 保留 CharacterCard.version（这是 blur 的差异点），但增加 `contentHash` 用于导入去重；不要在聊天 UI 强推版本概念，避免迁移用户不理解 |
| 2 | CharacterProfile 是创建时快照、运行期不可变、没有 updatedAt | Tipsy 没有 CharacterProfile 实体；人格就是角色卡字段，随角色记录更新 | **无法判断/不支持** | 保留 Profile 快照，但补 `sourceCardVersion` + `sourceContentHash`；明确“Profile 是 blur 的原生层，不是 Tipsy 对齐项” |
| 3 | Session 绑定 `profileId` + `profileVersion` + `personaSnapshot` + `personaHistory` | Tipsy 会话确实持有“当前 role card 副本”，且可同步/移除；但移除会更新历史个人信息，不是按消息保存 persona 快照 | **部分支持，部分反对** | 保留 `personaSnapshot`；把 `personaHistory` 从“每条消息”改为“turn range + 当时副本”；增加 `personaSyncState: clean / dirty / detached` 和 `sourcePersonaVersion`；明确“换卡是否追溯改写历史”的策略开关 |
| 4 | 长期记忆默认 `memory.scope = "session"`，档案只存人格锚点 | Tipsy 的 Pinned Memory 是**角色级**、跨会话共享；上下文才是会话级；日记是角色+日期 | **反对“只有 session”** | 增加 `PinnedMemory` 实体，owner = `(userId, characterId)`；`Session.memory` 只放上下文；`memory.scope` 改为 `context` / `pinned` / `diary` 三种，或把 owner 显式化 |
| 5 | 内嵌世界书在 Profile 创建时复制成 `profile-copy` | Tipsy 的世界书是账号级独立实体，角色按 `pinned_version` 引用；更新书不会自动影响角色，需显式 Update | **反对“默认复制”** | `lorebookBindings` 增加 `mode: "pinned" / "live" / "fork"` 和 `version`；默认 `pinned`（引用+锁版本），`fork` 才是复制；保留 `profile-copy` 作为显式“冻结/分支” |
| 6 | Lorebook 是独立实体，三种来源 card/profile-copy/global | Tipsy 世界书是账号级、可公开/保护/私有、可被多角色引用、可收藏、可搜索 | **支持“独立实体”，反对“角色内嵌为主”** | 把 `origin` 从 `card / profile-copy / global` 改为 `account / fork / import`；增加 `visibility`、`publishedVersion`、`linkedCharacterIds`、`sourceFileKey` |
| 7 | UserPersona 是账号级，Session 保存 snapshot | Tipsy 的 Role Card 是账号级定义，但每个角色在 `character_memory` 里有一份用户档案副本；会话里还有当前副本 | **支持账号级 + 快照，但缺角色级绑定** | 增加 `PersonaBinding { userId, characterId, profileCardId, snapshot, syncState }`；Session 的 `personaSnapshot` 指向该 binding 的副本；增加 `applyToAllConversations` 的同步语义 |
| 8 | 没有 World/Story 实体；只有 CharacterCard | Tipsy 的“World”是多角色故事，底层 `character_type=2` + `role_character_ids`（≤20）+ `user_role_name`/`user_role_profile` + 自己的世界书/plot/默认模型/最小记忆 | **支持“World 是角色的一种类型”，不支持独立 World 表** | 给 CharacterCard 加 `kind: "single" / "multi"`、`memberCharacterIds?: string[]`、`storyPersona?: { name, profile }`；不要新建独立 World 聚合根，除非 blur 需要跨角色共享资产 |
| 9 | 没有关系/日记模型 | Tipsy 关系按会话（新 chat 重置），增长按宝石消耗；日记按角色+日期；剧情卡按角色 | **提供了可借鉴的分层** | 如要做，显式定义 `RelationshipState.scope: "session" / "character"`、`resetOnNewSession`；`DiaryEntry` 用 `(userId, characterId, date)` 作为键；不要把关系等级写进 CharacterProfile |
| 10 | 隐形管线：不暴露模型/成本 | Tipsy 反向：模型选择器 + 每条估价 + token 计数 + Gem History | **反对暴露，但可借鉴其数据** | 保持隐形管线；内部仍需要 `contextBudget` / `tokenUsage` / `modelRate` 做成本控制，但不要把这些暴露给用户 |
| 11 | 角色卡字段以 V2 为主，`description` 原文保留 | Tipsy 有 `background`（1M）与 `description`（100k）分离、`scenario`、`conversation_style`、`dialog_style`、`reply_requirement`、`output_format_config`、`show_background` | **支持“description 不自动拆”，但提示需要更多一等字段** | 在 CharacterCard 增加 `definition.background`、`definition.scenario`、`definition.replyRequirement`、`definition.dialogueExamples`、`definition.outputFormat`、`definition.backgroundVisibility`；V2 导入时映射到 `extensions.blur` |
| 12 | 角色卡导入以 SillyTavern V2 PNG/JSON 为主 | Tipsy 的导入围绕 CAI Tools：JSON/PNG 角色卡 + HTML/JSONL 聊天；没有 ST 字段解析证据 | **不反对，但提示市场入口不同** | 保持 ST V2 导入；另加 `ImportSource = "sillytavern" / "cai" / "tipsy"`，支持 CAI JSONL/HTML 聊天与 PNG/JSON 卡；导入时保留 `first_mes`/`mes_example` 若存在 |
| 13 | 没有 HTML 表现层 | Tipsy 把 `greeting_rich_text` / `tagline` / `output_format_config` 作为独立字段，聊天 `render_html: true` | **支持增加表现层** | 在 CharacterCard 增加 `presentation: { richDescription?, richOpening?, htmlBox?, outputFormat? }`；明确它只影响渲染，不替代 `definition.description`/`opening` 的提示词文本 |
| 14 | 没有 Pinned Memory 实体 | Tipsy 的 Pinned Memory 是角色级单段文本、按字符计上限、进 token 预算 | **支持增加角色级记忆** | 增加 `PinnedMemory { userId, characterId, content, charLimit, updatedAt }`；不要把它塞进 Session；在 UI 上明确“会占用上下文/成本” |

### 4.1 建议的 schema 补丁（示意，不是 Tipsy 的实际 schema）

```ts
type CharacterKind = "single" | "multi";

interface CharacterCard {
  kind: CharacterKind;
  memberCharacterIds?: string[];        // multi ≤ 20
  storyPersona?: { name: string; profile: string };
  presentation?: {
    richDescription?: string;
    richOpening?: string;
    htmlBox?: boolean;
    outputFormat?: unknown;
  };
  definition: {
    description: string;
    background?: string;
    scenario?: string;
    replyRequirement?: string;
    dialogueExamples?: { role: "assistant" | "user" | "all"; message: string }[];
    backgroundVisibility?: "public" | "private";
  };
}

interface LorebookBinding {
  lorebookId: string;
  mode: "pinned" | "live" | "fork";
  version?: number;                     // pinned 时必填
}

interface PinnedMemory {
  userId: string;
  characterId: string;
  content: string;
  charLimit: number;                    // 2k/3k，按字符
  updatedAt: string;
}

interface PersonaBinding {
  userId: string;
  characterId: string;
  profileCardId: string;
  snapshot: UserPersona;
  syncState: "clean" | "dirty" | "detached";
}

interface Session {
  personaCopy: {
    sourcePersonaId: string;
    sourceVersion: number;
    snapshot: UserPersona;
    syncState: "clean" | "dirty" | "detached";
  };
  personaHistory: { fromTurn: number; toTurn?: number; personaId: string }[];
  relationship?: {
    scope: "session" | "character";
    level: number;
    exp: number;
    resetOnNewSession: boolean;
  };
}

interface DiaryEntry {
  userId: string;
  characterId: string;
  date: string;                         // YYYY-MM-DD
  author: "user" | "character";
  content: string;
  sourceSummaryId?: string;
}
```

### 4.2 三条最重要的 schema 结论

1. **World Book 应该默认“引用 + 版本 pin”，而不是复制。** Tipsy 的证据很硬：账号级书、角色级 `pinned_version`、显式 Update。blur 现在的 `profile-copy` 默认会把“改书”变成“改档案”，与长线关系的预期不符。
2. **长期记忆至少要有“角色级 pinned”与“会话级上下文”两个 owner。** Tipsy 的 Pinned Memory 不是 session-scoped；如果 blur 只做 session-scoped，就会丢掉“同一个角色跨会话记得我手写设定”的能力。
3. **Persona 需要“账号定义 + 角色绑定 + 会话副本”三层，而不是只有账号级 + 会话快照。** Tipsy 的 `character_memory/user_profile` 正好补上中间那层；blur 现在缺 `PersonaBinding`，会导致“同一个身份卡在不同角色下的副本/同步状态”无处安放。

---

## 5. 证据强度与未解问题

### 5.1 证据强度自评

| 结论 | 强度 | 依据 |
|---|---|---|
| 角色字段与上限（50/100k/20k/1M/10 本等） | **强** | 官方创建页 + 客户端表单校验 |
| 多角色故事 = `character_type=2` + `role_character_ids` ≤20 | **强（推断）** | 提交 payload、成员上限、路由、story 文案 |
| World Book 是账号级独立实体 | **强** | `/world_book/*`、`list/mine`、`link/unlink`、`linked_characters` |
| World Book 按角色 `pinned_version` 锁版本 | **强** | `pinned_version`、`reference/upgrade`、版本提示原文 |
| World Book 条目是扁平自定义结构，不是 ST | **强（归一化形态）** | 编辑器字段、校验逻辑、无 ST 字段 |
| World Book 上传 JSON 顶层 schema / ST 兼容 | **未验证** | 服务端解析，客户端不可见 |
| Pinned Memory 是角色级单段文本、按字符计 | **强** | 接口 `{character_id, pin_memory_content}`、`m.length`、UI "characters" |
| Pinned Memory 跨会话共享 | **推断（强）** | 接口无 conversation_id；新 chat 提示可手动删除 |
| Role Card 是账号级定义 + 角色级副本 + 会话级副本 | **强** | `profile_card/*`、`character_memory/*_user_profile`、`conversation_id` |
| Role Card 3/10/20/无限是拥有数量 | **强** | 代码 count 守卫；一个会话一个当前身份 |
| Role Card 切换会更新历史个人信息 | **中（推断）** | UI 原文；具体改写范围未验证 |
| 一个角色多会话，active + saved | **强** | `/conversation/list`、`switch/rename/delete` |
| Time Corridor = 按时间排列的最近聊天列表 | **强** | 官方 PDF 第 9 页 |
| 关系等级按会话、新 chat 重置 | **中（UI 强，存储推断）** | UI 原文 + reset 接口只传 character_id |
| 角色日记按角色+日期 | **强** | API + `diary_date`；无 conversation_id |
| `plot` 是用户创作的剧情卡，不是进度节点 | **强（推断）** | `/plot/create` 参数、付费解锁文案 |
| 模型按 token × 费率计费 | **强** | FAQ + 客户端公式/示例 |
| 记忆是扁平上下文 + pinned + summary，无向量检索 | **推断** | 客户端无检索/索引字段；只有 token 计数和单段 pin |
| 角色卡版本化 | **未验证**（无证据） | 客户端无角色版本字段/提示 |

### 5.2 未解问题

| 问题 | 为什么重要 | 现有证据 | 状态 |
|---|---|---|---|
| 世界书上传 JSON 的顶层 schema 是什么？是否接受 ST V2？ | 决定 blur 能否直接导入 Tipsy 世界书 | 客户端只看到归一化后的 `{title, keys, content, enabled, metadata.constant}`；上传由服务端解析 | **未验证** |
| 世界书关键词如何匹配？扫描最近多少条？大小写/分词？ | 决定触发准确性与调试体验 | 只有 "when Key triggers"、逗号分隔 keys、`constant` 常驻；无 scan depth/position/priority UI | **未验证** |
| 10 本世界书如何叠加/冲突？ | 决定多书角色的可控性 | `world_book_keys` 数组；无冲突/优先级 UI | **未验证** |
| 角色编辑是否影响已有会话？是否有隐藏版本锁？ | 决定“角色卡版本化”是否必要 | 客户端无角色版本字段；创作者指南只说不允许大幅改动热门角色 | **未验证** |
| 关系等级存在会话还是角色上？切回旧会话会恢复吗？ | 决定“平行时间线”是否真的独立 | UI 说 in this chat / 新 chat 重置；接口只传 character_id | **未验证（存储层）** |
| 角色日记/每日 summary 是否重新注入提示词？ | 决定它是不是“长期记忆” | 有 `chat_summary` / `chat_diary` 接口；无注入证据 | **未验证** |
| Pinned Memory 是每轮必注入，还是按相关性检索？ | 决定它是否稳定占预算 | 计费文案说它算进 token；无检索证据 | **未验证** |
| Role Card 切换对历史消息是“改写文本”还是“只改显示”？ | 决定 blur 是否要保留 per-message persona snapshot | UI 说“personal information in the chat history to be updated”；范围不明 | **未验证** |
| 各模型的具体费率、上下文窗口 | 决定成本模型与“记忆上限”实际可用值 | 只有示例 20 gems/10k、公式、4K–1M 滑块 | **未验证** |
| 客户端里的 2M memory / 4k Pinned Memory / Deluxe 是否已上线？ | 决定当前真实权益 | 公开套餐页写 1M / 2k / 3k；客户端代码有多套文案 | **未验证**（可能 A/B） |
| “World” 是否有独立服务端表？ | 决定 blur 是否要建独立 World 聚合根 | 客户端所有证据指向 `character_type=2`；无 `world_id` 字段 | **推断**（强，未直接验证） |

### 5.3 这次没有做的事

- 没有注册/登录 Tipsy，因此没有实测“换 chat 后角色是否真的记得”“Role Card 换卡后历史如何显示”“世界书命中是否准确”。
- 没有调用任何私有接口；所有接口路径来自公开 JS bundle 的字符串，不是实际请求。
- 没有拿到世界书上传 JSON 的样例文件；`world_book/upload` 的服务端解析逻辑不可见。
- 没有验证 App/Android 与 Web 的差异；本文以 Web 客户端和官方页面为准。
- 客户端 bundle 是带 hash 的构建产物，URL 可能随发版变化；本文记录的是 2026-11-29 可访问的版本。

---

## 6. 来源清单

> 所有来源访问日期均为 **2026-11-29**。类型：【官方页面】【官方 PDF】【公开角色页】【公开静态资源】。

| # | 来源 | 类型 | 支持内容 |
|---|---|---|---|
| S1 | [tipsy.chat/create](https://tipsy.chat/create) | 【官方页面】 | 角色字段与上限：50 / 1M / 10 本世界书 / 100k / 20k / 110 / 2k / 10 标签 / 1 参考图 / 100MB 视频 |
| S2 | [tipsy.chat/zh-tw/create](https://tipsy.chat/zh-tw/create) | 【官方页面】 | 繁中本地化；世界書 0/10、HTML 樣式、參考圖等同上 |
| S3 | [tipsy.chat/billing/plans](https://tipsy.chat/billing/plans) | 【官方页面】 | Free/Get a Taste/Standard/Premium 权益；3/10/20/无限 Role Cards；2k/3k Pinned Memory；Up to 1M memory |
| S4 | [tipsy.chat/subscription/faq](https://tipsy.chat/subscription/faq) | 【官方页面】 | 记忆按 token；Pinned Memory 是订阅权益；模型/记忆/回复长度影响每条宝石成本；免费用户可用 1M token |
| S5 | [tipsy.chat/subscription/terms](https://tipsy.chat/subscription/terms) | 【官方页面】 | 订阅条款；未出现 memory/role card 细节 |
| S6 | [tipsy.chat/about-us](https://tipsy.chat/about-us) | 【官方页面】 | 产品定位；未出现 schema 细节 |
| S7 | [tipsy.chat/privacy-policy](https://tipsy.chat/privacy-policy) | 【官方页面】 | 聊天加密/处理方；未出现 memory schema |
| S8 | [tipsy.chat/community-guidelines](https://tipsy.chat/community-guidelines) | 【官方页面】 | 18+ / 内容规则；未出现 memory schema |
| S9 | [tipsy.chat/creators-guide](https://tipsy.chat/creators-guide) | 【官方页面】 | 角色基础字段、Example Dialogue、Voice、公开角色稳定性政策；未提世界书 |
| S10 | [cdn.tipsy.chat/docs/creators-guide-en.pdf](https://cdn.tipsy.chat/docs/creators-guide-en.pdf) | 【官方 PDF】 | Time Corridor、Memory、Relationship、Role Cards、Backtrack、Share、Reels 的官方说明 |
| S11 | [tipsy.chat/chat/1790869297082511982](https://tipsy.chat/chat/1790869297082511982) | 【公开角色页】 | HTML 样式在公开角色页的渲染效果；角色卡公开内容示例 |
| S12 | `https://tipsy.chat/_spa/chunks/74539.e67082434735.js` | 【公开静态资源】 | zh-TW 文案：Pinned Memory、Role Card、Memory/Model、Relationship、Diary、HTML Styling、导入格式等英文 key |
| S13 | `https://tipsy.chat/_spa/chunks/84906.8f528d5720f3.js` | 【公开静态资源】 | `character_memory/pin_memory/{limit,get,update}`；Pinned Memory 弹窗；`pin_memory_content` 字符串；字符计数 |
| S14 | `https://tipsy.chat/_spa/chunks/30340.08ba3d1e3693.js` | 【公开静态资源】 | Role Card 编辑器字段/上限；`add_user_profile` 带 `conversation_id`；换卡/同步文案 |
| S15 | `https://tipsy.chat/_spa/chunks/28370.1c96acbe28d0.js` | 【公开静态资源】 | `user/profile_card/*`；`character_memory/*_user_profile`；Role Card 列表/默认/删除 |
| S16 | `https://tipsy.chat/_spa/chunks/87982.af41866c453a.js` | 【公开静态资源】 | `world_book/*` API；世界书字段、条目、版本、link/unlink、favorite |
| S17 | `https://tipsy.chat/_spa/chunks/39599.d672970afaa8.js` | 【公开静态资源】 | 世界书详情/版本提示 "Character uses v{{pinned}}"；条目编辑；关联角色 |
| S18 | `https://tipsy.chat/_spa/chunks/29467.a302bd6a1bdb.js` | 【公开静态资源】 | `/conversation/{list,switch,rename,delete}`；active + saved conversations |
| S19 | `https://tipsy.chat/_spa/chunks/32513.7c45b21cd709.js` | 【公开静态资源】 | `chat_diary/get|save`、`chat_summary/get|calendar|update`、`relationship/get|reset|switch` |
| S20 | `https://tipsy.chat/_spa/chunks/83768.4314d86e1781.js` | 【公开静态资源】 | 日记 UI：My/Their Diary、1000 words、生成状态、streak/calendar |
| S21 | `https://tipsy.chat/_spa/chunks/58050.a27df5c70c0a.js` | 【公开静态资源】 | 测试聊天 snapshot 字段；`character_type=2` / `multi_character`；路由表；世界书 keys |
| S22 | `https://tipsy.chat/_spa/chunks/36366.762eb837c7ca.js` | 【公开静态资源】 | 创建表单上限：Scenario 3k、Example Dialogues 20k、Reply Setting 2k；多角色 ≤20 |
| S23 | `https://tipsy.chat/_spa/chunks/18849.c83c7c96c321.js` | 【公开静态资源】 | Memory UI：Current Usage / Max Limit / Apply to all characters / 计费解释 |
| S24 | `https://tipsy.chat/_spa/chunks/92961.db7ff6258aee.js` | 【公开静态资源】 | 4K–1M 滑块；模型选择；Current Memory Usage 计算；记忆与模型设置 |
| S25 | `https://tipsy.chat/_spa/chunks/97791.eccd2a83f1f8.js` | 【公开静态资源】 | `plot/{create,update,delete,list/character,list/self,list/creator,get}`；剧情卡参数 |
| S26 | `https://tipsy.chat/_spa/chunks/81831.b7252e5556a0.js` | 【公开静态资源】 | What-If 模板/任务/归档；Role Card 在聊天中的 host；`get_user_profile` |
| S27 | `https://tipsy.chat/_spa/chunks/44308.7b133e9347fd.js` | 【公开静态资源】 | 套餐卡文案：2k/3k/4k Pinned Memory、1M/2M memory、Deluxe 档、Role Card 上限 |
| S28 | `https://tipsy.chat/_spa/main.7342a61b2859.js` | 【公开静态资源】 | 角色/故事路由表；`/world/:game_id`、`/create/story`、`/chat/story`；全局 bundle |

---

## 附：一句话给 blur 的产品判断

Tipsy 把“记忆”做成了**可计价的上下文预算 + 一段用户手写的角色级 pin**；把“身份”做成了**账号级卡 + 角色级副本 + 会话级副本**；把“世界书”做成了**账号级、可复用、锁版本的引用**。这三件事都不需要复杂的记忆库，但都需要明确的 owner 和版本语义。

blur 如果要打“人设稳定 + 长线关系”，最值得抄的不是它的 token 滑块，而是它的**分层 owner**；最值得反着做的是它的**把人格锚点塞进同一个 token 预算**。把 CharacterProfile 做成独立、免费、不占聊天预算的层，仍然是 Tipsy 没有做的空白。
