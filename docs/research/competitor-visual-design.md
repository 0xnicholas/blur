# 研究：竞品视觉风格与设计系统参考

- 对应 issue：[#22 研究：竞品视觉风格与设计系统参考](https://github.com/0xnicholas/blur/issues/22)
- 父地图：[#19 App 界面设计与功能模块](https://github.com/0xnicholas/blur/issues/19)
- 研究日期：2026-12-06
- 分支：`research/competitor-visual-design`（不合并）
- 覆盖产品：国内——星野（MiniMax）、猫箱（字节跳动）、筑梦岛（阅文孵化，现独立运营）；海外——Character.AI、Talkie（MiniMax 海外版）
- 研究视角：只取视觉与设计系统；界面信息架构、屏幕流程、核心屏 UX 归 [#21](https://github.com/0xnicholas/blur/issues/21)，本文不重复。

**来源分级约定**：

- 【一手】官方 App Store 素材、官方网站、官方设计文档、官方图标；
- 【二手】第三方商店镜像、媒体报道、数据机构；
- 【实测】本文对官方图片的像素取色、对系统字体的 CoreText 验证；
- 【推断】作者基于证据的判断，不是事实。

**一句话结论**：这个品类的主流视觉是「深色舞台 + 全屏角色画 + 一个高饱和强调色」，五家里只有筑梦岛走「浅色纸页 + 文学衬线」；对「原创角色 RP / 长线共同叙事」来说，**纸页/墨**是最空、最省供给、最适合长文阅读的位置，但必须避开筑梦岛的紫、星野/Talkie 的黑金，并把「角色画」降级为可选的用户导入素材，而不是产品自建资产。

---

## 0. 证据边界与结论先行

### 0.1 我们看了什么

- 五个产品在中国/美国 App Store 的官方截图（截至 2026-12-06 的当前版本）【一手】：
  - 星野 2.65.000，2026-11-26 更新，7 张截图；
  - 猫箱 2.37.0，2026-12-01 更新，5 张截图；
  - 筑梦岛 1.7.0，2026-11-24 更新，6 张截图；
  - Character.AI 1.17.4，2026-10-02 更新，8 张截图；
  - Talkie：美国区 App Store 按名称检索无官方条目；官网 `talkie-ai.com` 本次检索不可达；视觉证据取自 Google Play 列表的第三方镜像（4 张截图）。
- 五个产品的 1024×1024 官方图标（用于精确取色）【一手】。
- 星野、猫箱、筑梦岛的官方网站与品牌素材；Character.AI 官网；Talkie 官网不可达【一手/二手】。
- Apple Human Interface Guidelines（Color / Dark Mode / Typography）、Carbon Design System 的 color tokens、DTCG design tokens 格式草案（用于「可借鉴结构」，不是竞品内部规范）【一手】。
- 本文没有拿到任何一家的内部设计系统、Figma 文件或 token 文档；五家也都没有公开发布设计系统。下文所有「竞品 token」都是从界面素材逆向归纳的**组件语法**，不是他们的官方 token 名【推断】。

### 0.2 三个结论

1. **品类默认是「舞台」，不是「页面」**：星野、猫箱、Character.AI、Talkie 都把角色立绘/场景画铺满屏幕，UI 以深色浮层压在上面；只有筑梦岛把浅色页面作为主画布。深色 + 全屏画 + 单一强调色，是这个品类最稳的视觉公式，也是最拥挤的位置。
2. **3D 不是品类默认，2D 立绘才是**：五家的当前官方素材里，角色形象以 2D 动漫/半写实插画为主，没有一家把 3D avatar 作为主视觉。对独立开发者来说，「必须做 3D 形象」是一个伪前提。
3. **中文产品不在聊天正文用衬线**：星野、猫箱、筑梦岛的聊天正文都是系统无衬线；筑梦岛的衬线只出现在品牌字/营销标题；Character.AI 的衬线斜体叙事是英文语境。把「英文衬线叙事」直接搬到中文，会碰到字体回退和可读性问题（见 4.5）。

### 0.3 不能从这份研究得出的结论

- 不能得出「某家没有浅色模式」的绝对结论：官方商店素材全部深色，只能说明**官方选择展示深色**，不能证明 App 内没有浅色主题【推断】。
- 不能得出「某家使用某某字体」的绝对结论：截图能看出字形特征，但没有公开品牌规范，无法确认字体文件与授权。
- 不能把营销图的颜色当成 App 内 UI 的精确色值：营销图常有压暗、渐变、蒙层；本文对 UI 色值标注「近似」，对图标色值标注「精确」。
- 不能从星级/评分反推视觉好坏：本文不把商店评分当视觉证据。

---

## 1. 五家视觉一览

| 产品 | 厂商/定位 | 图标品牌色（精确取色） | 主界面明暗 | 角色图像 | 品牌字气质 | 一句话视觉 |
|---|---|---|---|---|---|---|
| 星野 | MiniMax；国内综合型 AI 智能体社区 | 黑 `#000000` + 浅金 `#F1D482` | 深色为主 | 2D/2.5D 半写实立绘，金色粒子 | 高字重几何无衬线，金色发光 | 黑金舞台，角色卡漂浮，像一场夜间发布会 |
| 猫箱 | 字节跳动；AI 互动娱乐/剧情宇宙 | 柠檬黄 `#FFFF00` + 黑 + 白 | 应用内暗色浮层为主 | 2D 高细节动漫/半写实 | 超粗黑体，字面紧凑 | 荧光黄品牌 + 全屏剧情画，像漫画分镜 |
| 筑梦岛 | 阅文孵化；AI 虚拟人物沉浸互动 | 紫 `#4816B6`→`#6C38CA` + 白 `#D5BDF7` | 浅色为主 | 2D 精绘古风/都市 | 高对比宋体/衬线品牌字，正文无衬线 | 浅紫梦境，白卡 + 玻璃 HUD，像一本会动的言情小说 |
| Character.AI | Character Technologies；全球 UGC 角色聊天 | 黑 `#000000` + 白 `#FFFFFF` | 深色为主 | UGC 风格混杂，从动漫到拼贴 | 超大 lowercase grotesque + 衬线斜体叙事 | 酸性色块 + 黑底 + 像素棋盘，像互联网原生杂志 |
| Talkie | MiniMax 海外版（据媒体报道） | 黑 + 金（截图近似 `#ECD491`/`#D9BD79`） | 深色 | 2D 半写实立绘 | 金色无衬线标题 | 黑金卡牌墙，和星野同一套视觉语法 |

> 厂商关系：星野/猫箱/筑梦岛与 MiniMax、字节跳动、阅文的关系来自媒体报道；App Store 的 Seller 是法律主体（见附录 A）。视觉结论不依赖厂商归属。
>
> 取色说明：图标色值来自官方 1024×1024 图标的主色聚类，精确到 hex；UI 色值来自官方商店截图的区域取样，受营销叠层影响，只作方向参考。完整取色记录见附录 B。

---

## 2. 逐家拆解

### 2.1 星野：黑金舞台，最强的「夜间发布感」

**品牌与图标**【一手】

- 图标 92.1% 是纯黑，6.2% 是浅金 `#F1D482`；图形是四角星/火花，没有文字。黑金对比极强，60pt 下仍然可辨。
- 官网首屏是黑色舞台：金色同心弧线、竖向光线、黑色留白；品牌标语图「做你所想 遇你所愿」用金色。整个品牌没有第二种彩色。

**界面色彩（近似）**【一手/实测】

| 角色 | 近似色 | 观察 |
|---|---|---|
| 页面底 | `#050402` | 近黑，不是纯黑，带一点暖 |
| 面板/卡片 | `#1C1D21` | 深灰蓝，和黑底拉开一层 |
| 输入框 | `#1C1D21` | 和面板同层，用描边区分 |
| 角色气泡 | `#CE9377` | 暖棕/奶茶色，配深色文字 |
| 用户气泡 | `#3C414F` | 冷灰蓝，配白字 |
| 主按钮 | 暗金 `#A08E5E` 左右 | 营销图有压暗；图标金才是品牌金 |
| 强调 | `#F1D482` | 星星、标签、发光、图标 |

**字体**【推断】

- 营销标题是「高字重、略圆、字面紧凑」的几何无衬线，金色 + 外发光；正文是系统中文字体（PingFang SC 一类）。
- 没有公开品牌规范，无法确认具体字体；从字形看不是宋体，也不是衬线。

**图像与构图**【一手】

- 角色立绘是半写实 2D/2.5D，肤色暖、眼睛高光强、发丝细；背景常用金色粒子、城市夜景、舞台光。
- 聊天屏是「角色画在背后、气泡浮在前面」：角色半身像占据上半屏，气泡压在画上；输入框下方还有一条「换一换」候选回复条。
- 角色卡是竖版，金色细边、圆角 16–20，像收藏卡。

**形状与组件**【一手/推断】

- 气泡有一个非常标志性的「P 形尾」：圆形小耳朵 + 圆角矩形主体，角色和用户都有；这是星野最容易辨认的组件级签名。
- 主按钮是胶囊，描边按钮是金色 1px 细线；底部 tab 是五个图标，中间是金色圆形「+」。
- 圆角偏大：卡片 16–20，按钮 capsule，面板 20–24。

**可借**

- 单一强调色 + 中性深色底，品牌识别极强；对独立开发者来说，这是最便宜的「高级感」。
- 角色气泡暖、用户气泡冷的温度对比，比「两种品牌色」更自然，也更耐看。
- 气泡尾可以作为产品性格，但不需要做得像星野那么复杂。

**不可借**

- 全屏半写实立绘 + 金色粒子，是重资产；blur 的角色来自用户导入卡，不能要求每个角色都有场景画。
- 只展示深色：官方素材全是深色；若做成唯一外观，白天长文阅读会疲劳，HIG 也不建议 App 自建外观开关（见 4.4）。
- 金色同时承担品牌、选中态、货币/权益暗示，语义容易打架；blur 的蓝瓶/红瓶需要独立的语义色。
- 暗金小字在深色底上对比度不稳，营销图里也有压低对比的用法；正文不要学。

**来源**：星野 App Store 页 <https://apps.apple.com/cn/app/id6463076337>；官网 <https://www.xingyeai.com/>；图标取自 iTunes lookup。

---

### 2.2 猫箱：荧光黄品牌 + 全屏剧情画，最「漫画分镜」

**品牌与图标**【一手】

- 图标 54.3% 是纯柠檬黄 `#FFFF00`，28.2% 黑，15.3% 白；图形是黑猫头 + 白色对话气泡。它把「猫箱」两个字直接画成了猫在箱子里，识别成本极低。
- 商店截图整张是荧光黄底 + 黑色超粗标题；黄色主要出现在图标/商店/营销层，应用内是否用黄需实测。

**界面色彩（近似）**【一手/实测】

| 角色 | 近似色 | 观察 |
|---|---|---|
| 品牌底 | `#FCE300`–`#FFFF00` | 商店/营销层，高饱和柠檬黄 |
| 应用内浮层 | 黑/深灰半透明 | 压在剧情画上，保证文字可读 |
| 角色名标签 |  lavender/蓝/橙渐变胶囊 | 不同角色不同色，像漫画人物名条 |
| 角色气泡 | `#EDF1FB` 近白、带一点蓝紫 | 白底深字，气泡边缘很圆 |
| 用户气泡 | 纯黑胶囊、白字 | 强对比，像「弹幕/评论」 |
| 底部语音条 | 黑色全宽胶囊 | 「按住说话」+ 键盘/加号 |

**字体**【推断】

- 营销标题是「超粗黑体」，字面很紧，几乎占满行宽；应用内正文是系统无衬线。
- 标题的「重」是品牌性格的一部分：不是优雅，是冲击力。

**图像与构图**【一手】

- 角色是 2D 高细节动漫/半写实，脸小、眼睛大、发丝细，古风/都市/末世都有。
- 聊天屏不是「聊天列表」，而是「一张剧情画 + 气泡浮层」：画面占满，角色名标签和气泡贴边；底部是语音条，不像传统 IM。
- 商店截图把手机框斜放/叠放，像漫画分镜；这是营销构图，不是 App 内布局。

**形状与组件**【一手/推断】

- 气泡圆角 20–28，角色名标签是独立胶囊，底部语音条是全宽胶囊；整体比星野更「软、圆、贴边」。
- 互动图标（心、分享、评论、历史）排成一行，像内容社区；这说明猫箱的视觉心智更偏「内容消费」，不是「私密对话」。

**可借**

- 说话人彩色标签：多角色/群聊时，比在气泡里写名字更轻、更快识别。
- 用户消息用高对比深色胶囊，角色消息用浅色气泡；这种「一深一浅」的对话层级非常清楚。
- 品牌色和阅读面分离：黄色只做品牌/营销，不铺在聊天正文下面。

**不可借**

- 荧光黄做阅读底：长文会刺眼，且不利于暗色模式。
- 全屏剧情画：需要持续供给高质量插画；blur 的导入卡没有这个供给。
- 底部「按住说话」+ 社区互动图标：与 blur 首发「文字对话 + 应用内主动留言」的重心不一致，视觉上会显得吵。

**来源**：猫箱 App Store 页 <https://apps.apple.com/cn/app/id6475000292>；官网 <https://maoxiangai.com/>；图标取自 iTunes lookup。

---

### 2.3 筑梦岛：唯一「浅色纸页」，最接近长线叙事

**品牌与图标**【一手】

- 图标是紫色渐变：`#4816B6` → `#6C38CA`，中间是白色小岛/尖塔，像水面上的梦。主色聚类 `#6431C6`、`#4816B6`、`#5422BC`、`#6C38CA`、`#D5BDF7`。
- 官网是浅紫渐变底 + 深紫品牌字；品牌字是「筑梦岛」三个字的高对比宋体/衬线，标签「跨 越 星 河 为 梦 发 声」做了很宽的字距。这是五家里唯一把「文学排版」当品牌资产的。

**界面色彩（近似）**【一手/实测】

| 角色 | 近似色 | 观察 |
|---|---|---|
| 页面底 | `#D5C6FC`–`#E4D6F9` | 浅紫渐变，低饱和、偏灰 |
| 手机内底 | `#F4EEFC` | 更浅的紫白，接近纸 |
| 卡片 | `#FFFFFF` | 白卡 + 柔和阴影 |
| 品牌字 | 深紫（近 `#3B1E8C`） | 高对比宋体/衬线，只在标题 |
| 用户气泡 | `#E0DFFF` | 淡紫，深色字 |
| 角色气泡 | `#FFFFFF` | 白底，深色字 |
| 强调 | 紫 + 少量珊瑚/粉 | 亲密度、礼物、标签 |

**字体**【一手/推断】

- 品牌/营销标题是宋体或高对比衬线；正文是系统无衬线（PingFang SC 一类）；官网拉丁字符用 Inter，中文 fallback 是微软雅黑。
- 这印证了一个重要区分：**衬线是「品牌声音」，不是「聊天正文」**。筑梦岛的聊天正文并没有用宋体。

**图像与构图**【一手】

- 角色是 2D 精绘古风/都市，脸更柔、色彩更粉紫；角色详情页是「沉浸空间」：全屏立绘 + 玻璃 HUD（亲密度、每日牵绊、心跳事件、送礼/表白/去聊天），像游戏角色页。
- 首页是白卡信息流：推荐、登岛必聊、发现更多；卡片有 20–24 圆角、轻阴影、彩色标签。
- 聊天屏是浅紫底 + 白色角色气泡 + 淡紫用户气泡，圆角 24 左右；输入条是浅色胶囊。

**形状与组件**【一手/推断】

- 圆角 20–24，白卡 + 1px 级描边/阴影；HUD 芯片是半透明玻璃 + 细白边；亲密度是环形进度。
- 组件层级比星野/猫箱「软」：没有强烈发光，没有黑底，靠白卡和紫字做层次。

**可借**

- 浅色文学画布 + 白卡 + 单一紫强调，证明「长线叙事」不一定要黑底。
- 品牌衬线只用于标题/日期/章节，正文用无衬线；这个分工可以直接抄。
- HUD 玻璃芯片用于「关系状态/记忆/亲密度」，比把数值塞进聊天气泡更干净。

**不可借**

- 紫色渐变 + 白色小岛 + 「梦境」文案，已经是筑梦岛的强心智；blur 再用紫，会被当成追随者。
- 大面积浅紫渐变 + 粉色标签，偏女性向/言情；如果 blur 的原创角色谱系更杂，会限制受众。
- 装饰性小字/低对比紫字在浅紫底上容易糊；长文正文不要用。

**来源**：筑梦岛 App Store 页 <https://apps.apple.com/cn/app/id6465838500>；官网 <https://www.zhumengdao.com/>；图标取自 iTunes lookup。

---

### 2.4 Character.AI：酸性色块 + 黑底，最「互联网原生」

**品牌与图标**【一手】

- 图标 93.6% 纯黑 + 4.2% 白，图形是白色 `(c.ai)` 字标；没有图形符号，纯靠字标。
- 商店截图的背景是酸性色块：钴蓝 `#0055FF`、柠檬 `#FEE600`、天蓝 `#9EC9FF`、粉 `#E8A6FF`、绿 `#00E676`；上面叠黑色像素棋盘/方点图案。标题是超大的 lowercase grotesque，几乎顶到边。
- 这套视觉不是「陪伴」，是「表达/玩」；它把 AI 角色聊天包装成一种互联网文化产品。

**界面色彩（近似）**【一手/实测】

| 角色 | 近似色 | 观察 |
|---|---|---|
| App 底 | `#131313` | 近黑 |
| 卡片/气泡 | `#1E1E1E`–`#333333` | 深灰，靠亮度分层 |
| 选中 chip | `#F2F2F2` 白底黑字 | 高对比胶囊 |
| 正文 | 白/近白 | 深色底上的白字 |
| 叙事 | 白/近白衬线斜体 | 与对白的无衬线区分 |
| 营销色 | 酸蓝/酸黄/酸粉/酸绿 | 只在外层，不进入聊天正文 |

**字体**【一手/推断】

- UI 是 grotesque 无衬线（字面紧凑、几何感强），营销标题多为全小写；聊天里的叙事段落是**衬线斜体**，对白是无衬线。这个「叙事衬线 / 对白无衬线」的双轨，是五家里最值得研究的排版决策。
- 英文语境下，衬线斜体天然有「小说/旁白」的联想；中文没有同样的斜体传统，不能直接照搬（见 4.5）。

**图像与构图**【一手】

- 聊天背景是全屏场景画，压一层青绿/暗色蒙层；角色消息是半透明深色块，用户消息是深灰气泡，头像在两侧。
- 首页是「For You」全屏卡片流，像 TikTok/小红书；角色卡是竖版图卡 + 名字 + 一句简介 + 对话数。
- 底部是五个图标 + 圆形个人头像；输入是胶囊，右侧有图片/表情/语音按钮。

**可借**

- 叙事/对白的字体分工：英文可以用衬线斜体，中文可以改成「全宽叙事块 + 次级墨色 + 左侧细线」。
- 全屏场景 + 暗色蒙层：如果角色卡有封面图，可以用「封面图 + 40% 黑蒙层」做聊天背景；没有封面就用纸色底，不强求。
- 胶囊输入 + 五个 tab 的克制：聊天页只留必要动作，不堆社区图标。

**不可借**

- 酸性色块进入 App 内：会抢角色和文字的注意力；适合营销，不适合阅读。
- 深灰气泡 + 深色底的低对比：长文容易累；HIG 建议正文至少 4.5:1，最好 7:1。
- UGC 艺术风格完全失控：首页风格从动漫到拼贴都有，品牌一致性靠外壳硬撑；blur 首发应保持统一的「纸页」外壳。

**来源**：Character.AI App Store 页 <https://apps.apple.com/us/app/id1671705818>；官网 <https://character.ai/>；图标取自 iTunes lookup。

---

### 2.5 Talkie：和星野同一套黑金语法

**状态说明**【一手/二手】

- 截至 2026-12-06，美国区 App Store 按名称检索没有 Talkie 官方条目；官网 `talkie-ai.com` 本次检索不可达（可能是网络或站点原因，不能断言关闭）。视觉证据来自 Google Play 列表的第三方镜像（PocketAPK），截图分辨率较低，只用于方向判断。
- 据多家媒体报道，Talkie 是 MiniMax 的海外产品，与星野同源；这和两者几乎相同的黑金视觉互相印证【二手】。

**品牌与界面**【二手/实测】

- 黑色底 + 金色/奶油色标题（截图近似 `#ECD491`、`#D9BD79`），角色卡是竖版，细金边、圆角 12–16，像塔罗牌/收藏卡。
- 商店文案：「Dive into the AI World」「Billions of Characters are Eager to Talk with You」「Available to Chat 24/7」「Create Your Own AI」；标题是金色无衬线，正文白色。
- 角色是 2D 半写实立绘，光影强，背景暗；卡墙密度很高，一屏能放很多角色。

**可借**

- 金色细边 + 暗底，能把「角色卡」做成有收藏感的物件；如果 blur 的角色卡有封面，可以用 1px 暖色描边 + 20 圆角，而不是重阴影。
- 黑金在海外市场已经被验证有辨识度；但它也是这个品类最饱和的组合。

**不可借**

- 和星野同源导致视觉同质化；blur 如果做黑金，会被直接归到「又一个星野/Talkie」。
- 高密度卡墙适合「发现」，不适合「长线共同叙事」；blur 的首屏应该更安静。

**来源**：PocketAPK 的 Talkie Google Play 列表镜像 <https://www.pocketapk.com/info/22469>；MiniMax/星野/Talkie 关系见界面新闻 <https://www.jiemian.com/article/13865072.html>。

---

## 3. 横向规律

### 3.1 三种视觉原型

| 原型 | 代表 | 画布 | 角色画 | 情绪 | 对 blur 的适配 |
|---|---|---|---|---|---|
| 深色舞台 | 星野、Talkie、猫箱（应用内） | 黑/深灰 | 全屏立绘/场景 | 沉浸、夜间、电影感 | 视觉强，但供给重、同质化 |
| 酸性互联网 | Character.AI | 黑 + 酸色营销 | UGC 拼贴 | 玩、表达、社区 | 不适合长文阅读 |
| 浅色纸页 | 筑梦岛 | 浅紫/白 | 全屏立绘 + 白卡 | 梦、文学、关系 | 最接近长线叙事，但紫色已被占 |

**空位**：五家里没有「暖中性纸色 + 非紫强调 + 不依赖全屏画」的样本。这是 blur 可以占的位置。

### 3.2 七个共性

1. **中性底 + 一个强调色**：没有一家用多色品牌系统；即使 Character.AI 的酸色，也是「黑/白 + 一组平涂色块」，不是彩虹渐变。
2. **深色占多数**：5 家里 4 家以深色为主；浅色只有筑梦岛。深色让角色画发光，浅色让文字呼吸。
3. **2D 立绘为主**：当前素材没有把 3D avatar 当主视觉；「3D 形象」不是品类门槛。
4. **大圆角 + 胶囊**：气泡 20–28，按钮/输入 capsule，卡片 16–24；圆角是「柔软/陪伴」的通用信号。
5. **气泡是性格**：星野的 P 形尾、猫箱的彩色名条、筑梦岛的无尾白气泡、Character.AI 的半透明叙事块——每家都在气泡上做识别。
6. **角色 vs 用户的对比靠明度/温度**：暖 vs 冷、白 vs 黑、浅 vs 深；不是靠两个品牌色。这是最值得抄的对话层级方法。
7. **品牌色与阅读面分离**：猫箱的荧光黄只在外层，星野的金只做强调，Character.AI 的酸色只做营销；没有一家把高饱和品牌色铺满长文阅读区。

### 3.3 三个反直觉发现

1. **「全屏角色画」不是必须的**：它需要持续供给高质量插画；筑梦岛的白卡 + 角色详情页也能承载「沉浸」，而且更适合长文。blur 的导入卡策略更适合「头像 + 可选封面」，不是「每个角色一张场景画」。
2. **衬线不是中文长文的最优解**：英文的衬线斜体叙事很好看，但中文没有斜体传统，且系统 serif 对中文会回退到无衬线（见 4.5）。中文的「叙事感」可以靠版式（全宽块、左侧线、次级墨色、段间距），而不是字体。
3. **品牌金/黄不适合做货币色**：星野的金既是品牌又是权益暗示，猫箱的黄是获客色；blur 的蓝瓶/红瓶需要清晰的语义色，品牌强调色必须让位。

### 3.4 对 blur 的含义

- **不要做「第五个黑金」**：星野/Talkie 已经把黑金做到极致，猫箱把荧光黄做到极致，筑梦岛把紫色做到极致；追随只会被归类。
- **把「角色画」变成可选素材**：用户导入的 PNG 角色卡通常有头像/立绘，但不一定有场景；视觉系统要能在「只有头像」时仍然完整。
- **长文需要「块」，不是「泡」**：短对白用气泡，长叙事用全宽块；这是从 Character.AI 的英文叙事块得到的结构启发，但用中文的方式实现。
- **一个强调色 + 两个语义色**：品牌强调色（黛青）+ 蓝瓶/红瓶语义色，三者互不抢占。

---

## 4. 设计 tokens 的可借鉴结构

### 4.1 竞品没有公开 tokens

五家都没有公开的设计系统/token 文档（截至 2026-12-06 检索）。能借鉴的不是他们的变量名，而是**结构**：

- Carbon 把颜色分成 core tokens（`$background`、`$layer-01`、`$text-primary`、`$border-subtle`…）和 component tokens（`$chat-bubble-user`、`$chat-bubble-agent`、`$chat-prompt-background`…）。聊天产品最需要的正是这组「组件级」token【一手】<https://carbondesignsystem.com/elements/color/tokens/>。
- Apple 用语义化动态色（`label`、`secondaryLabel`、`separator`、`systemBackground`）和 Asset Catalog 的 Any/Dark/High Contrast 变体；HIG 明确要求自定义颜色提供浅色/深色/高对比变体【一手】<https://developer.apple.com/design/human-interface-guidelines/color>。
- DTCG 格式用 alias/reference 把 primitive 值映射到 semantic token；这是「三层结构」的通用做法，但该文档是 preview draft，不能当权威规范【一手】<https://www.designtokens.org/tr/drafts/format/>。

### 4.2 建议的三层结构

```text
primitive（只存在于 Asset Catalog / 代码常量，不在视图里直接用）
  paper.100 = #F6F1E7
  ink.900   = #1B1A17
  teal.700  = #2F5D5A
        ↓ alias
semantic（按用途命名，视图只用这一层）
  bg.canvas
  bg.surface
  text.primary
  text.secondary
  accent.primary
  bubble.character
  bubble.user
  border.hairline
  state.danger
  potion.blue
  potion.red
        ↓ 只在必要时
component（组件专用，避免语义 token 被滥用）
  chat.bubble.character
  chat.bubble.user
  chat.storyBlock
  chat.note.proactive
  chat.input
  button.primary
  card.character
  pill.potion.blue
  pill.potion.red
```

**原则**：

- primitive 不进视图；视图只认 semantic/component。
- 语义名描述「用途」，不描述「颜色」：`text.secondary` 而不是 `gray500`。
- 组件 token 只在语义 token 不够具体时出现；不要为每个组件复制一套色板。
- 颜色不单独承载信息：蓝瓶/红瓶同时有文字/图标，符合 HIG「不要只靠颜色区分」【一手】。

### 4.3 品类特有的 token（从竞品逆向归纳）

| Token 角色 | 为什么需要 | 竞品对应观察 |
|---|---|---|
| `chat.bubble.character` | 角色说话的容器 | 星野暖棕、猫箱近白、筑梦岛白 |
| `chat.bubble.user` | 用户说话的容器 | 星野冷灰蓝、猫箱黑、筑梦岛淡紫 |
| `chat.storyBlock` | 长叙事/动作描写，不放进气泡 | Character.AI 的全宽叙事块 |
| `chat.note.proactive` | 主动留言/重逢留言的「信件」感 | 竞品多用普通气泡，缺少独立样式 |
| `chat.input` | 输入条，长文场景要够大 | 星野胶囊、猫箱黑色语音条、c.ai 胶囊 |
| `speaker.label` | 多角色/群聊时标识说话人 | 猫箱彩色名条 |
| `scene.scrim` | 全屏画上的文字保护层 | Character.AI 青绿蒙层、猫箱深色浮层 |
| `pill.potion.blue` / `pill.potion.red` | 双代币的视觉身份 | 竞品多把货币做成金色/钻石，blur 要区分 |
| `badge.system` | 系统提示/免责声明，和角色语气分开 | c.ai 的 AI 免责声明、星野的系统标签 |

### 4.4 SwiftUI 落地约束（来自 Apple HIG）

- **颜色**：自定义颜色必须提供浅色/深色/高对比变体；Asset Catalog 里建 `Any, Dark, High Contrast Any, High Contrast Dark` 四个 appearance【一手】。
- **对比度**：正文至少 4.5:1，小字尽量 7:1；HIG Dark Mode 明确给出这两个数【一手】。
- **不要自建外观开关**：HIG 建议尊重系统浅色/深色设置，不要提供 App 专属的 appearance 选项；只有沉浸式媒体场景才考虑永久深色【一手】<https://developer.apple.com/design/human-interface-guidelines/dark-mode>。
- **动态字体**：用系统 text style（`.body`、`.title`…）而不是固定 pt；自定义字体要用 `relativeTo:` 支持 Dynamic Type；iOS 默认正文 17pt，最小 11pt【一手】<https://developer.apple.com/design/human-interface-guidelines/typography>。
- **Liquid Glass**：iOS 26+ 的系统栏/标签栏会用 Liquid Glass；HIG 建议「在玻璃上少用颜色，把品牌色放在内容层」【一手】<https://developer.apple.com/design/human-interface-guidelines/color>。因此自定义 tab bar 不要做不透明大色块；让系统材质工作，品牌色放在内容/按钮/标题上。
- **减少透明度/增强对比**：提供 `Reduce Transparency` 下的不透明 fallback；用 `@Environment(\.accessibilityReduceTransparency)` 切换。
- **降低动态效果**：用 `@Environment(\.accessibilityReduceMotion)` 关闭粒子/视差，只保留淡入。

### 4.5 中文字体落地风险（实测，重要）

**问题**：`Font.system(.body, design: .serif)` 在英文里是 New York，但 New York 没有中文字形；中文会走系统 fallback。我们在本机 CoreText 验证（macOS，非 iOS 真机）【实测】：

```text
request=NewYork-Regular  resolved=Helvetica      hasCJK=false
request=Songti SC        resolved=STSongti-SC-Regular hasCJK=true
request=PingFang SC      resolved=PingFangSC-Regular  hasCJK=true
cascade for NewYork zh-Hans:
  LucidaGrande
  .AppleSymbolsFB
  PingFangSC-Regular   ← 中文回退到无衬线
  PingFangTC-Regular
  ...
```

> 说明：本机 macOS 13 没有按 `NewYork-Regular` 这个 PostScript 名解析到 New York，回退成了 Helvetica；但关键结论不变——该字体不含中文字形，中文 cascade 落到 PingFang SC。iOS 的 New York 可用性更好，仍需在目标系统上复核最终字形。

结论：

- 不能假设 `design: .serif` 会给中文衬线；它很可能给你「英文衬线 + 中文黑体」的混排，破坏一致性。
- 如果视觉方向需要中文衬线，只有两条路：
  1. **系统字体**：`Font.custom("Songti SC", size: 17, relativeTo: .body)`，iOS 内置宋体；需要在目标 iOS 版本真机/模拟器验证字体存在与字重（Songti SC 有 Regular/Bold/Black 等）。优点：零包体；缺点：字体名是字符串，Apple 可能调整，且中英混排的字重需要手动配。
  2. **内置开源字体**：Noto Serif SC / Source Han Serif SC（SIL OFL），用 `pyftsubset` 做常用字子集；优点是跨版本一致；缺点是包体增加（未子集约数 MB 到十几 MB，需实测），且要自己维护。
- **MVP 推荐**：正文/聊天用系统无衬线（PingFang SC）；衬线只用于短标题、日期分隔、章节名（Songti SC，带 fallback）；长叙事用「全宽块 + 次级墨色 + 左侧细线」表达「故事」，不依赖衬线。
- **不要**：中文正文用合成斜体（`italic()` 在中文上会机械倾斜，观感差）；动作描写用斜体；中英混排时逐字设字体。

### 4.6 SwiftUI 代码骨架（示意）

只表达命名与组合方式，不是完整实现；颜色值应放在 Asset Catalog，代码里不要出现 hex。

```swift
enum BlurColor {
    static let canvas          = Color("bgCanvas")
    static let surface         = Color("bgSurface")
    static let textPrimary     = Color("textPrimary")
    static let textSecondary   = Color("textSecondary")
    static let accent          = Color("accentPrimary")
    static let accentOnPrimary = Color("accentOnPrimary")
    static let bubbleUser      = Color("bubbleUser")
    static let bubbleCharacter = Color("bubbleCharacter")
    static let potionBlue      = Color("potionBlue")
    static let potionRed       = Color("potionRed")
}

enum BlurFont {
    static let body      = Font.system(.body)                 // PingFang SC / SF
    static let narrative = Font.system(.body)                 // 中文长文：先不衬线
    static let title     = Font.system(.title2, design: .default).weight(.semibold)
    static let display   = Font.custom("Songti SC", size: 28, relativeTo: .title)
    static let caption   = Font.system(.caption)
}

struct ChatBubble: View {
    let text: String
    let isUser: Bool

    var body: some View {
        Text(text)
            .font(BlurFont.body)
            .foregroundStyle(BlurColor.textPrimary)
            .padding(.vertical, 10)
            .padding(.horizontal, 14)
            .background(isUser ? BlurColor.bubbleUser : BlurColor.bubbleCharacter)
            .clipShape(
                UnevenRoundedRectangle(
                    topLeadingRadius: 20,
                    bottomLeadingRadius: isUser ? 20 : 6,
                    bottomTrailingRadius: isUser ? 6 : 20,
                    topTrailingRadius: 20,
                    style: .continuous
                )
            )
            .frame(maxWidth: 300, alignment: isUser ? .trailing : .leading)
    }
}
```

> `UnevenRoundedRectangle` 需要 iOS 17+；若最低版本更低，用自定义 `Shape` 画圆角矩形 + 一个尾角。`Font.custom` 的 `relativeTo:` 让 Songti SC 跟随 Dynamic Type；调用前用 `UIFont(name: "Songti SC", size: 17) != nil` 做可用性判断并 fallback。

---

## 5. 视觉方向候选（为 #29 备料）

> 说明：以下是方向与 token 草案，不是最终视觉稿；#29 负责拍板、做关键屏草案与批评。所有色值都给了对比度，便于直接判断可读性。

### 5.1 候选 A：纸页 · 墨（推荐）

**概念**：把对话当成两个人共同写的一叠纸。角色的话是纸上的字，主动留言是夹在门缝里的信，记忆是页边的批注。产品名 blur 的「模糊」体现在柔焦的头像边缘、淡淡的墨晕，而不是把文字糊掉。

**情绪**：安静、亲近、文学、可长期相处；不甜腻，也不冷。

**为什么适合「原创角色 RP / 长线共同叙事」**：

- 长文阅读友好：暖纸底 + 深墨字，比纯白/纯黑柔和；全宽叙事块能承载 10 行以上的段落。
- 角色画依赖低：没有封面时，纸色 + 头像 + 名字仍然完整；有封面时，封面只做角色页/顶部，不要求铺满聊天。
- 与产品机制同构：主动留言=信，记忆=批注，日记=页；视觉语言能直接长到功能上。
- 与竞品差异明显：不是黑金、不是荧光黄、不是紫。

**色彩 tokens**：

| Token | Light | Dark | 用途/对比度 |
|---|---|---|---|
| `bg.canvas` | `#F6F1E7` | `#101214` | 页面底；暖纸 / 夜墨 |
| `bg.surface` | `#FFFDF8` | `#171A1C` | 卡片、输入条、角色气泡 |
| `bg.surfaceRaised` | `#FFFFFF` | `#1F2426` | 弹层、选中卡片 |
| `bg.subtle` | `#EDE4D6` | `#1F2426` | 分组底、引用块 |
| `text.primary` | `#1B1A17` | `#EFE8DA` | 15.46:1 / 15.4:1 |
| `text.secondary` | `#6B665E` | `#B5ADA0` | 5.06:1 / 8.45:1 |
| `text.tertiary` | `#746D60` | `#8F887C` | 4.55:1 / 5.35:1，仅辅助 |
| `accent.primary` | `#2F5D5A` | `#8FC3BC` | 6.58:1 / 9.57:1 |
| `accent.onPrimary` | `#FFFFFF` | `#101214` | 7.41:1 / 9.57:1 |
| `accent.soft` | `#DCE8E5` | `#2A3B39` | 用户气泡、选中底 |
| `bubble.character` | `#FFFFFF` | `#1F2426` | 角色气泡 |
| `bubble.user` | `#E7EFEC` | `#2A3B39` | 用户气泡；深字 14.88:1 / 9.66:1 |
| `border.hairline` | `#1B1A17` @ 10% | `#FFFFFF` @ 10% | 0.5pt 描边 |
| `state.danger` | `#B4462F` | `#E08A7A` | 删除/错误；白字 5.44:1 |
| `potion.blue` | `#3F6FD1` | `#8FB0F2` | 蓝瓶；白字 4.77:1 / 深字 8.64:1 |
| `potion.red` | `#B94444` | `#E89292` | 红瓶；白字 5.29:1 / 深字 8.01:1 |
| `scrim.chat` | `#000000` @ 35% | `#000000` @ 45% | 封面图上的文字保护 |

> 对比度按 WCAG 公式计算；`text.tertiary` 恰好过 4.5，别再往下调。深色模式的 `potion.*` 用浅色填充 + 深色字，避免在暗底上发光。

**字体 tokens**：

| Token | 字体 | 大小/行高 | 用途 |
|---|---|---|---|
| `type.display` | Songti SC / New York（短标题） | 28/36，bold/medium（视字体） | 章节名、日期、主动留言标题 |
| `type.title` | PingFang SC / SF | 22/28，semibold | 屏幕标题、角色名 |
| `type.headline` | PingFang SC / SF | 17/22，semibold | 按钮、卡片标题 |
| `type.body` | PingFang SC / SF | 17/26，regular | UI 正文、短对白 |
| `type.narrative` | PingFang SC / SF | 17/28，regular | 长叙事、动作描写 |
| `type.caption` | PingFang SC / SF | 13/18，regular | 时间、元数据 |
| `type.micro` | PingFang SC / SF | 11/14，medium | 标签、角标 |

- 中文正文不要用 `italic()`；动作描写用 `text.secondary` + 左侧 2pt 竖线 + 段前 8pt。
- `type.display` 如果 Songti SC 不可用，fallback 到 `Font.system(.title, design: .serif)`（英文衬线、中文黑体）；宁可混排，也不要看起来像坏字。
- 所有字号用相对 text style，支持 Dynamic Type；不要写死 `.system(size: 17)`。

**形状/间距/动效 tokens**：

| Token | 值 | 用途 |
|---|---|---|
| `radius.sm` | 8 | 小标签、输入内元素 |
| `radius.md` | 12 | 小卡片、缩略图 |
| `radius.lg` | 20 | 角色卡、对话气泡 |
| `radius.xl` | 24 | 大卡片、输入条 |
| `radius.sheet` | 28 | 底部弹层 |
| `space.1…10` | 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 | 4pt 基准 |
| `border.hairline` | 0.5pt | 白卡描边 |
| `shadow.card` | `0 8 24 rgba(27,26,23,0.06)` | 仅浅色；深色用描边 |
| `motion.quick` | 0.18s easeOut | 按钮/选中 |
| `motion.standard` | 0.25s easeOut | 消息进入 |
| `motion.gentle` | 0.40s easeOut | 主动留言/来信 |

**组件 tokens**：

| 组件 | 规格 |
|---|---|
| `chat.bubble.character` | `bubble.character`，`text.primary`，圆角 20，尾角 6（左下），内边距 14×16，最大宽度 78% |
| `chat.bubble.user` | `accent.soft`，`text.primary`，圆角 20，尾角 6（右下），内边距 14×16，最大宽度 78% |
| `chat.storyBlock` | 全宽，左右 20pt 边距，无气泡；`text.narrative`；左侧 2pt `accent.primary` @ 20%；段间距 12 |
| `chat.note.proactive` | `bg.subtle`，圆角 16，内边距 16；顶部 13pt `type.caption`「来信 · 今天 21:40」；正文 `type.body`；右上角 6pt 黛青圆点 |
| `chat.input` | `bg.surface`，圆角 24，高 48；左侧「＋」，右侧发送按钮 32pt 圆，`accent.primary` |
| `button.primary` | `accent.primary` 底，`accent.onPrimary` 字，圆角 16，高 52，`type.headline` |
| `button.secondary` | 透明底，1pt `accent.primary` 描边，`accent.primary` 字，圆角 16，高 52 |
| `card.character` | `bg.surface`，圆角 20，`shadow.card`；封面 3:4，无封面时用「头像主色渐变」占位 |
| `pill.potion.blue` | `potion.blue` 底，`accent.onPrimary` 字/图标，capsule，高 24；必须带「蓝瓶」文字或瓶形图标 |
| `pill.potion.red` | `potion.red` 底，`accent.onPrimary` 字/图标，capsule，高 24；必须带「红瓶」文字或瓶形图标 |
| `badge.system` | `bg.subtle`，`text.secondary`，圆角 6，`type.micro`；用于「AI 生成」免责声明 |

**关键屏视觉草案（文字，不是线框交付）**：

- **对话屏**：顶部是角色名（`type.title`）+ 小头像 + 状态「在写…」；背景是暖纸色，顶部有一层极淡的黛青墨晕（`LinearGradient` 6% → 0）。短对白用气泡；长叙事用全宽块；主动留言用「来信」卡，和普通气泡明显不同。输入条是白色胶囊，发送按钮是黛青圆。底部 tab 在支持 Liquid Glass 的系统上交给系统材质，不自定义不透明底。
- **角色页**：顶部 3:4 封面（有则用，无则用头像主色渐变 + 角色名首字）；下面白卡：角色名、标签、一句简介；「开始对话」主按钮；「记忆」「主动留言」「角色设定」三张白卡。整体像一本人物小传，不像游戏角色页。
- **记忆/日记页**（模块屏示例）：顶部 Songti SC 日期「2026 · 12 · 06」；下面时间线，每条记忆是一张白卡，左侧 2pt 黛青线；「置顶记忆」用 `bg.subtle` 区分；没有游戏化进度条。

**风险**：

- 可能被评价「像笔记/阅读 App，不够陪伴」。缓解：暖纸、柔焦头像、来信卡、打字状态的轻微呼吸；不要用冷白和硬阴影。
- 黛青在低端屏上可能偏灰；需要在 sRGB/P3 和户外光下测。
- 如果角色卡封面质量参差，纸色底会把烂图暴露得更明显；需要统一的图片处理（圆角、轻微暖色叠层、降饱和 5%）。

### 5.2 候选 B：夜航 · 灯

**概念**：深夜的船/房间，只留一盏灯。角色是灯下的人，聊天是低声说话；主动留言是灯亮了一下。

**情绪**：私密、夜间、陪伴感强；比星野柔和，比 c.ai 温暖。

**色彩 tokens（摘要）**：

| Token | 值 | 说明 |
|---|---|---|
| `bg.canvas` | `#0B0C0E` | 近黑，带一点蓝 |
| `bg.surface` | `#15171A` | 卡片/输入 |
| `bg.surfaceRaised` | `#1D2024` | 弹层 |
| `text.primary` | `#F2EBDD` | 16.5:1 |
| `text.secondary` | `#A9A296` | 7.73:1 |
| `accent.primary` | `#D9A45B` | 琥珀灯；8.77:1 |
| `accent.onPrimary` | `#0B0C0E` | 8.77:1 |
| `bubble.character` | `#1D2024` | 13.78:1 |
| `bubble.user` | `#2C3540` | 10.47:1 |
| `state.danger` | `#E08A7A` | 暗底上的柔红 |

**字体/形状**：与 A 共用结构；标题可用更暖的琥珀色；气泡圆角 20–24；动效更慢（0.3–0.4s），像灯渐亮。

**可借**：夜间陪伴的情绪价值；琥珀色比金色更柔，适合主动留言/回忆高亮。

**风险**：

- 和星野/Talkie 的黑金同质化严重；除非在字体、版式、插画上做出明显差异，否则会被当成「黑金跟随者」。
- 深色长文阅读疲劳；如果只做深色，会丢掉白天场景。
- 琥珀色和「红瓶」的红色需要仔细分开；否则货币语义混乱。

**定位**：不建议作为独立首选；更适合作为 A 的「夜间强调色」——比如主动留言卡在深色模式下用琥珀点，而不是把整个品牌换成黑金。

### 5.3 候选 C：梦页 · 紫

**概念**：把聊天做成一本会发光的梦书；浅紫纸、深紫字、珊瑚色批注。

**情绪**：浪漫、梦、女性向、柔软；最接近筑梦岛。

**色彩 tokens（摘要）**：

| Token | 值 | 说明 |
|---|---|---|
| `bg.canvas` | `#F4EFFF` | 浅紫纸 |
| `bg.surface` | `#FFFFFF` | 白卡 |
| `bg.subtle` | `#E9E0FF` | 分组底 |
| `text.primary` | `#241C3B` | 14.29:1 |
| `text.secondary` | `#6E6385` | 4.92:1 |
| `accent.primary` | `#5B3FC4` | 7.11:1 白字 |
| `accent.soft` | `#E4DBFF` | 用户气泡 |
| `bubble.character` | `#FFFFFF` | 白气泡 |
| `accent.coral` | `#E86A5A` | 只做图形/徽章；深紫字 5.09:1，白字只有 3.16:1，不能做正文 |

**字体/形状**：Songti SC 标题 + PingFang 正文；圆角 20–24；白卡 + 柔和阴影；可以有很轻的星光/纸屑，但不要粒子爆炸。

**可借**：如果目标用户明确偏女性向/言情，这套情绪是最容易被接受的；珊瑚色可以做「心动/主动」的小徽章。

**风险**：

- 和筑梦岛的紫 + 白 + 梦意象高度重合；差异只剩色相，容易被认为「换皮」。
- 紫色是 AI 陪伴品类的陈词滥调（星空/梦境），品牌记忆点弱。
- 珊瑚色对比度不够，不能做白字按钮；会限制 UI。
- 浅紫 + 白卡 + 粉标签的组合偏窄，可能把非言情用户挡在门外。

**定位**：备选；只有在用户研究明确「女性向/浪漫」是核心时，才建议采用，并且要把紫换成更灰的「雾紫」、把珊瑚限制在徽章，避免直接像筑梦岛。

### 5.4 对比与推荐

| 维度 | A 纸页·墨 | B 夜航·灯 | C 梦页·紫 |
|---|---|---|---|
| 与竞品差异度 | 高 | 低（黑金） | 低（紫） |
| 实现成本 | 低 | 低 | 低–中 |
| 对角色画依赖 | 低 | 中 | 中 |
| 长文阅读 | 最好 | 好 | 中 |
| 情感温度 | 中高，需要细节 | 高 | 高 |
| 受众宽度 | 宽 | 中 | 窄（偏女性向） |
| 主要风险 | 像笔记/阅读器 | 同质化、暗色疲劳 | 同质化、受众窄 |
| 结论 | **首选** | 备选/夜间点缀 | 备选 |

**推荐**：A 作为首发主方向；B 不作为独立品牌，而是把「琥珀灯」降级为 A 的深色模式强调色/主动留言高亮；C 只有在用户研究明确偏浪漫女性向时才启用。

**为什么是 A，而不是「更安全」的 B/C**：

- 这个品类的视觉已经高度同质化；A 是唯一一个「不用改产品结构就能差异化的空位」。
- A 对内容供给最友好：不需要全屏画、不需要 3D、不需要定制字体；一个独立开发者可以用 SwiftUI + 系统字体 + 用户导入卡做出来。
- A 和「长线共同叙事」的机制同构：信、页、批注、日期、章节——这些视觉元素可以自然长到主动留言、记忆、日记上，而不是贴一层皮肤。
- A 的风险是「太安静」，但这是可以通过暖纸、柔焦、来信卡、打字呼吸来调的；B/C 的风险是「太像别人」，这是结构性的，调不回来。

**给 #29 的决策触发条件**：

- 如果批评反馈「不够温暖/不像陪伴」：先加暖纸（`#F8F0E3`）和琥珀色的主动留言点，不要直接换黑金。
- 如果反馈「太像筑梦岛」：检查是否用了紫；A 应该完全没有紫，只有黛青 + 暖纸。
- 如果反馈「太像笔记 App」：加角色头像的柔焦光环、来信卡的折角、对话中的轻微手写感（但不要手写字体），不要加游戏化 HUD。
- 如果反馈「长文读不动」：把长叙事从气泡改成全宽 `storyBlock`，行高 28，段间距 12；不要缩小字号。

---

## 6. 给 #29 的直接输入

### 6.1 必须拍板的 token 决策

1. **主色**：黛青 `#2F5D5A` 还是琥珀 `#D9A45B`？前者差异大、后者温暖但同质化。
2. **画布**：暖纸 `#F6F1E7` 还是冷白 `#FFFFFF`？暖纸更文学，冷白更现代。
3. **深色模式**：是否做完整的 dark palette（推荐做，跟随系统，不自建开关）。
4. **叙事排版**：长叙事用全宽块还是气泡？推荐全宽块；这是「长线叙事」的关键。
5. **中文衬线**：只用于标题（Songti SC）还是正文也用（需要内置 Noto Serif SC）？推荐只用于标题。
6. **角色画策略**：头像 + 可选封面，还是要求全屏场景？推荐前者。
7. **主动留言样式**：普通气泡还是「来信」卡？推荐独立卡，和聊天区分。
8. **货币色**：蓝瓶 `#3F6FD1` / 红瓶 `#B94444` 是否与品牌色冲突？黛青不冲突；琥珀会冲突。

### 6.2 关键屏视觉草案（可直接画成粗线框）

**对话屏**：

```text
┌──────────────────────────────────┐
│ ‹   季夏                     ⋯   │  nav: title 17 semibold; 右侧更多
│     在写…                         │  caption, text.secondary
├──────────────────────────────────┤
│                                  │
│  ╭────────────────────────────╮  │  character bubble: white, 20/6
│  │（抬眼）你回来了。           │  │  body 17/26
│  ╰────────────────────────────╯  │
│                                  │
│       ╭──────────────────────╮   │  user bubble: accent.soft, 20/6
│       │ 嗯，刚到家。          │   │
│       ╰──────────────────────╯   │
│                                  │
│  ┌ 来信 · 今天 21:40 ─────────┐  │  proactive note: bg.subtle, 16
│  │ 我把今天的事记下来了。      │  │  caption + body
│  │ 明天想听你说说。            │  │
│  └────────────────────────────┘  │
│                                  │
├──────────────────────────────────┤
│ ＋   说点什么…              ◉    │  input: white, capsule 24
└──────────────────────────────────┘
```

**角色页**：

```text
┌──────────────────────────────────┐
│ ‹                          ⋯     │
│  ┌────────────────────────────┐  │  3:4 cover (or avatar gradient)
│  │        角色封面             │  │
│  │  季夏      校园 / 温柔      │  │  name overlay + tags
│  └────────────────────────────┘  │
│  季夏                             │  title 22
│  「你是我漫长夏天里，最亮的一页。」│  secondary 15/22
│  ┌────────────┐ ┌────────────┐   │
│  │  开始对话   │ │   记忆      │   │  primary + secondary
│  └────────────┘ └────────────┘   │
│  ┌ 角色设定 ─────────────────┐   │
│  │ 性格 / 说话风格 / 陪伴密度  │   │  white card
│  └────────────────────────────┘   │
└──────────────────────────────────┘
```

**记忆页**：

```text
┌──────────────────────────────────┐
│ 记忆 · 季夏                  ＋   │
├──────────────────────────────────┤
│ 2026 · 12 · 06                    │  Songti SC, caption, tracking 1
│ ┃ 第一次说「晚安」                │  2pt accent rule
│ ┃ 她说……                          │  body
│                                  │
│ ┌ 置顶记忆 ────────────────────┐  │  bg.subtle
│ │ 她怕黑，但不说。             │  │
│ └──────────────────────────────┘  │
└──────────────────────────────────┘
```

### 6.3 文案基调与视觉的映射（供 #29 的「系统腔 vs 拟人腔」）

| 内容 | 语气 | 视觉 |
|---|---|---|
| 角色对白 | 拟人腔，第一人称，短句 | `type.body`，`text.primary`，气泡 |
| 角色动作/旁白 | 拟人腔，括号或独立段 | `type.narrative`，`text.secondary`，全宽块 + 左线 |
| 主动留言 | 拟人腔，像便条/信 | `chat.note.proactive`，`type.body`，右上小圆点 |
| 记忆/日记 | 半拟人：角色的口吻，但可回顾 | Songti SC 日期 + 无衬线正文；白卡 |
| 系统提示/免责声明 | 系统腔，短、中性 | `badge.system`，`type.micro`，`text.secondary` |
| 付费/订阅/条款 | 系统腔，清楚、不抒情 | 系统背景 + `button.primary`；不用角色头像/来信卡 |

**边界**：付费、条款、删除、错误等系统内容，不要用角色的语气和视觉；角色语气只属于角色生成的内容。这既是信任问题，也是视觉层级问题。

### 6.4 #29 的验收清单

- [ ] Light/Dark 两套都过 4.5:1；正文尽量 7:1。
- [ ] 10 行以上中文长文在 iPhone 393pt 宽度下可读；行高 ≥26，段间距 ≥12。
- [ ] `Font.system(design: .serif)` 不再被用于中文正文；Songti SC 有 fallback。
- [ ] Dynamic Type 到 AX3 不截断、不重叠；气泡/卡片能长高。
- [ ] 无封面角色卡也能完整显示（头像/首字渐变）。
- [ ] 主动留言和普通角色气泡在 1 秒内可区分。
- [ ] 蓝瓶/红瓶不只靠颜色区分（文字/图标）。
- [ ] 深色模式不用纯黑 `#000` 做阅读底；用 `#101214` 一类近黑。
- [ ] Reduce Motion / Reduce Transparency 有 fallback。
- [ ] 系统栏/标签栏不覆盖品牌色大色块；品牌色在内容层。

---

## 7. 证据强度与未解问题

### 7.1 证据强度

| 结论 | 强度 | 依据 |
|---|---|---|
| 五家品牌色/图标 | 强 | 官方 1024 图标像素取色 |
| 五家商店截图的明暗/构图/字体气质 | 强 | 官方 App Store 截图 |
| 星野/Talkie 同源、黑金同语法 | 中 | 媒体报道 + 截图相似 |
| 猫箱/筑梦岛的所有权 | 中 | 媒体报道；商店 Seller 是法律主体 |
| 竞品没有公开设计系统 | 中 | 公开检索未发现；不能证明内部没有 |
| 中文产品聊天正文不用衬线 | 中强 | 截图观察；不能排除个别页面 |
| `design: .serif` 对中文回退无衬线 | 中 | 本机 CoreText 实测；iOS 需真机复核 |
| 各产品是否有浅色/深色模式 | 弱 | 只看官方素材，未实测 App |
| 具体字体名称/授权 | 弱 | 无公开规范，只有字形判断 |

### 7.2 未解问题

1. 星野、猫箱是否提供浅色主题？官方素材全是深色，但 App 内可能有跟随系统的浅色。
2. 筑梦岛是否有深色模式？官方素材全是浅色。
3. Talkie 当前是否仍在部分区域运营？美国区 App Store 无条目、官网不可达，但不能断言全球下架。
4. 猫箱的荧光黄在 App 内用到什么程度？目前只能确认它主导图标/商店，应用内以剧情画 + 深色浮层为主。
5. 五家是否真的没有内部 token 系统？没有公开证据，不能否定。
6. 星野的 P 形气泡尾、猫箱的彩色名条是否有专利/商标保护？视觉借鉴时应做「轻量变体」，不要逐像素复制。
7. 中文衬线在 iOS 目标版本上的实际表现：Songti SC 的字重、Dynamic Type、与 PingFang 的混排，需要 #29 的原型真机验证。

---

## 附录 A：主要来源

**官方商店/接口**

- 星野：<https://apps.apple.com/cn/app/id6463076337>；iTunes lookup `https://itunes.apple.com/lookup?id=6463076337&country=cn`
- 猫箱：<https://apps.apple.com/cn/app/id6475000292>；iTunes lookup `https://itunes.apple.com/lookup?id=6475000292&country=cn`
- 筑梦岛：<https://apps.apple.com/cn/app/id6465838500>；iTunes lookup `https://itunes.apple.com/lookup?id=6465838500&country=cn`
- Character.AI：<https://apps.apple.com/us/app/id1671705818>；iTunes lookup `https://itunes.apple.com/lookup?id=1671705818&country=us`
- Talkie：美国区 iTunes search 无官方条目；Google Play 列表镜像 <https://www.pocketapk.com/info/22469>

**官方网站**

- 星野：<https://www.xingyeai.com/>
- 猫箱：<https://maoxiangai.com/>
- 筑梦岛：<https://www.zhumengdao.com/>
- Character.AI：<https://character.ai/>
- Talkie：<https://talkie-ai.com/>（本次检索不可达）

**设计系统/规范**

- Apple HIG Color：<https://developer.apple.com/design/human-interface-guidelines/color>
- Apple HIG Dark Mode：<https://developer.apple.com/design/human-interface-guidelines/dark-mode>
- Apple HIG Typography：<https://developer.apple.com/design/human-interface-guidelines/typography>
- Carbon Design System color tokens：<https://carbondesignsystem.com/elements/color/tokens/>
- Design Tokens Community Group format（preview draft）：<https://www.designtokens.org/tr/drafts/format/>

**背景/所有权**

- 界面新闻：MiniMax 招股书与 Talkie/星野关系 <https://www.jiemian.com/article/13865072.html>
- 界面新闻：猫箱/字节相关 <https://www.jiemian.com/article/14742244.html>
- 新浪财经：筑梦岛融资与阅文背景 <https://finance.sina.com.cn/cj/2025-01-09/doc-ineekqsv7041384.shtml>
- 百度百科：筑梦岛（阅文潇湘书院孵化）<https://baike.baidu.com/item/%E7%AD%91%E6%A2%A6%E5%B2%9B/64664352>

---

## 附录 B：取色记录（官方图标，精确）

| 产品 | 主色聚类（占比） |
|---|---|
| 星野 | `#000000` 92.1%；`#F1D482` 6.2%；`#F7D985` 0.7% |
| 猫箱 | `#FFFF00` 54.3%；`#000000` 28.2%；`#FFFFFF` 15.3% |
| 筑梦岛 | `#6431C6` 27.9%；`#4816B6` 21.8%；`#5422BC` 20.2%；`#6C38CA` 18.4%；`#D5BDF7` 11.8% |
| Character.AI | `#000000` 93.6%；`#FFFFFF` 4.2% |
| Talkie | 无 1024 图标；商店截图金色近似 `#ECD491`、`#D9BD79`，黑色底 |

> 方法：1024×1024 图标转 sRGB，缩略到 200×200，用中位切分量化取前 5–6 个主色；UI 色值用官方截图区域取样，受营销叠层影响，未列入上表。
