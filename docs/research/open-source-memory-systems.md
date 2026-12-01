# 研究：开源记忆系统调研与可复用性

- 对应 issue：#14「研究：开源记忆系统调研与可复用性」（父地图：#1）
- 研究日期：2026-12-01（所有来源均在当日检索确认；许可证、版本与定价会变，采用前需复核）
- 分支：`research/open-memory-systems`（不合并）
- 评估基线：issue #8 已定三层记忆设计（本文只评估外部实现能否覆盖/借鉴，不重新论证该设计）
- 方法：一手来源优先——仓库 LICENSE / README、源码、官方文档、官方定价页、论文；第三方文章只用于发现线索，不作为许可证或架构事实的依据
- 证据标记：
  - **【一手】** 仓库 LICENSE、README、源码、官方文档、官方定价页、论文原文
  - **【推断】** 基于上述证据的判断，不是厂商声明
  - **【未验证】** 未做中文实测、未跑基准、或只能从二手信息推断

> 结论先行：**没有一家可以直接替换 blur 已定的三层记忆设计。** 7 个候选里，没有一家可直接替换；Zep Cloud 与 Cognee 作为依赖不建议；其余只值得借鉴算法或工程形态。Mem0 是最成熟的 OSS 记忆层，但它的 v3 方向（ADD-only）恰好与 blur 的 supersede 软删相反。

---

## 1. 短名单总览

### 1.1 总览表

| 系统 | 当前许可证（一手） | 集成形态 / Rust 可行性 | 覆盖 blur 的哪部分 | 中文 | 结论 |
|---|---|---|---|---|---|
| **MemGPT / Letta** | Apache-2.0（`letta-code`；旧 V1 server 已归档） | TypeScript Agent SDK + 自托管 App Server（HTTP/WS/OpenAI 兼容 API）；无 Rust SDK | 置顶层（根目录常驻）、后台浓缩、审计 | 无中文专用；可接 DeepSeek / zAI / MiniMax / Moonshot | **借鉴算法，不直接用** |
| **Zep / Graphiti** | Zep Cloud 专有；Zep CE 已停更（代码仍 Apache-2.0）；Graphiti Apache-2.0 | Graphiti 是 Python 框架 + 参考 REST/MCP（无鉴权、非生产）；无 Rust SDK；需图数据库 | 事件层、双时态失效、判重、混合检索 | 无中文专用；BM25 依赖图数据库分词器，需实测 | **Zep Cloud 不用；Graphiti 借鉴算法** |
| **Mem0** | Apache-2.0（OSS；Platform 专有） | Python / TS SDK + 自托管 Docker HTTP 服务；无 Rust SDK | 抽取、判重、检索（但 ADD-only） | **弱**：BM25/实体抽取硬编码英文 spaCy `en_core_web_sm` | **借鉴算法，不直接用** |
| **LangMem** | MIT | 纯 Python 库，无独立服务端；无 Rust SDK | 抽取/合并提示词、profiles vs collections、检索权重 | 无中文专用；取决于模型/embedding | **借鉴算法，不直接用** |
| **Cognee** | Apache-2.0（OSS；部分生产图存储需商业许可） | Python 平台 + **官方 Rust SDK/引擎 `cognee-rs`（0.1）** + REST | 图记忆、冲突复核、session → permanent 桥接 | 无中文专用；GLiNER demo 偏英文，LLM 抽取可选国产模型 | **不用（首发不引入）；借鉴 + 观察 Rust 引擎** |
| **Memobase** | Apache-2.0 | Python FastAPI + Postgres + Redis，REST；Python/Node/Go SDK；无 Rust SDK，但 HTTP 可接 | **最接近**：profile slot + 事件时间线 + 缓冲刷新 | **强**：`language: zh`，LLM/embedding 可走 OpenAI 兼容/国产 | **借鉴算法（可选 sidecar）** |
| **MemoryOS** | Apache-2.0（仓库）；PyPI `memoryos-pro` 元数据为 MIT/模板占位 | Python 库 + MCP + Docker；未发现独立生产 REST、无 Rust | **三层结构最接近**：STM/MTM/LPM + heat + 两阶段检索 | **强**：DeepSeek/Qwen/vLLM + BGE-M3/Qwen3 | **借鉴算法，不直接用** |
| **Supermemory**（§7 补充） | MIT（仓库 = SDK/插件/MCP/Web；**引擎本体闭源**，二进制/镜像分发） | 自托管二进制 HTTP API（:6767）+ TS/Python SDK；无 Rust SDK，HTTP 可接 | 用户画像（static/dynamic）、过期遗忘、矛盾处理 | **弱-待实测**：默认 embedding 为英文 bge-base-en-v1.5，可切 Ollama | **不用（首发）；概念借鉴 + MemoryBench 留档** |
| **TencentDB Agent Memory**（§7 补充） | MIT | Node 服务（MemoryCore HTTP :8420，SQLite+FTS5）+ TS/Python SDK；无 Rust SDK，sidecar 可接 | L0→L1→L2→L3 浓缩阶梯、BM25 优先混合检索、prompt 治理与生成溯源 | **强**：官方示例即 DeepSeek；中文文档；BM25 不依赖 embedding | **借鉴算法，不直接用** |

### 1.2 能力覆盖矩阵

`●` 覆盖 / `◐` 部分覆盖 / `○` 不覆盖。判断依据是官方文档与源码中的概念是否存在，不代表可直接替换。

| 系统 | 档案 / 置顶 | 事件日志 | 短期 / 摘要 | 写入判定 | 去重 / 合并 | 检索排序 | 中文 |
|---|---|---|---|---|---|---|---|
| Letta | ● MemFS 根目录 | ◐ 子目录文件 | ◐ conversations | ◐ agent 自主决定 | ◐ agent 改写 + dreaming | ○ 默认无向量索引 | ◐ 模型依赖 |
| Graphiti | ○ | ● EntityEdge | ○ | ● 每个 episode | ● duplicate / contradict + 失效 | ● BM25+向量+RRF/MMR | ◐ 需实测 |
| Mem0 | ○ | ● 向量记录 | ○ | ● 每次 add | ◐ hash + 提示词；ADD-only | ● 语义+BM25+实体（无近因） | ○ 英文 spaCy |
| LangMem | ● profiles | ● collections | ○ | ● hot path / background | ● insert/update/delete/consolidate | ◐ 语义+元数据 | ◐ 模型依赖 |
| Cognee | ◐ dataset | ● 图节点/边 | ◐ session cache | ● remember / improve | ● 冲突复核 + 图去重 | ● 图/向量/混合 | ◐ 需实测 |
| Memobase | ● profile slots | ● event timeline | ◐ buffer | ● 缓冲刷新 | ● slot 合并 + 重摘要 | ◐ profile+event 打包 | ● `zh` |
| MemoryOS | ● LPM | ● MTM | ● STM | ● FIFO / heat | ● 分段合并 + 热淘汰 | ◐ 段→页两阶段 | ● 国产模型/embedding |
| Supermemory（§7） | ● static/dynamic 画像 | ● memory 记录 | ◐ dynamic 近期段 | ● 自动抽取 + 过期遗忘 | ● 知识更新/矛盾处理 | ● 混合检索（RAG+记忆） | ◐ 默认英文 embedding |
| TencentDB Agent Memory（§7） | ● L3 核心画像 | ● L1 原子记忆 | ● L0 对话 / L2 场景 | ● 逐层抽取浓缩 | ● L1→L2→L3 浓缩 + prompt 治理 | ● BM25（FTS5）+ 可选 embedding 混合 | ● 中文文档 / DeepSeek 示例（coding 域） |

### 1.3 blur 已定设计（评估基线，摘要）

以下只作为对照尺，不重新讨论：

- **长期记忆双层**：`MemoryEvent` 日志（检索候选）+ `PinnedMemory`（每轮注入的浓缩层，拆用户手写区 + 系统整理区）。
- **写入判定**：确定式预过滤（约 40% 轮进入抽取）→ GLM-5.3-Flash 抽取六类（事实/偏好/事件/关系变化/承诺约定/更正 + 排除清单）→ 即时去重（top-3 相似 + 模型判 `new / duplicate / supersedes` 软删）；每轮异步；闲时合并作业浓缩进系统区；活跃事件上限 200/档案。
- **检索排序**：`score = 0.40 重要度 + 0.35 近因（30 天线性衰减）+ 0.25 关键词`，Top-8；MVP 不向量化；再评触发 = 活跃 >200 或「你不记得」纠正率高。
- **短期记忆**：窗口 20 条 + 滚动摘要 ≤500 字。
- **成本口径**：抽取约 5.5K 入 + 400 出 × 约 40% 轮，S6 摊销约 ¥0.006/轮。

---

## 2. 逐家评估

### 2.1 MemGPT / Letta

| 项 | 结论 |
|---|---|
| 许可证 | Apache-2.0：`letta-code` 仓库与 LICENSE 均为一手 Apache-2.0【一手】[letta-code](https://github.com/letta-ai/letta-code) |
| 项目现状 | 旧 `letta-ai/letta` 只剩历史源码；README 明确「current source lives in letta-ai/letta-code」，V1 API server 在 `archive` 分支【一手】[letta README](https://github.com/letta-ai/letta) |
| 集成形态 | TypeScript Agent SDK + 自托管 App Server（`letta server`）；App Server 有 HTTP/WS 与 OpenAI 兼容 API；无 Rust SDK【一手】[自托管文档](https://docs.letta.com/self-hosting/index.md) |
| 中文 | 无中文专用；模型提供方含 DeepSeek / zAI / MiniMax / Moonshot / OpenAI 兼容端点【一手】[Letta llms.txt](https://docs.letta.com/llms.txt) |
| 成本 | 自托管免费；但它是完整 agent harness，每轮有多次模型/工具调用，不是纯记忆层 |
| 结论 | **借鉴算法，不直接用** |

**它是什么。** MemGPT 论文提出「虚拟上下文管理」：把 LLM 上下文当 RAM，外部存储当磁盘，用 core memory（常驻上下文）、archival memory（向量检索）、recall memory（消息历史）三层管理长对话【论文】[MemGPT](https://arxiv.org/abs/2310.08560)。2026 年的 Letta 已经换了形态：当前源码在 `letta-code`，记忆是 **MemFS**——一个 git 版本化的 Markdown 记忆文件系统；根目录文件每轮进 system prompt，带 `MEMORY.md` 索引的子目录默认不进上下文、由 agent 按需读取；默认没有语义/向量索引，需要额外装 MemFS Search mod【一手】[MemFS 文档](https://docs.letta.com/letta-code/memfs)。

**写入与去重。** 没有 blur 那种确定式预过滤：agent 自己判断什么值得记，用工具或 `/remember` 写入；`/doctor` 审计放置位置、重复与 system prompt token 占用；更大的整理由 agent 拆分大文件、合并重复、重排目录。后台 **dreaming** 用子代理在「完成 N 个 step」或「上下文被压缩」后回顾最近对话、浓缩经验、更新记忆，可配置「先由 agent 复核再应用」【一手】[Memory 文档](https://docs.letta.com/agent-sdk/memory/index.md)。

**检索与 schema。** MemFS 默认靠文件搜索/读取，不保证语义召回；根目录 Markdown + YAML frontmatter，路径即记忆标签；每个 agent 一个 git 仓库，天然有版本、冲突解决和回滚【一手】[MemFS](https://docs.letta.com/letta-code/memfs)。

**对 blur 的覆盖。** 根目录常驻 ≈ `PinnedMemory`；子目录按需读取 ≈ `MemoryEvent` 的另一种形态；dreaming ≈ 闲时合并作业；git 版本 ≈ 系统整理区的「待确认、可撤销」。但它不覆盖 blur 的六类抽取、top-3 判重、0.40/0.35/0.25 打分和 200 条上限，也没有中文关键词方案。

**为什么不直接用。** 它不是记忆微服务，而是完整 agent harness：接入意味着让 blur 的对话循环跑在 Node/TypeScript App Server 上，还要接受它有宿主机 shell/文件系统权限【一手】[自托管文档](https://docs.letta.com/self-hosting/index.md)。对 Rust 服务端来说，这是替换运行时，不是引入一个记忆组件。

**可借鉴。**

1. **Dreaming 触发设计**：按 step 数或上下文压缩触发，后台子代理浓缩，可选「复核后再应用」——可直接映射到 blur 的闲时合并作业。
2. **MemFS 的「根目录常驻 / 子目录按需」**：比 blur 现在的置顶 + 事件两层更极端，但解释了为什么「每轮注入层」必须小、检索层必须可寻址。
3. **git 审计/回滚**：系统整理区的改动可以像 diff 一样展示、撤销；blur 已定「待确认、可撤销」，可以借鉴其版本化表达。
4. **`/doctor` 式自检**：定期检查重复、放置位置、注入 token 占用，适合做运营/调试面板。

---

### 2.2 Zep / Graphiti

| 项 | 结论 |
|---|---|
| 许可证 | Zep Cloud 专有；Zep Community Edition 已停更但代码仍 Apache-2.0；Graphiti Apache-2.0【一手】[Zep 官方博客](https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/) / [Graphiti LICENSE](https://github.com/getzep/graphiti/blob/main/LICENSE) |
| 项目现状 | 2025-04 起停止维护 Zep CE；`getzep/zep` 现在是 Zep Cloud 的示例/集成仓库；开源重心转到 Graphiti【一手】[zep README](https://github.com/getzep/zep) |
| 集成形态 | Graphiti 是 Python 框架；自带参考 REST/MCP server，但 README 明确「无鉴权、无授权、无 prompt injection 防护，不是生产部署」；无 Rust SDK【一手】[Graphiti README](https://github.com/getzep/graphiti) |
| 自托管 | Graphiti 可自托管，但必须自带图数据库（Neo4j / FalkorDB / Neptune / Relate）与 LLM/embedder；Zep Cloud 只有 Cloud / BYOK / BYOC（企业）【一手】[Graphiti README](https://github.com/getzep/graphiti) / [Zep 定价](https://www.getzep.com/pricing/) |
| 中文 | 无中文专用；默认 OpenAI LLM/embedding，可用 OpenAI 兼容端点接 DeepSeek，可用 OpenAI 兼容 embedder 接国产 embedding；BM25 依赖图数据库全文索引，中文需实测【推断】 |
| 成本 | Graphiti 每次 `add_episode` 至少经历实体抽取、节点解析、边抽取、边解析、节点属性/摘要、社区更新等多轮 LLM 调用；Zep Cloud Flex $125/月起，按 episode 350 字节/credit 计费【一手】[Zep 定价](https://www.getzep.com/pricing/) |
| 结论 | **Zep Cloud 不用；Graphiti 借鉴算法** |

**Zep Cloud 与 Graphiti 的区别。** 这是本 ticket 最容易混淆的点：Zep 是商业托管产品，Graphiti 是它开源的时序知识图谱框架；Zep CE 在 2025-04 被官方停止维护，现有仓库保留 Apache-2.0 代码但不再更新。Zep 官方博客的原话是「stop maintaining and releasing Zep Community Edition」，开源重心转向 Graphiti【一手】[官方博客](https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/)。所以「Zep 开源自托管」在 2026 年已经不成立；要么 Zep Cloud/BYOC，要么直接用 Graphiti 自己搭。

**写入机制。** Graphiti 以 episode 为输入（一条消息、一段文本或结构化 JSON），每个 episode 走：抽取实体 → 解析/去重节点 → 抽取关系边 → 解析/去重边 → 抽取节点属性与摘要 → 可选更新社区【一手】[graphiti.py](https://github.com/getzep/graphiti/blob/main/graphiti_core/graphiti.py)。它不是「先判断值不值得写」，而是「进来的都写进图」，成本和延迟由 ingestion 承担。

**去重与失效（最值得借鉴的部分）。** 边的解析由 LLM 判两类：

- `duplicate_facts`：只从已有事实里选，语义相同才判重；
- `contradicted_facts`：只有新事实明确让旧事实不成立时才判矛盾；提示词明确禁止「因为更新、日期更近、同一实体又出现」就判矛盾，也要求区分「同一关系的职位变化」与「不同日期的两次跑步」【一手】[dedupe_edges.py](https://github.com/getzep/graphiti/blob/main/graphiti_core/prompts/dedupe_edges.py)。

被判定矛盾的旧边不是删除，而是写入双时态字段：`valid_at`（事实何时开始为真）、`invalid_at`（事实何时不再为真）、`expired_at`（系统何时把它标记失效，事务时间）、`reference_time`（来源 episode 的时间）；边还保留 `fact`、`fact_embedding`、`episodes` 溯源【一手】[edges.py](https://github.com/getzep/graphiti/blob/main/graphiti_core/edges.py)。这比 blur 现在的 `status=superseded` 多了一层「事件时间 vs 记录时间」的区分。

**检索。** 边/节点/社区各自支持 BM25 + 向量余弦，融合方式有 RRF、MMR、cross-encoder；还支持以某个节点为中心、按图距离重排【一手】[搜索文档](https://help.getzep.com/graphiti/graphiti/searching) / [search_config_recipes.py](https://github.com/getzep/graphiti/blob/main/graphiti_core/search/search_config_recipes.py)。RRF 的好处是不用把 BM25 和余弦的原始分数量纲硬拼在一起；MMR 则用于降低结果冗余。

**中文。** Graphiti 没有中文专用处理：默认 LLM/embedding 是 OpenAI；README 明确说可以用 OpenAI 兼容端点接 DeepSeek 等，但「结构化输出在较小模型/部分兼容提供方上可能不可靠」，这会影响实体/关系抽取和判重【一手】[Graphiti README](https://github.com/getzep/graphiti)。BM25 走图数据库全文索引，默认 analyzer 是否适合中文取决于后端（Neo4j 可配 CJK analyzer，FalkorDB/Neptune 各不相同），本 ticket 未做中文实测【未验证】。语义检索则取决于 embedder 选型，可接 BGE-M3/Qwen 一类国产 embedding。

**成本。** Graphiti 的图构建是「多轮 LLM + 图数据库」：典型路径至少经历 5 个 LLM 阶段（实体抽取、节点解析、边抽取、边解析、节点属性/摘要），节点多时社区更新还会按节点并发调用，具体次数取决于节点/边数量与是否更新社区；对 blur 这种每轮都可能写入的聊天产品，成本会显著高于「0.4 次抽取/轮」的 baseline【推断】。Zep Cloud 的 Flex 计划 $125/月起，15,000 episodes/月、平均 700 字节就是 2 credits/episode，约 30k credits，仍在 $125 档；对独立开发者不友好，且数据在境外 SaaS【一手】[Zep 定价](https://www.getzep.com/pricing/)。

**对 blur 的覆盖。** 覆盖事件层、判重/失效、混合检索；不覆盖置顶层和短期窗口。

**可借鉴。**

1. **双时态字段**：给 `MemoryEvent` 增加 `validFrom` / `validUntil` / `recordedAt`（或 `invalidAt`），把「事情发生的时间」与「系统记录/失效的时间」分开。对「下周三生日」「以后叫我小周」这类承诺/关系变化尤其重要。
2. **重复 vs 矛盾的判重提示词**：blur 的 top-3 判重可以直接采用 Graphiti 的约束（只有明确不能同时为真才 supersede；数字/日期/限定词不同不算重复；不要因为更新就判矛盾），能显著降低误软删。
3. **软失效而非删除**：`superseded` 保留历史，同时记录失效时间；与 blur 已定方向一致，只是字段更完整。
4. **RRF/MMR**：如果 blur 未来加向量检索，不要用「语义分 + BM25 分」直接相加；先各自排名再 RRF，或加 MMR 降冗余。
5. **参考服务的鉴权警告**：Graphiti 的 REST server 明确无鉴权，不能直接暴露；如果自建 sidecar，必须自己补租户隔离与鉴权。

---

### 2.3 Mem0

| 项 | 结论 |
|---|---|
| 许可证 | Apache-2.0（OSS）；LICENSE 自 2023 创建起即 Apache-2.0，2024-07-30 重新添加后未变；Platform 是专有服务【一手】[LICENSE](https://github.com/mem0ai/mem0/blob/main/LICENSE) / [LICENSE 提交历史](https://github.com/mem0ai/mem0/commits/main/LICENSE) |
| 项目现状 | 2026-04 起 OSS 算法改为 v3：单次 ADD-only 抽取；graph memory 从 OSS 移除、变为 Platform 功能【一手】[v3 迁移文档](https://docs.mem0.ai/migration/oss-v2-to-v3) |
| 集成形态 | Python / TypeScript SDK；自托管 Docker 服务（dashboard、per-user API key、请求审计、Postgres+pgvector 默认）；HTTP API；无 Rust SDK【一手】[OSS 概览](https://docs.mem0.ai/open-source/overview) |
| 中文 | **弱**：BM25 词形还原与实体抽取硬编码 spaCy `en_core_web_sm`；中文实体/BM25 基本不可用，只能退回语义检索【一手】[spacy_models.py](https://github.com/mem0ai/mem0/blob/main/mem0/utils/spacy_models.py) |
| 成本 | 每次 `add()` 一次 LLM 抽取 + embedding；比图系统便宜，但仍高于 blur 的 0.4 次/轮；自托管免费 |
| 结论 | **借鉴算法，不直接用** |

**先纠正一个前提。** 任务提示「Mem0 曾改许可证」。核验结果：`LICENSE` 文件是 Apache-2.0，提交历史只有三次（2023-06 创建、2024-07-12 embedchain 改名、2024-07-30 重新添加 Apache-2.0）；2023 与 2024 两个版本的 LICENSE 文本都是 Apache-2.0，此后没有许可证变更；PyPI `mem0ai` 的 license expression 也是 Apache-2.0，npm `mem0ai` 是 Apache-2.0【一手】[LICENSE 提交历史](https://github.com/mem0ai/mem0/commits/main/LICENSE)。**未发现 OSS 改许可证的一手证据。** 容易混淆的是两件事：Mem0 Platform 是专有托管服务；2026 版把 graph memory、Dream、用户画像等能力划到 Platform，OSS 只剩向量记忆。这是功能边界变化，不是 OSS 许可证变更。

**v3 写入机制（与 blur 最关键的差异）。** 旧版是「抽取 → 与已有记忆比对 → ADD/UPDATE/DELETE/NOOP」；v3 改成：

1. 先用 query embedding 检索 top-10 相关旧记忆，作为抽取提示词的判重上下文；
2. **单次 LLM 调用，ADD-only**：只产出新记忆，不再 UPDATE/DELETE；
3. 批量 embedding；
4. **MD5 精确 hash 去重**（同一批次 + 已有记忆）；
5. 批量写入向量库；
6. 实体抽取，写入 `{collection}_entities` 辅助集合，供检索时实体匹配加权。

`add()` 只返回 `ADD`，不再返回 `UPDATE`/`DELETE`【一手】[v3 迁移文档](https://docs.mem0.ai/migration/oss-v2-to-v3)；源码中的阶段顺序与 hash 去重可在 [main.py](https://github.com/mem0ai/mem0/blob/main/mem0/memory/main.py) 看到。抽取提示词要求把相对时间锚定到 observation date（「last week」→ 具体日期），支持 `linked_memory_ids` 把相关记忆串起来，并明确「拿不准就抽取」【一手】[prompts.py](https://github.com/mem0ai/mem0/blob/main/mem0/configs/prompts.py)。

**这正好是 blur 的反面教材。** ADD-only 意味着「用户三个月前在 A 公司」和「今天在 B 公司」会同时存在；而检索排序又没有近因/有效性项。Mem0 社区 issue #4956 详细记录了这个问题：v3 的 `score_and_rank` 仍是 `semantic + BM25 + entity_boost`，没有 recency/validity 项，时间敏感的 mutable facts 会返回旧值；issue 讨论中有人提过软失效/双时态等修复方案，但截至 2026-12-01 issue 仍 open，主线 `scoring.py` 仍无 recency/validity 项【一手】[issue #4956](https://github.com/mem0ai/mem0/issues/4956) / [scoring.py](https://github.com/mem0ai/mem0/blob/main/mem0/utils/scoring.py)。blur 已定的 `supersedes` 软删 + 近因权重，方向是对的；不要为了「简单」退回 ADD-only。

**检索。** 语义向量是候选集，BM25 与实体匹配只做加权，不扩召回；`score = (semantic + bm25 + entity_boost) / max_possible`，阈值先卡语义分，再融合；可选 rerank，默认关闭【一手】[scoring.py](https://github.com/mem0ai/mem0/blob/main/mem0/utils/scoring.py)。BM25 的词形还原依赖 spaCy；实体抽取也是 spaCy。**中文场景下这两路信号会失效**，只剩语义检索。

**schema。** 向量库 payload 主要有 `data`、`hash`、`text_lemmatized`、`created_at`、`updated_at`、`user_id`/`agent_id`/`run_id`、`attributed_to` 等；本地 SQLite 历史表记录 `id`、`memory_id`、`old_memory`、`new_memory`、`event`、`created_at`、`updated_at`、`is_deleted`、`actor_id`、`role`，用于审计【一手】[storage.py](https://github.com/mem0ai/mem0/blob/main/mem0/memory/storage.py)。没有图数据库（OSS 已移除），有向量库 + 历史库。

**中文。** README 推荐用 Qwen 600M / gte-Qwen2 一类 embedding 做语义检索，但这只解决向量侧；BM25 的 lemmatization 和 entity extraction 仍是英文模型 `en_core_web_sm`，且代码里是硬编码加载【一手】[spacy_models.py](https://github.com/mem0ai/mem0/blob/main/mem0/utils/spacy_models.py)。如果 blur 用 Mem0，中文要么只开语义、要么自己替换 spaCy 管线（成本高、上游不一定接受）。

**成本。** 每次 `add()` 一次 LLM + 一次批量 embedding；如果像多数聊天应用那样每轮都 add，约 1 次/轮，是 blur 0.4 次/轮的 2.5 倍；再加向量库与历史库。Mem0 论文声称相对 full-context 降低 91% p95 延迟、节省 90%+ token，但这是相对「把全部历史塞进上下文」，不是相对 blur 的确定式打分【论文】[Mem0](https://arxiv.org/abs/2504.19413)。

**对 blur 的覆盖。** 覆盖抽取、判重、检索；不覆盖置顶层、短期窗口、中文关键词。

**可借鉴。**

1. **抽取提示词里的时间锚定**：把「下周三」「上周」解析成绝对日期，再写入 `summary`/结构化字段；blur 的六类抽取（尤其承诺约定、事件）应加这一条。
2. **`linked_memory_ids`**：除了 duplicate/supersedes，还可以把「相关但不等价」的事件串起来，帮助「关系变化」叙事；blur 可加 `relatedEventIds`。
3. **hash 精确去重前置**：在调用模型判重之前先做内容 hash，省一次模型判断；对模板化短句尤其有效。
4. **「已有记忆作为判重上下文」**：blur 现在是 top-3，可考虑扩到 top-10（只用于判重，不注入最终上下文），降低重复写入。
5. **多信号融合的教训**：语义 + BM25 + 实体加权可以借鉴，但必须补近因/有效性项，且中文不能直接用英文 spaCy。

**不要借鉴。** ADD-only、`when in doubt, extract`、英文 spaCy 管线、把 graph memory 放到 Platform 的产品边界。

---

### 2.4 LangMem（LangChain）

| 项 | 结论 |
|---|---|
| 许可证 | MIT【一手】[LICENSE](https://github.com/langchain-ai/langmem/blob/main/LICENSE) |
| 集成形态 | 纯 Python 库：core API 可接任意存储，stateful 层接 LangGraph `BaseStore`；无独立服务端；无 Rust SDK【一手】[README](https://github.com/langchain-ai/langmem) |
| 维护 | 活跃（最近提交 2026-11-16）【一手】[仓库](https://github.com/langchain-ai/langmem) |
| 中文 | 无中文专用；模型/embedding 由 LangChain 配置决定，可接 OpenAI 兼容端点 |
| 成本 | 一次 memory manager 调用/抽取；无额外基础设施；但 Python/LangGraph 耦合 |
| 结论 | **借鉴算法，不直接用** |

**它是什么。** LangMem 把长期记忆拆成三类：semantic（事实/偏好）、episodic（过去经历/对话摘要）、procedural（系统提示/行为规则）；存储形态分 **profiles**（单文档、按 schema 更新当前状态）与 **collections**（多条记录、按需检索）【一手】[概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)。这几乎是 blur「PinnedMemory = profile、MemoryEvent = collection」的另一种说法。

**写入与合并。** 核心是 `create_memory_manager`：输入对话 + 当前记忆，提示模型输出「新增/更新/删除/合并」操作；`enable_inserts` / `enable_updates` / `enable_deletes` 控制允许的操作。支持 hot path（对话中由 agent 主动写）与 background（对话后反思抽取）两种形成时机；background 不增加用户可感知延迟，hot path 则立即生效但增加延迟【一手】[概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)。这跟 blur「每轮异步抽取 + 闲时合并」是同一族设计，只是 blur 用确定式预过滤把成本压到 40%。

**检索。** 存储层用 LangGraph `BaseStore`：直接按 key、语义搜索、元数据过滤。概念指南明确说：**相关性不只是语义相似度，还应结合重要度（importance）与强度（strength，最近/频繁使用）**【一手】[概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)。这句话可以直接作为 blur 打分公式的外部佐证：blur 的 0.40 重要度 + 0.35 近因 + 0.25 关键词，是 importance + recency 的确定式近似；未来可把「访问频率」作为 strength 加进去。

**schema。** 没有强制 schema：`BaseStore` 的 namespace/key/value（JSON）+ 可选 embedding index；profiles 用 Pydantic schema 约束单文档，collections 存多条记录。适合「自己定义 schema」，但也意味着存储/检索/迁移都要自己负责。

**中文。** 没有中文专用；提示词是英文模板，可改；embedding 取决于 LangGraph store 配置。没有服务端，Rust 只能重写提示词或跑 Python sidecar。

**成本。** 一次 memory manager 调用产生一批操作；比图系统轻，但每次调用仍是一次完整 LLM 请求。没有额外基础设施；适合作为「提示词/操作 schema 的参考实现」，不适合作为 blur 的运行时依赖。

**可借鉴。**

1. **profiles vs collections**：这是对 blur 双层设计最清晰的术语化。置顶层用 profile（单文档、可手改、按 schema 更新），事件层用 collection（多条、可检索、可失效）。
2. **hot path vs background**：blur 的「每轮异步抽取」是 hot path 的异步化；「闲时合并」是 background。可以借用这套语言向用户解释「为什么有些记忆立刻生效、有些要等」。
3. **memory manager 操作集**：`insert / update / delete / consolidate` 比 blur 的 `new / duplicate / supersedes` 更完整；blur 可把「合并」显式建模为一种操作，而不是只由后台作业隐式完成。
4. **importance + strength 的检索观**：给 blur 的 `score` 增加一个可选的 `accessCount`/`lastAccessedAt` 强度项（见第 4 节）。
5. **prompt optimizer**：用反馈优化系统提示（procedural memory）。blur 首发角色档案不可变，暂不需要；但「防 AI 味」规则未来可能用到。

---

### 2.5 Cognee

| 项 | 结论 |
|---|---|
| 许可证 | Apache-2.0（OSS）；README 明确 Postgres 图存储目前是 demo，生产版为商业许可产品【一手】[LICENSE](https://github.com/topoteretes/cognee/blob/main/LICENSE) / [README](https://github.com/topoteretes/cognee) |
| 集成形态 | Python 平台 + REST API + Docker；另有**官方 Rust SDK/引擎** `cognee-rs`（Apache-2.0，`cognee-lib = "0.1"`，嵌入式 SQLite/Ladybug/LanceDB）【一手】[cognee-rs](https://github.com/topoteretes/cognee-rs) |
| 维护 | 主仓库活跃（2026-12-01）；Rust 引擎 0.1，仍在早期 |
| 中文 | 无中文专用；本地 GLiNER demo 偏英文，LLM 抽取可接 DeepSeek/GLM；embedding 可用 ONNX/Ollama/OpenAI 兼容 |
| 成本 | 图抽取 + improve 多轮 LLM；Rust 引擎降低基础设施但不降低模型成本 |
| 结论 | **不用（首发不引入）；借鉴 + 观察 Rust 引擎** |

**它是什么。** Cognee 把记忆做成「关系库 + 向量库 + 图库」三件套：关系库存文档/分块/来源，向量库存 embedding，图库存实体与关系；`remember` 是永久记忆入口，`recall` 检索，`improve` 做图增强，`forget` 删除【一手】[架构文档](https://docs.cognee.ai/core-concepts/architecture)。它更像「文档/企业知识记忆平台」，不是为聊天产品的小记忆层设计的。

**写入机制。** `remember` 有两种模式：

- **permanent**：摄入 → 分块 → 实体/关系抽取 → embedding → 默认再跑一次 `improve`；
- **session**：先写 session cache（SQLite 默认，可 Redis），快速返回；`self_improvement=True` 时后台启动 `improve`，把 session 内容桥接进永久图【一手】[remember 文档](https://docs.cognee.ai/core-concepts/main-operations/remember)。

`improve` 固定九阶段：feedback weights → persist session Q&A → persist agent traces → extract session context → distill sessions → update user preferences → build truth subspace → **review conflicts** → global context index。其中 session distillation 用 curator/writer 两段式：curator 提出持久 lesson，writer 对照已有 lesson/图实体做接受/拒绝；冲突复核会把分歧事实标成 `current / superseded / conflicting`，并生成 `FactConflict` 节点【一手】[improve 文档](https://docs.cognee.ai/core-concepts/main-operations/improve)。这套「冲突状态」比 blur 的 `superseded` 更细，值得借鉴。

**Rust 集成。** 这是 7 家里唯一有官方 Rust SDK/引擎的：`cognee-rs` 提供 `cognee-lib` crate、`cognee-cli`、JS/TS/Python/C/Java 绑定，默认嵌入式 SQLite + Ladybug 图库 + LanceDB，LLM 走 OpenAI 兼容端点（可设 `LLM_ENDPOINT`/`OPENAI_URL`）【一手】[cognee-rs README](https://github.com/topoteretes/cognee-rs)。但 README 也说明：高层 `remember()/recall()` **不是自包含的**，要先手工装配 `ComponentManager`（storage/database/graph/vector/embedding/llm）；版本 0.1，目标是对齐 Python SDK 90%+ 正确率，跨进程图写入锁不在范围内。对 blur 来说，它是「未来可 spike 的原生 Rust 候选」，不是首发依赖。

**中文。** 没有中文专用；本地 GLiNER 是无 LLM 的 demo 抽取器，默认模型/标签偏英文；如果接 GLM/DeepSeek 做 LLM 抽取，中文能力取决于模型。embedding 可用 ONNX/Ollama/OpenAI 兼容，能接 BGE-M3 一类国产模型。本 ticket 未做中文实测【未验证】。

**成本。** 图抽取 + improve 的多阶段 LLM 调用，比 Mem0/Memobase 重；Rust 引擎用嵌入式图库降低了运维，但不减少 token。Cognee 的 BEAM 自报 100K 0.79 / 10M 0.67，属于厂商自评，未独立复现【一手/未验证】[README](https://github.com/topoteretes/cognee)。

**对 blur 的覆盖。** 覆盖长期事件/图记忆、冲突复核、session 桥接；不覆盖置顶层、短期窗口、中文关键词。

**可借鉴。**

1. **session → permanent 的异步桥接**：先写快速缓存，再后台 `improve` 进永久图；blur 的短期窗口/摘要与长期事件之间也可以有显式「桥接作业」，而不是只靠抽取。
2. **冲突复核状态**：`current / superseded / conflicting` 三态。blur 只有 `superseded`；如果两条 active 事件互相矛盾但无法判定谁新，可加 `conflicting` 状态，等下一次对话/用户确认。
3. **curator/writer 两段式蒸馏**：先提案、再对照已有记忆接受/拒绝；可用于 blur 的闲时合并作业，降低「模型直接改写系统区」的风险。
4. **自定义 graph model / ontology**：blur 的六类是固定 ontology；未来若要扩展类型，可参考 Cognee 的 Pydantic/JSON schema 方式。
5. **feedback weights**：把「这条记忆是否帮助了回答」反馈到检索权重；blur 已有「你不记得」纠正信号，可作为再评触发。

**为什么首发不用。** 图数据库/三库架构对 200 条活跃事件是过度设计；Rust 引擎 0.1 还需手工装配；Postgres 图存储生产版要商业许可；中文未验证。把它放在「观察名单」，等 blur 的向量/图检索触发条件真的发生再评估。

---

### 2.6 Memobase

| 项 | 结论 |
|---|---|
| 许可证 | Apache-2.0【一手】[LICENSE](https://github.com/memodb-io/memobase/blob/main/LICENSE) |
| 集成形态 | Python FastAPI + Postgres + Redis，Docker；REST API；Python/Node/Go SDK；无 Rust SDK，但 HTTP 可接【一手】[README](https://github.com/memodb-io/memobase) |
| 维护 | 最近提交 2026-01-11；README 头条已转向同团队的 Acontext；维护活跃度是风险【一手】[仓库](https://github.com/memodb-io/memobase) |
| 中文 | **强**：`language: zh` 可选；`llm_base_url` 任意 OpenAI 兼容；embedding 支持 OpenAI 兼容/Jina/Ollama【一手】[配置文档](https://docs.memobase.io/features/customization/full) |
| 成本 | 每个用户一个 buffer，1024 token 或 1 小时空闲触发 flush；一次 flush 固定 3 次 LLM 调用（官方称从 3–10 次降到 3 次，token 成本降 40–50%）【一手】[README](https://github.com/memodb-io/memobase) |
| 结论 | **借鉴算法（可选 sidecar）** |

**它是什么。** Memobase 是「以用户 profile 为中心」的记忆系统，不是通用 RAG：每个用户有结构化的 profile slots（topic / sub_topic / content）和一条事件时间线；事件包含摘要、语义标签、profile delta、创建时间；`context()` API 把 profile + 最近事件按 token 预算打包成可直接插入 prompt 的字符串【一手】[profile 文档](https://docs.memobase.io/features/profile/profile) / [event 文档](https://docs.memobase.io/features/event/event)。

**写入时机（最值得借鉴）。** 它不在 hot path 每轮调用模型：每个用户有一个 **buffer zone**，默认 `max_chat_blob_buffer_token_size: 1024`、`buffer_flush_interval: 3600` 秒；buffer 满了或空闲超时，异步 flush 整段，也可在会话关闭时手动 `flush()`。处理完的原始 blob 默认删除，只保留提取出的 profile/event（可配置持久化）【一手】[README](https://github.com/memodb-io/memobase) / [配置文档](https://docs.memobase.io/features/customization/full)。这跟 blur 的「每轮异步 + 40% 预过滤」是两条不同的成本控制路线：Memobase 用缓冲把调用摊薄，blur 用预过滤把无效轮拦掉。两者可以叠加在「合并作业」上。

**去重/合并。** profile slot 不是追加日志，而是按 topic 更新当前值；单个 slot 超过 `max_pre_profile_token_size`（默认 512 token）会触发重新摘要；一个 topic 的 sub_topic 超过 `max_profile_subtopics`（默认 15）会触发重新组织。事件则是 append-only 的时间线，带 profile delta 方便回溯「这次事件改了哪些 slot」【一手】[配置文档](https://docs.memobase.io/features/customization/full) / [event 文档](https://docs.memobase.io/features/event/event)。这套「slot 合并 + 事件追加」正好对应 blur 的「系统整理区 + MemoryEvent 日志」。

**检索。** `context(max_token_size, prefer_topics)` 按预算打包 profile 与最近事件；事件检索用 embedding（可关闭），官方称 0.36 版本后 context 检索约 500–1000ms，取决于 embedding API【一手】[README](https://github.com/memodb-io/memobase)。它不是按 query 打分 Top-K 的通用检索，而是「把最重要的用户状态 + 最近事件装进 prompt」；对陪伴类产品很贴合。

**schema。** Postgres 表包括 `users`、`general_blobs`、`buffer_zones`、`user_profiles`、`user_events`、`user_event_gists`、`user_statuses` 等；profile 以 topic/sub_topic/content 存储，事件带 summary/tags/profile delta/时间戳；Redis 做 buffer/缓存【一手】[database.py](https://github.com/memodb-io/memobase/blob/main/src/server/api/memobase_server/models/database.py)。数据库模型与 blur 的档案/置顶/事件三层高度同构。

**中文。** 这是 7 家里中文配置最直接的一家：`language` 可选 `en` / `zh`，提示词语言可切；`llm_base_url` 可指向任意 OpenAI 兼容服务（GLM/DeepSeek/豆包等）；embedding 支持 OpenAI 兼容、Jina、Ollama，能接 BGE-M3/Qwen3 一类模型【一手】[配置文档](https://docs.memobase.io/features/customization/full) / [server readme](https://github.com/memodb-io/memobase/blob/main/src/server/readme.md)。README 还提供了 `profile_for_companion` 示例配置，包含 companion_preferences、interaction_history、personalization 等 slot，几乎可以直接改成 blur 的系统整理区模板【一手】[companion config](https://github.com/memodb-io/memobase/blob/main/src/server/api/example_config/profile_for_companion/config.yaml)。

**成本。** 固定 3 次 LLM/次 flush；按 1024 token buffer、每 5–8 轮 flush 一次估算，约 0.4–0.6 次/轮，与 blur 的 0.4 次/轮同量级甚至更低；但多了 Postgres + Redis 两个有状态服务【推断】。对独立开发自费来说，LLM 成本友好，运维成本是主要代价。

**风险。** 最近提交 2026-01-11，README 已把注意力引向同团队的 Acontext；如果直接引入，需要接受「可能不再修 bug」的风险。它是 Python 服务，Rust 只能走 HTTP；没有 Rust SDK。

**对 blur 的覆盖。** 覆盖置顶/画像、事件时间线、缓冲刷新；不覆盖 blur 的六类抽取、top-3 判重、0.40/0.35/0.25 打分。

**可借鉴。**

1. **profile slot schema**：`topic / sub_topic / content` 可直接用于 `PinnedMemory.systemSection` 的结构化存储与 UI 展示；用户手写区保持自由文本，系统整理区按 slot 组织。
2. **缓冲刷新阈值**：1024 token / 1 小时空闲，适合 blur 的闲时合并作业；不必每轮都跑合并。
3. **slot 重摘要/重组织触发**：单 slot >512 token、单 topic >15 sub_topic 时重写；对应 blur 置顶的 2000 字上限与「超软上限提示」。
4. **事件 = 摘要 + 标签 + profile delta + 时间**：blur 的 `MemoryEvent` 可加 `profileDelta` / `tags`，让 UI 能解释「这次记住了什么、改了哪个槽位」。
5. **`context()` 的预算打包**：`max_token_size` + `prefer_topics` 的思路，可用于 blur 的注入组装（置顶优先、事件 Top-8、预算不足按优先级丢弃）。
6. **`language: zh` + OpenAI 兼容配置**：这是大陆渠道最现实的接入形态，可直接作为 blur 的部署参考。
7. **隐私默认**：处理完的原始 blob 默认删除；blur 应明确原始消息保留策略。

**结论。** 这是 7 家里最接近 blur 形态的参考实现；如果首发一定要引入一个 sidecar，Memobase 是第一候选。但考虑到维护停滞、Python 服务与 blur 已有设计，建议**只借鉴算法，不直接引入**。

---

### 2.7 MemoryOS（BAI-LAB）

| 项 | 结论 |
|---|---|
| 许可证 | 仓库 Apache-2.0；PyPI `memoryos-pro` 元数据是 MIT + 模板占位（作者 `Your Name`、homepage 指向 pypa/sampleproject），与仓库不一致【一手】[LICENSE](https://github.com/BAI-LAB/MemoryOS/blob/main/LICENSE) / [PyPI](https://pypi.org/project/memoryos-pro/) |
| 项目现状 | 研究型 Python 库 + MCP + Docker/Playground；最近提交 2026-07-07；无生产 REST 服务、无 Rust SDK【一手】[README](https://github.com/BAI-LAB/MemoryOS) |
| 中文 | **强**：支持 DeepSeek/Qwen/vLLM；embedding 支持 BGE-M3、Qwen3、all-MiniLM-L6-v2；中文 README【一手】[README](https://github.com/BAI-LAB/MemoryOS) |
| 成本 | 论文报告 4.9 次 LLM 调用/响应（A-Mem 13 次），检索 token 3,874（MemGPT 16,977）；仍远高于 blur 的 0.4 次/轮【论文】[MemoryOS](https://arxiv.org/abs/2506.06326) |
| 结论 | **借鉴算法，不直接用** |

**它是什么。** MemoryOS 用操作系统内存管理类比，把记忆分三层：**STM**（短期，对话页 `{Q,R,T}` + 对话链 meta，FIFO，容量 7）、**MTM**（中期，按主题分段的页，段内页相似度 > 0.6 合并，段容量 200）、**LPM**（长期 persona：用户 profile + 用户知识库 + agent persona/traits，用户 KB/agent traits 各 100 条 FIFO）【论文】[MemoryOS](https://arxiv.org/abs/2506.06326)。

**写入/更新机制（最值得借鉴）。** STM 满了按 FIFO 把最旧页移到 MTM；MTM 用「段-页」结构，段的合并分数是 `cos(段向量, 页向量) + Jaccard(段关键词, 页关键词)`，阈值 0.6。段的 **heat** 定义为：

```
Heat = α · N_visit + β · L_interaction + γ · R_recency
R_recency = exp(-Δt / μ)
```

其中 `N_visit` 是段被检索次数，`L_interaction` 是段内对话页数，`R_recency` 是距上次访问的时间衰减；论文取 α=β=γ=1、τ=5（heat 超过 5 才把段迁到 LPM），MTM 满时淘汰 heat 最低的段【论文】[MemoryOS](https://arxiv.org/abs/2506.06326)。源码里 `HEAT_ALPHA/BETA/GAMMA = 1`、`RECENCY_TAU_HOURS = 24`，与论文的 μ=1e7 秒（约 115 天）不一致——这是研究代码的实现漂移，采用时要注意【一手】[mid_term.py](https://github.com/BAI-LAB/MemoryOS/blob/main/memoryos-pypi/mid_term.py)。

**检索。** STM 全取；MTM 先按匹配分选 top-5 段，再在段内选 top-k 页（论文 LoCoMo 用 k=10）；LPM 的 user KB / agent traits 各取语义 top-10；最后拼 prompt【论文】[MemoryOS](https://arxiv.org/abs/2506.06326)。这是「粗排段 → 精排页」的两阶段检索，和 blur 的「事件 Top-8」相比，多了一层主题聚合。

**效果与成本。** 论文在 LoCoMo 上相对 baseline 平均提升 49.11% F1 / 46.18% BLEU-1；每响应 4.9 次 LLM 调用、3,874 token，优于 A-Mem 的 13 次和 MemGPT 的 16,977 token（均为论文自报，未独立复现）【论文】[MemoryOS](https://arxiv.org/abs/2506.06326)。

**中文。** 支持 DeepSeek/Qwen/vLLM，embedding 明确支持 BGE-M3 与 Qwen3，README 有中文版；是 7 家里中文工程最完整的一家【一手】[README](https://github.com/BAI-LAB/MemoryOS)。

**风险。** 研究代码：PyPI `memoryos-pro` 的元数据仍是模板（MIT、`Your Name`、pypa/sampleproject），与仓库 Apache-2.0 不一致；PyPI 上 `memoryos` 这个包名属于另一个项目（MemTensor/MemOS），`pip install memoryos` 会装错；未发现独立生产 REST 服务，只有 MCP/Playground/Docker；无 Rust SDK【一手】[PyPI memoryos-pro](https://pypi.org/project/memoryos-pro/) / [PyPI memoryos](https://pypi.org/project/MemoryOS/)。生产引入前必须核实包归属与许可证。

**对 blur 的覆盖。** 三层结构、写入/淘汰、两阶段检索都覆盖；不覆盖 blur 的六类抽取、top-3 判重、置顶手写/系统分区。

**可借鉴。**

1. **heat 公式**：blur 现在只有重要度 + 近因 + 关键词；heat 增加「被检索次数」与「交互长度」，可作为**归档淘汰**的排序依据（低 heat × 最旧），也可作为检索的轻微加权项。对 200 条上限的「淘汰谁」比单纯低分+最旧更合理。
2. **两阶段检索**：事件超过 200 后，先按主题/段粗排，再在段内精排；比全量 200 条打分更省 token、更少噪声。
3. **LPM 的 100 条 FIFO**：低重要度长期知识用 FIFO 控制规模；blur 的 200 活跃事件上限 + `archived` 可借鉴其「容量 + 淘汰」组合。
4. **STM 对话链 meta**：用 LLM 判断新页是否与上一段连续，不连续就重置链；blur 的滚动摘要可以加「话题边界」判断，避免跨话题摘要糊在一起。
5. **recency 衰减形式**：论文用指数衰减、代码用 24h 时间常数；blur 用 30 天线性衰减。两者都可，但建议用真实对话数据对比「线性 vs 指数」对 Top-8 的影响。

**结论。** 概念上最贴近 blur 的三层设计，但研究代码/打包/许可证元数据问题使其不适合直接依赖；借鉴 heat 与两阶段检索即可。

### 2.8 未单列的观察对象

短名单控制在 7 家，以下项目与 blur 有交集但未逐家展开，仅作观察：

- **MemTensor/MemOS**：Apache-2.0，TypeScript/Python，主打「记忆 OS / MemCube」与服务化调度，中文团队，README 明确支持 DeepSeek harness【一手】[MemOS](https://github.com/MemTensor/MemOS)。它和 Cognee/Memobase 的服务化形态重叠，且超出本次 7 家上限；如果未来要把记忆做成独立服务，值得单开 ticket。
- **MemoryBank**：MIT，论文 AAAI 2024，用 Ebbinghaus 遗忘曲线 + 用户画像做长期记忆；是 blur 近因衰减的另一个参考，但代码停在 2023，研究型【一手】[MemoryBank](https://github.com/zhongwanjun/MemoryBank-SiliconFriend)。
- **A-MEM**：MIT，Zettelkasten 式笔记网络，强调记忆之间的链接与演化；与 blur 的 200 条轻量日志方向不同，未展开【一手】[A-MEM](https://github.com/agiresearch/A-mem)。

这些只作观察，不改变上面的结论。

---

## 3. 横向对比

### 3.1 写入判定与抽取时机

| 系统 | 何时写 | 谁决定 | 预过滤 | 抽取粒度 |
|---|---|---|---|---|
| blur（基线） | 每轮异步 | 确定式预过滤 + GLM-5.3-Flash | 约 40% 轮 | 六类结构化事件 |
| Letta | agent 认为值得时 / dreaming | agent 自主 | 无 | 自由文本记忆文件 |
| Graphiti | 每个 episode | ingestion pipeline | 无 | 实体 + 关系边 |
| Mem0 | 每次 `add()` | 调用方 | 无 | 事实句（ADD-only） |
| LangMem | hot path 或 background | 开发者配置 | 无 | manager 决定的操作集 |
| Cognee | `remember` / session + improve | 调用方 + 后台 | 无 | 图节点/边 + lesson |
| Memobase | buffer 满 1024 tok 或空闲 1h | 服务端 | 缓冲 | profile slot + 事件 |
| MemoryOS | 每轮进 STM；FIFO/heat 迁移 | 服务端 | 无 | 对话页 + 段摘要 + persona |

**观察。** 只有 blur 和 Memobase 在写入前做了成本门控（前者预过滤，后者缓冲）。Graphiti/Cognee/MemoryOS 都是「每轮/每 episode 多调用」，对独立开发自费不友好；Mem0 是单调用但每轮都写，且 ADD-only。

### 3.2 去重 / 合并 / 浓缩

| 系统 | 判重 | 矛盾/更正 | 合并/浓缩 | 历史保留 |
|---|---|---|---|---|
| blur（基线） | top-3 相似 + 模型判 duplicate | `supersedes` 软删 | 闲时合并进置顶系统区 | 保留 superseded |
| Letta | agent 自行整理 + `/doctor` | agent 改写 | dreaming 子代理 | git 历史 |
| Graphiti | LLM duplicate_facts | LLM contradicted_facts + 边失效 | 节点/边摘要、社区 | `valid_at`/`invalid_at`/`expired_at` |
| Mem0 | top-10 上下文 + MD5 hash | 无（ADD-only） | 无 | 历史表 + `is_deleted` |
| LangMem | manager 的 insert/update/delete | update/delete 操作 | consolidate 操作 | 取决于 store |
| Cognee | 图去重 + 冲突复核 | `current/superseded/conflicting` | session distillation + 图增强 | 图 + 来源 |
| Memobase | slot 覆盖 + 事件追加 | slot 重写 | slot 重摘要/重组织 | 事件时间线 |
| MemoryOS | 段相似度 + Jaccard 合并 | 无显式更正 | 段摘要 + LPM 更新 | 段/页 + heat 淘汰 |

**观察。** Graphiti 的「重复 vs 矛盾」二分、Memobase 的「slot 合并 + 事件追加」、Cognee 的「冲突三态」是三种不同粒度的答案。blur 目前是「事件级 new/duplicate/supersedes」；可以补「冲突三态」和「slot 级合并」，但不必引入图。

### 3.3 检索排序

| 系统 | 召回 | 排序信号 | 近因 | 中文关键词 |
|---|---|---|---|---|
| blur（基线） | 活跃事件全量 | 0.40 重要度 + 0.35 近因 + 0.25 关键词 | 30 天线性 | 子串/分词重叠 |
| Letta | 文件搜索/读取 | 无默认语义索引 | 无 | 文件搜索 |
| Graphiti | BM25 + 向量 + 图遍历 | RRF / MMR / cross-encoder / 图距离 | 有效区间过滤 | 图数据库 analyzer，需实测 |
| Mem0 | 向量 top-k | 语义 + BM25 + 实体加权 | **无** | 英文 spaCy；中文弱 |
| LangMem | 语义 + 元数据 | 相似度 + 重要度 + 强度（文档建议） | 强度含频率/最近使用 | 模型/embedding 依赖 |
| Cognee | 图/向量/混合 | 自动路由 + 图完成 | 冲突状态/时间 | 模型/embedding 依赖 |
| Memobase | profile + 最近事件 | 预算打包 + prefer_topics | 事件时间线 | `zh` + 国产 embedding |
| MemoryOS | 段 top-5 → 页 top-k | 相似度 + 关键词；heat 用于淘汰 | 指数衰减（代码 24h） | BGE-M3/Qwen3 |

**观察。** blur 的「重要度 + 近因 + 关键词」在 7 家里是少数显式把近因放进排序的；Mem0 完全没有近因（issue #4956 的根因），Graphiti 用有效区间而不是近因权重，MemoryOS 的 heat 含近因但主要用于淘汰。blur 的方向是合理的；可补「访问频率」与「事件时间」两项。

### 3.4 存储 schema 关键字段

| 系统 | 主要实体 | 关键字段 |
|---|---|---|
| Letta | MemFS 文件 | Markdown + YAML frontmatter；路径=标签；根目录常驻、子目录按 `MEMORY.md` 索引按需读取；git 版本 |
| Graphiti | Entity / EntityEdge / Episode / Community | `fact`、`fact_embedding`、`episodes`、`valid_at`、`invalid_at`、`expired_at`、`reference_time` |
| Mem0 | 向量记录 + 历史表 + 实体集合 | `data`、`hash`、`text_lemmatized`、`created_at`、`updated_at`、`user_id`/`agent_id`/`run_id`；历史表 `old_memory`/`new_memory`/`event`/`is_deleted` |
| LangMem | BaseStore namespace/key/value | JSON value + 可选 embedding index；profiles 用 schema 约束单文档；collections 多条记录 |
| Cognee | 关系库 + 向量库 + 图库 | dataset/document/chunk/provenance；DataPoint/entity/edge；`FactConflict` + `current/superseded/conflicting`；node set |
| Memobase | Postgres 表 + Redis buffer | `users`、`general_blobs`、`buffer_zones`、`user_profiles`、`user_events`、`user_event_gists`、`user_statuses`；profile `topic/sub_topic/content` |
| MemoryOS | STM/MTM/LPM JSON | STM 页 `{Q,R,T}` + chain meta；MTM 段 `pages/summary/keywords/N_visit/L_interaction/H_segment/last_visit_time`；LPM profile/KB/traits（100 FIFO） |

### 3.5 许可证与集成形态

| 系统 | OSS 许可证 | 托管服务 | Rust 原生 | HTTP 服务 | Python 库 |
|---|---|---|---|---|---|
| Letta | Apache-2.0 | Letta Cloud（商业托管） | 无 | App Server（HTTP/WS/OpenAI 兼容） | 旧 V1 server（归档） |
| Zep / Graphiti | Graphiti Apache-2.0；Zep CE Apache-2.0 但停更 | Zep Cloud（专有，$125/月起） | 无 | Graphiti 参考 REST（无鉴权） | Graphiti core |
| Mem0 | Apache-2.0 | Mem0 Platform（专有） | 无 | 自托管 Docker HTTP | 有 |
| LangMem | MIT | LangGraph Platform（可选托管） | 无 | 无 | 有 |
| Cognee | Apache-2.0 | Cognee Cloud（商业托管） | **有（0.1）** | REST + Docker | 有 |
| Memobase | Apache-2.0 | Memobase Cloud（免费层） | 无 | FastAPI REST | 有 |
| MemoryOS | Apache-2.0（仓库） | Playground/平台 | 无 | 未发现独立生产 REST（MCP） | 有 |

**Rust 结论。** 只有 Cognee 有官方 Rust SDK/引擎；其余要么是 Python 库，要么是 Python/Node 服务。对 blur 的 Rust 服务端，现实选项是：

1. **自己实现算法**（推荐）：blur 已定设计足够具体，借鉴提示词/字段即可；
2. **Python/Node sidecar**：Memobase（HTTP）、Mem0（HTTP）最顺；Graphiti 要自己补鉴权/租户；Letta 是整套运行时，不建议；
3. **原生 Rust spike**：`cognee-rs` 唯一，但 0.1，适合观察，不适合首发。

### 3.6 大陆渠道 / 第三方 API only / 数据合规

- **自托管 OSS + 国产 LLM API**：Memobase、Mem0、Graphiti、Cognee、MemoryOS、LangMem 都能把数据留在自己服务器，只把对话内容发给已备案的国产模型 API；这是符合「第三方 API only」的形态。真正的差别是中文检索质量与调用成本。
- **托管服务**：Zep Cloud、Mem0 Platform、Letta Cloud、Cognee Cloud 都会让数据离开自己的服务器；其中 Zep 只有 Cloud/BYOK/BYOC（企业），Mem0 的 on-prem 是 Custom 合同，Letta/Cognee 的 Cloud 也不适合大陆首发直接依赖。**首发不建议用托管记忆服务。**
- **OpenAI 硬绑定**：逐家核验后，没有一家是「只能 OpenAI」：Mem0 支持 DeepSeek/MiniMax/OpenAI 兼容；Graphiti 支持 DeepSeek/OpenAI 兼容；Letta 支持 DeepSeek/zAI/MiniMax/Moonshot；Cognee 支持 OpenAI 兼容/本地；LangMem 走 LangChain 配置；Memobase/MemoryOS 支持国产模型。真正的风险是**结构化输出/工具调用在国产模型上的可靠性**，以及**中文 embedding/BM25 的选型**，不是许可证或硬绑定。
- **数据最小化**：Memobase 默认处理完即删原始 blob；Mem0 历史表保留 old/new memory；Graphiti/Cognee 保留 episode/来源。blur 需要明确「原始消息保留多久、记忆溯源保留到什么粒度」。

### 3.7 成本影响（相对 blur）

| 系统 | 模型调用量（相对 blur 0.4 次/轮） | 额外基础设施 | 判断 |
|---|---|---|---|
| blur（基线） | 1× | 无向量库（MVP） | — |
| Memobase | 约 0.4–0.6×（3 次/flush，5–8 轮一次） | Postgres + Redis | LLM 成本友好，运维 +2 服务 |
| Mem0 | 约 2.5×（1 次/add + embedding） | 向量库 + 历史库 | 中等；中文 BM25 不可用 |
| LangMem | 约 1×（1 次/manager） | 无（库） | 低；但 Python |
| MemoryOS | 约 12×（4.9 次/响应） | FAISS/Chroma + embedding | 高 |
| Graphiti | ≥12×（每次 episode 多轮） | 图数据库 + embedding | 很高 |
| Cognee | ≥10×（图抽取 + improve） | 图/向量/关系库或嵌入式 | 很高；Rust 引擎只省运维 |
| Zep Cloud | 不适用（托管） | 无 | $125/月起，不适合独立开发 |

> 说明：调用量是架构级估算，不是实测账单；具体取决于消息长度、抽取提示词、模型价格与重试。blur 的 ¥0.006/轮是 issue #7 已定口径。

---

## 4. 结论建议

### 4.1 逐家结论

| 系统 | 结论 | 一句话理由 |
|---|---|---|
| **MemGPT / Letta** | **借鉴算法，不直接用** | dreaming + MemFS 根目录/按需 + git 审计值得抄；但它是完整 agent harness，V1 服务已归档，接入等于换运行时。 |
| **Zep / Graphiti** | **Zep Cloud 不用；Graphiti 借鉴算法** | Zep CE 停更、Cloud 专有且 $125/月起；Graphiti 的双时态边 + duplicate/contradict 提示词是 7 家里最值得抄的判重设计。 |
| **Mem0** | **借鉴算法，不直接用** | 工程最成熟、Apache-2.0、可自托管；但 v3 ADD-only 与 blur 的 supersede 相反，中文 BM25/实体硬编码英文，检索无近因。 |
| **LangMem** | **借鉴算法，不直接用** | profiles vs collections、hot/background、importance+strength 与 blur 高度同构；但纯 Python 库，无服务端。 |
| **Cognee** | **不用（首发不引入）；借鉴 + 观察 Rust 引擎** | 图记忆/冲突复核/session 桥接很强，但太重、Rust SDK 0.1、Postgres 图生产版需商业许可。 |
| **Memobase** | **借鉴算法（可选 sidecar）** | 最接近 blur 的 profile+event+缓冲刷新形态，支持 `zh` 与国产 API；但维护停滞、Python 服务。 |
| **MemoryOS** | **借鉴算法，不直接用** | 三层 + heat + 两阶段检索最贴近 blur；但研究代码、打包/许可证元数据混乱、无生产服务。 |
| **Supermemory**（§7 补充） | **不用（首发）；概念借鉴** | 引擎闭源二进制、默认英文 embedding，无法适配六类/supersede/中文确定式打分；static/dynamic 画像分层与临时事实过期是概念佐证，MemoryBench 留档评估体系。 |
| **TencentDB Agent Memory**（§7 补充） | **借鉴算法，不直接用** | MIT + 中文文档 + 官方示例即 DeepSeek + BM25 默认可用，9 家里合规形态最正；但面向 agent 团队（Skill/Wiki/CodeGraph/ACL 皆域外）、Node sidecar；Chat Memory 的 L0→L3 阶梯、prompt 版本治理与生成溯源值得抄。 |

**「直接用」：无。** 这不是说这些系统不好，而是 blur 的需求太窄：三层结构已定、成本口径已定、中文关键词已定、Rust 服务端已定。9 家（含 2026-12-01 补充的 Supermemory 与 TencentDB Agent Memory，详见 §7）里没有一家同时满足「Rust 友好 + 中文优先 + 每轮成本 ≤ blur + 可直接嵌入」。最接近的 Memobase 也差在维护与 Python 服务；Cognee 差在重与 0.1；Supermemory 差在引擎闭源；TencentDB Agent Memory 差在域不符与 Node sidecar。

### 4.2 对 blur 可借鉴的具体算法点（按优先级）

#### P0：不改三层结构，直接补字段/提示词

1. **MemoryEvent 增加双时态字段**（来源：Graphiti）
   - 增加 `validFrom`（事实何时开始为真）、`validUntil`（何时不再为真，可空）、`recordedAt`（系统何时记录）、`invalidAt`（系统何时标记失效，可空）。
   - 与现有 `createdAt` 区分：`createdAt` 是记录时间，`validFrom/validUntil` 是事件时间。对「下周三生日」「以后叫我小周」「我改喝挂耳了」这类承诺/关系/更正尤其必要。
   - 成本：schema 迁移 + 抽取提示词多输出两个字段；低。

2. **重写 top-3 判重提示词**（来源：Graphiti）
   - 明确二分：`duplicate`（语义相同，可忽略）vs `supersedes`（新事实明确让旧事实不成立）。
   - 约束：数字/日期/限定词不同不算 duplicate；只有明确不能同时为真才 supersede；不要因为「更新、日期更近、同一实体又出现」就判矛盾；同一关系的职位变化算矛盾，不同日期的两次事件不算。
   - 输出连续 idx + 两个列表，减少模型混淆。
   - 成本：纯提示词改动；低，收益高（减少误软删）。

3. **抽取提示词加时间锚定**（来源：Mem0）
   - 输入 observation date + current date；把「下周三」「上周」「最近」解析成绝对日期再写入 `summary`，不要把相对时间原样存。
   - 对承诺约定/事件两类必做；避免半年后「下周三」失效。
   - 成本：提示词 + 一个日期字段；低。

4. **hash 精确去重前置**（来源：Mem0）
   - 在调用模型判重前，对 `summary` 做规范化（去空白/标点）后 hash；命中已有 active/superseded 事件则跳过。
   - 成本：一次内存/索引查询；低。

5. **PinnedMemory 系统区改成 slot 结构**（来源：Memobase）
   - 内部用 `topic / sub_topic / content` 存系统整理区，UI 仍可渲染成一段文本；用户手写区保持自由文本。
   - 触发规则：单 slot > 512 字重摘要；单 topic > 15 sub_topic 重组织；总字符超 2000 时按「最近编辑优先」截断并提示。
   - 成本：存储 + 合并作业改造；中。

#### P1：增强淘汰/检索，不改主流程

6. **加访问频率/强度项**（来源：MemoryOS heat + LangMem strength）
   - `MemoryEvent` 增加 `accessCount`、`lastAccessedAt`；合并作业/归档淘汰时用 `heat = w1·importance + w2·recency + w3·accessCount` 选受害者，而不是「低分 × 最旧」。
   - 检索分是否加这项先做 A/B：`score = 0.40 importance + 0.30 recency + 0.20 keyword + 0.10 access`（示例，不是定论）。
   - 成本：字段 + 打分；低-中。

7. **闲时合并作业加「提案-复核」两段式**（来源：Letta dreaming / Cognee curator-writer）
   - 合并作业先产出「拟写入系统区的 diff」，再由一次轻量模型/规则对照现有 slot 复核，最后标记「待确认」；用户可撤销。
   - 成本：合并作业多一次小调用；只在闲时，可接受。

8. **冲突三态**（来源：Cognee）
   - 在 `active / superseded / archived` 之外，增加 `conflicting`：两条 active 事件互相矛盾但无法判定谁新/谁对时，标记冲突并降低注入优先级，等下一次对话或用户确认。
   - 成本：状态机 + UI；中。可先只在后台标记，不阻塞对话。

9. **事件超过 200 后的两阶段检索**（来源：MemoryOS）
   - 先按主题/实体把事件聚成段（可用关键词/实体重叠，不必向量），段内再按 blur 公式取 Top-k；避免全量 200 条打分和注入噪声。
   - 触发条件：活跃事件 >200 或 Top-8 命中率下降；与 blur 已定的「再评触发」一致。
   - 成本：中；可作为向量化之前的过渡。

10. **PinnedMemory 系统区 git 式版本/回滚**（来源：Letta MemFS）
    - 每次合并作业写系统区时记录 diff（旧值/新值/来源事件/时间），UI 可查看与一键撤销；不必真上 git，一个 `PinChange` 表即可。
    - 成本：一张表 + UI；中。

#### P2：未来加向量/图时再考虑

11. **RRF/MMR 融合**（来源：Graphiti）：如果加向量检索，先各自排名再 RRF，不要原始分相加；MMR 降冗余。
12. **中文 embedding 选型**（来源：Memobase/MemoryOS/Mem0 README）：BGE-M3 / Qwen3-Embedding 一类；不要用 Mem0 的英文 spaCy 管线。
13. **图/双时态关系**（来源：Graphiti）：如果「关系变化」变成高频需求，再考虑把事件图化；MVP 不需要。

### 4.3 不建议借鉴

- **Mem0 的 ADD-only + 「拿不准就抽取」**：与 blur 的 200 条上限、supersede 软删、成本口径都冲突；issue #4956 已经证明 mutable facts 会返回旧值。
- **Graphiti / Cognee 的图数据库架构**：对 200 条活跃事件是过度设计；多轮 LLM + 图库运维成本高。
- **Letta 作为依赖**：完整 agent harness，不是记忆微服务；V1 API server 已归档。
- **每轮多调用的管线**（Graphiti/Cognee/MemoryOS）：会把 blur 的 ¥0.006/轮推高一个数量级。
- **Mem0 的英文 spaCy BM25/实体**：中文场景直接失效。
- **Zep Cloud**：专有、境外 SaaS、$125/月起，不符合大陆首发与独立开发自费约束。

### 4.4 建议的验证实验（低成本）

在决定是否引入任何借鉴项之前，用真实中文对话做一次小实验：

1. **检索**：抽 100–200 条中文用户消息 + 对应 MemoryEvent，构造查询；比较
   - A：blur 现公式 `0.40/0.35/0.25`；
   - B：A + `accessCount` 项；
   - C：A + BGE-M3/Qwen embedding 向量召回 + RRF；
   - D：A + 中文分词/子串关键词（现方案）vs CJK BM25。
   指标：Recall@8、MRR、注入 token 数。
2. **抽取/判重**：用 GLM-5.3-Flash / DeepSeek 各跑 100 轮，标注六类抽取的 precision/recall，以及 `new/duplicate/supersedes` 三分类准确率；重点看「更正」和「承诺」。
3. **成本**：记录每次抽取的输入/输出 token、重试次数，校准 ¥0.006/轮的口径。
4. **中文 BM25 专项**：如果考虑 Mem0/Graphiti，先用 50 条中文查询验证其 BM25/实体信号是否真的工作；不要假设「支持 OpenAI 兼容」等于「支持中文检索」。

---

## 5. 风险与未验证

- **中文检索未实测**：本文对 Graphiti/Mem0/Cognee 的中文判断基于源码与配置（如 Mem0 硬编码 `en_core_web_sm`），没有跑中文 benchmark；采用前必须用真实数据验证。
- **厂商 benchmark 自报**：Zep 的 DMR 94.8 / LongMemEval 最高 +18.5%、Mem0 的 91% p95 降低 / 90% token 节省、MemoryOS 的 49.11% F1，均为厂商/论文自报，未独立复现；不要直接外推到 blur 的短对话、强人设场景。
- **许可证会变**：本文以 2026-12-01 的 LICENSE/仓库状态为准；采用前复核。Mem0 的「曾改许可证」说法未找到 OSS 一手证据，已在本节纠正；如果读者指的是 Platform 条款或子项目，请以对应仓库为准。
- **维护风险**：Memobase 最近提交 2026-01-11，README 已导向 Acontext；MemoryOS 是研究代码，PyPI 包元数据与仓库许可证不一致；Cognee Rust 引擎 0.1；Zep CE 已停更。任何一个都不适合作为首发关键依赖。
- **云定价会变**：Zep $125/月、Mem0 Custom 等以官方页面为准；本文只用于判断量级。
- **结构化输出可靠性**：国产模型对 JSON schema / tool calling 的支持差异较大；Graphiti/Cognee 这类依赖结构化输出的系统，在 GLM/DeepSeek 上需要实测，不能假设与 OpenAI 一致。
- **数据合规**：自托管 OSS 只解决「数据存在哪」；对话内容仍会发给国产模型 API，需按产品既有合规口径处理。托管服务（Zep Cloud/Mem0 Platform/Letta Cloud/Cognee Cloud）不建议用于大陆首发。

---

## 6. 主要来源

**Letta / MemGPT**
- https://github.com/letta-ai/letta
- https://github.com/letta-ai/letta-code
- https://docs.letta.com/self-hosting/index.md
- https://docs.letta.com/agent-sdk/memory/index.md
- https://docs.letta.com/letta-code/memfs
- https://docs.letta.com/llms.txt
- https://arxiv.org/abs/2310.08560

**Zep / Graphiti**
- https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
- https://github.com/getzep/zep
- https://github.com/getzep/graphiti
- https://github.com/getzep/graphiti/blob/main/graphiti_core/edges.py
- https://github.com/getzep/graphiti/blob/main/graphiti_core/prompts/dedupe_edges.py
- https://github.com/getzep/graphiti/blob/main/graphiti_core/search/search_config_recipes.py
- https://help.getzep.com/graphiti/graphiti/searching
- https://www.getzep.com/pricing/
- https://arxiv.org/abs/2501.13956

**Mem0**
- https://github.com/mem0ai/mem0
- https://github.com/mem0ai/mem0/blob/main/LICENSE
- https://github.com/mem0ai/mem0/commits/main/LICENSE
- https://docs.mem0.ai/migration/oss-v2-to-v3
- https://docs.mem0.ai/open-source/overview
- https://github.com/mem0ai/mem0/blob/main/mem0/memory/main.py
- https://github.com/mem0ai/mem0/blob/main/mem0/utils/scoring.py
- https://github.com/mem0ai/mem0/blob/main/mem0/utils/spacy_models.py
- https://github.com/mem0ai/mem0/blob/main/mem0/configs/prompts.py
- https://github.com/mem0ai/mem0/issues/4956
- https://arxiv.org/abs/2504.19413
- https://mem0.ai/pricing

**LangMem**
- https://github.com/langchain-ai/langmem
- https://github.com/langchain-ai/langmem/blob/main/LICENSE
- https://langchain-ai.github.io/langmem/concepts/conceptual_guide/

**Cognee**
- https://github.com/topoteretes/cognee
- https://github.com/topoteretes/cognee/blob/main/LICENSE
- https://docs.cognee.ai/core-concepts/architecture
- https://docs.cognee.ai/core-concepts/main-operations/remember
- https://docs.cognee.ai/core-concepts/main-operations/improve
- https://github.com/topoteretes/cognee-rs

**Memobase**
- https://github.com/memodb-io/memobase
- https://github.com/memodb-io/memobase/blob/main/LICENSE
- https://docs.memobase.io/features/profile/profile
- https://docs.memobase.io/features/event/event
- https://docs.memobase.io/features/customization/full
- https://github.com/memodb-io/memobase/blob/main/src/server/readme.md
- https://github.com/memodb-io/memobase/blob/main/src/server/api/example_config/profile_for_companion/config.yaml
- https://github.com/memodb-io/memobase/blob/main/src/server/api/memobase_server/models/database.py

**MemoryOS**
- https://github.com/BAI-LAB/MemoryOS
- https://github.com/BAI-LAB/MemoryOS/blob/main/LICENSE
- https://arxiv.org/abs/2506.06326
- https://arxiv.org/html/2506.06326v1
- https://github.com/BAI-LAB/MemoryOS/blob/main/memoryos-pypi/mid_term.py
- https://github.com/BAI-LAB/MemoryOS/blob/main/memoryos-pypi/retriever.py
- https://pypi.org/project/memoryos-pro/
- https://pypi.org/project/MemoryOS/

---

## 7. 补充评估（2026-12-01）：Supermemory 与 TencentDB Agent Memory

应本人要求追加评估两家（均为 31k+ stars 的当红项目，前 7 家评估时未入短名单）。结论不变：**「直接用」仍然为零**；TencentDB Agent Memory 的 Chat Memory 带来 3 个高价值借鉴点，Supermemory 主要是概念佐证与评测工具留档。

### 7.1 Supermemory

| 项 | 结论 |
|---|---|
| 许可证 | MIT（仓库）【一手】[LICENSE](https://github.com/supermemoryai/supermemory/blob/main/LICENSE)。**但仓库只含 SDK / 插件 / MCP / Web / 文档；记忆引擎本体不在源码树内**，以预编译二进制 / Docker 镜像分发，Docker 文档明示「不需要 clone server 源码」，且有 local vs. Enterprise 分档【一手】[README](https://github.com/supermemoryai/supermemory) |
| 集成形态 | 自托管二进制起 HTTP API（`localhost:6767`），TS/Python SDK；无 Rust SDK，HTTP 可接 |
| 模型 | 抽取 LLM 走任意 OpenAI 兼容端点（国产可接）；**embedding 默认英文 `Xenova/bge-base-en-v1.5`**，可切 OpenAI/Gemini/Ollama【一手】[README](https://github.com/supermemoryai/supermemory) |
| 维护 | 极活跃（2026-12-01 有提交），约 31.9k stars【一手】[仓库](https://github.com/supermemoryai/supermemory) |
| 结论 | **不用（首发）；概念借鉴 + MemoryBench 留档** |

**它是什么。** 托管优先的记忆与上下文引擎：从对话抽取事实、跟踪知识更新与矛盾、自动遗忘过期信息；为每个用户维护 **static（稳定事实）/ dynamic（近期动态）两段式画像**（一次调用约 50ms）；混合检索把 RAG 文档与记忆合并返回；`containerTag` 做多租户隔离。自报 LongMemEval / LoCoMo / ConvoMem 三榜第一（95% Recall@15、仅注入约 720 token）【一手】[README](https://github.com/supermemoryai/supermemory)。

**为什么不直接用。** 引擎闭源是硬伤：无法适配 blur 的六类事件、supersede 软删、0.40/0.35/0.25 确定式打分与 profileId 分区语义，也无法审计其判重/遗忘逻辑；默认英文 embedding 对中文需另配 Ollama（如 BGE-M3）且效果未证实；把商业产品的核心记忆能力押在一个闭源二进制上，独立开发不可控。

**可借鉴（概念层，无源码可抄）。**

1. **static / dynamic 画像分层**：与 #8「置顶系统区 + 事件日志」同构，又一次独立印证；「stable facts + recent activity」的组装口径可用于规格措辞。
2. **临时事实过期（expiry）**：「明天有考试」一类时效事实过期后自动失效。#8 目前只有近因衰减 + 200 上限，没有显式 TTL；建议并入 §4.2-P0-1 的双时态设计——抽取时识别时效性事实并写 `validUntil`。
3. **containerTag ≈ profileId 分区**：多租户隔离口径与 #8 的档案分区一致，再一佐证。
4. **MemoryBench**（独立仓库 [supermemoryai/memorybench](https://github.com/supermemoryai/memorybench)）：开源记忆系统评测 harness（LongMemEval / LoCoMo / ConvoMem，可横向对比 Mem0 / Zep 等）。迷雾区「防 AI 味的评估体系」成形时可借其框架与任务分类；中文场景需自建数据集。

### 7.2 TencentDB Agent Memory（MemoryCore）

| 项 | 结论 |
|---|---|
| 许可证 | MIT（LICENSE 正文确认；GitHub API 因非标准抬头显示 NOASSERTION）【一手】[LICENSE](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/LICENSE) |
| 集成形态 | Node ≥22.16 服务：MemoryCore HTTP Gateway :8420（SQLite + 本地文件，除 LLM API 无外部依赖）+ MemoryHub 面板 + Proxy；TS/Python SDK；无 Rust SDK，HTTP sidecar 可接【一手】[MemoryCore README_CN](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/MemoryCore/README_CN.md) |
| 模型 | OpenAI 兼容协议（`openai` / `anthropic`）；**官方 .env 示例即 DeepSeek**（`api.deepseek.com/v1`、`deepseek-chat`）【一手】[.env.example](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/deploy/global-images/.env.example) |
| 检索 | 关键词 BM25（SQLite FTS5）+ 可选 embedding 混合；**无 Embedding Provider 时默认纯 BM25**；FTS5 缺失时关键词静默返回空、降级为仅 embedding，`/health` 暴露 `stores.ftsAvailable` 自检【一手】[MemoryCore README_CN](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/MemoryCore/README_CN.md) |
| 维护 | 极活跃（2026-12-01 有提交），约 31.3k stars；中文文档一等公民【一手】[仓库](https://github.com/TencentCloud/TencentDB-Agent-Memory) |
| 结论 | **借鉴算法，不直接用** |

**它是什么。** 面向 **agent 团队**的记忆中台：四类资产 = Chat Memory、Skill、Wiki、CodeGraph，外加团队/权限/版本治理与 Proxy 零代码接入。对 blur 相关的只有 Chat Memory：**L0 对话 → L1 原子记忆 → L2 场景记忆 → L3 核心画像** 的逐层浓缩；每层 prompt 可 CRUD、按 `Agent > Team > Instance > 系统内置` 优先级绑定，自定义 prompt 只能调整关注点和归纳策略、不能改固定输出协议；每条 L1/L2/L3 记录生成所用的 prompt ID/版本/来源/内容 hash 与输入输出引用（**生成溯源**），可按 Memory ID 精确定位生成日志【一手】[MemoryCore README_CN](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/MemoryCore/README_CN.md)。

**为什么不直接用。** Skill / Wiki / CodeGraph / 团队 ACL 全是 coding-agent 域概念，与陪伴 RP 无关；Node sidecar 与 blur 的 Rust 单体不符；内置抽取 prompt 面向 coding 场景（`MEMORY_PROMPT_MODE=code`），陪伴域终要重写；SQLite + FTS5 单节点形态对消费级多档案是 demo 级。

**可借鉴。** 9 家里合规形态最正的一家：MIT + 中文文档 + 备案国产模型直配 + BM25 默认可用。

1. **L2「场景记忆」中间层**：#8 的浓缩是「事件 → 系统区」两级；腾讯在事件与画像之间插了主题/场景级聚合层。这与 §4.2-P1-9「两阶段检索粗排段」是同一思路的工业实现：活跃事件多起来后先聚场景再注入，而不是直接压进置顶。规格写两阶段检索时可对照其 L2 的归纳 prompt 结构。
2. **记忆 prompt 的版本治理**：每层 prompt 可在线 CRUD、按作用域优先级绑定、固定输出协议不可变。blur 运营期调抽取/合并 prompt 必然频繁，「prompt 即配置、带版本、作用域可覆盖、不动输出协议」可直接进规格（与服务端价格表可配置化同类）。
3. **生成溯源**：每条记忆记录 prompt ID/版本/hash + 输入输出引用。这是排查「你不记得」纠正与抽取质量回归的基础设施，对接迷雾区「防 AI 味的评估体系」。
4. **BM25-first + 能力自检**：embedding 可选、能力缺失不静默降级（`/health` 暴露 `ftsAvailable`）。#8「MVP 不向量化」获生产级印证；未来换存储/加向量时沿用「能力自检」模式，避免「召回悄悄变空」。
5. **备案国产模型直配的又一实证**：官方示例就是 DeepSeek，强化「OpenAI 兼容端点 = 大陆渠道记忆组件接入基线」的判断（Memobase 之后第二家）。

### 7.3 补充结论

- **「直接用」仍为零**：Supermemory 引擎闭源排除；腾讯面向 agent 团队、Node sidecar，不嵌入。
- 借鉴清单在 §4.2 基础上的增量：临时事实 TTL（并入 P0-1 双时态）、L2 场景中间层（并入 P1-9 两阶段检索）、记忆 prompt 版本治理（新 P1）、生成溯源（新 P1）、能力自检模式（新 P1）、MemoryBench 评测框架（留档评估体系迷雾）。
- 9 家里「中文 + 合规」第一梯队为 Memobase / MemoryOS / **TencentDB Agent Memory** 三家；腾讯这家是其中维护最活跃、工程形态最生产的，但其记忆资产治理（团队/ACL/版本）对消费级单人陪伴是过剩能力，只取 Chat Memory 的浓缩阶梯与 prompt 工程。

**来源（本节）**

- https://github.com/supermemoryai/supermemory
- https://github.com/supermemoryai/supermemory/blob/main/LICENSE
- https://github.com/supermemoryai/memorybench
- https://github.com/TencentCloud/TencentDB-Agent-Memory
- https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/LICENSE
- https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/MemoryCore/README_CN.md
- https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/main/deploy/global-images/.env.example
