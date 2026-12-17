# ppj-skills

个人维护的 [Agent Skills](https://code.claude.com/docs/en/skills) 集合。每个 skill 是一个独立的目录，遵循 `SKILL.md` + YAML frontmatter 的通用格式，可被支持该格式的 agent 运行时（Claude Code、ZCode、Codex 等）自动加载或按名调用。

当前包含十三个 skill：六个个人维护的 skill，以及七个从开源上游同步、可供多个代码 Agent 共用的 skill。

## 包含的 Skills

### 个人维护（仓库一级目录）

| Skill | 解决什么问题 | 典型触发场景 |
|---|---|---|
| [`wechat-smart-organizer`](./wechat-smart-organizer/SKILL.md) | 本地微信聊天记录的读取与整理 | “帮我读一下某个群的聊天记录”“把这个群最近一周的讨论总结一下”“从聊天里找出待办/会议/联系人”“解密微信图片并存到 Obsidian” |
| [`digital-twin-fidelity-auditor`](./digital-twin-fidelity-auditor/SKILL.md) | 数字孪生/人格 agent 的复刻保真度审计 | “这个 twin 复刻了哪些维度、缺了什么”“它学到的是这个人还是一个原型”“结论有多少独立证据支撑” |
| [`structured-technical-report`](./structured-technical-report/SKILL.md) | 技术报告的结构架构与评审 | 白皮书、架构报告、研究/战略文档的撰写、重构、评审；或“内容都对但读起来不成体系” |
| [`ppj-report-review`](./ppj-report-review/SKILL.md) | 管理层汇报的逻辑诊断与重构 | 汇报评审、修改汇报逻辑、准备项目汇报、把零散材料整理成决策稿 |
| [`search-recommendation-planning`](./search-recommendation-planning/SKILL.md) | 搜推领域趋势、现状、目标架构与三年路线规划 | 搜推三年规划、大模型与搜推融合、内部项目匹配度分析、飞书规划重构 |
| [`ppj-wechat-writing`](./ppj-wechat-writing/SKILL.md) | ppj 的公众号长文写作风格 | 把会议纪要、技术总结、研究笔记写成公众号推文；去 AI 味；按 ppj 风格出稿 |

### 上游开源（`open-source/` 目录）

| Skill | 解决什么问题 | 典型触发场景 |
|---|---|---|
| [`anatomy`](./open-source/anatomy/SKILL.md) | 构建精细、可交互的等距 SVG / WebGL 技术图解 | 解释机器、系统、工程机制，生成可运行的可视化成品 |
| [`k12-core-literacy-planning`](./open-source/k12-core-literacy-planning/SKILL.md) | 面向中国 K-12 核心素养的课程设计 | 课标导向、真实情境、任务群与表现性评价 |
| [`lecture-style`](./open-source/lecture-style/SKILL.md) | 连续、系统的大师课式讲授设计 | 系统讲解、讲透一个主题、用多案例建立完整论证 |
| [`fact-check`](./open-source/fact-check/SKILL.md) | 课程或内容的事实核查 | 校验数字、日期、归因、专业事实与跨页矛盾 |
| [`feynman-learning`](./open-source/feynman-learning/SKILL.md) | 把内容转化为费曼学习循环 | Teach-back、暴露知识缺口、去术语解释与迁移应用 |
| [`stage-design`](./open-source/stage-design/SKILL.md) | 构建单个 OpenMAIC 课堂的基础流程 | 课堂规划、页面生成、角色设置、持久化与验收 |
| [`pro-editing`](./open-source/pro-editing/SKILL.md) | 对已有课程进行专业编辑 | 局部修订现有课堂，保持已确认内容和结构稳定 |

七个上游同步 Skill 的来源、固定提交版本与许可证见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
其中六个 OpenMAIC Skill 依赖 OpenMAIC 的课堂编辑工具（如 `create_stage`、`read_stage`）；仅复制目录到其他 Agent 运行时，无法执行其完整流程。

---

## 1. wechat-smart-organizer

把微信聊天记录当作**本地可检索的数据源**来处理，而不是靠截图和手工复制。

核心约束（决定了它的使用方式）：

> macOS 上微信 4.x 的图片是 **V2 加密格式**（`07 08 56 32 08 07` 魔数 + AES + 原始数据 + XOR），无法直接打开；但密钥可以从磁盘缓存**离线派生**——`aes_key = hex(MD5(str(code) + wxid))[:16]`、`xor_key = code & 0xFF`——**全程不需要 sudo、也不需要读进程内存**。

### 能力

| 能力 | 说明 |
|---|---|
| 读取聊天记录 | 按会话、时间范围、消息类型（文本/链接/图片）读取；关键词搜索 |
| 智能信息提取 | 识别任务/待办、截止日期、会议约定、联系人、地址、金额、附件 |
| 链接 URL 补全 | `[链接]` 卡片消息只输出标题，需通过搜索引擎补全原文 URL，才能在笔记里直接跳转 |
| Obsidian 存储 | 先检测 vault 真实路径（不假设 `~/Obsidian/`），按类型写入任务/会议/联系人/项目笔记 |
| 日历事件 | 识别时间表达式并创建提醒；多方会议可转交会议 skill |
| V2 图片解密 | 批量解密群聊图片/视频到本地目录，附 `decrypt_manifest.json` 清单 |

### 上手要点

- `wechat-cli` 必须调用**底层二进制**（node wrapper 直接调用不输出任何内容），且输出要**先重定向到文件**再解析（管道不生效）。
- 首次使用需 `sudo wechat-cli init`，并给终端授予 macOS「完全磁盘访问权限」。
- `init` 报 `task_for_pid failed` 是 macOS **进程内存访问**限制（与磁盘权限无关）：先让 wechat-cli 自动重签名 WeChat，或按 SKILL.md 里的 `codesign` 命令手动重签名，然后完全退出微信、重新打开登录、再 init。
- 脚本默认路径全部可用环境变量覆盖（`WECHAT_CONTAINER`、`WECHAT_WXID_DIR`、`TGO_ATTACH_HASH`、`TGO_OBSIDIAN`），换机器/换账号无需改代码。
- 已知限制：`wechat-cli` 对最近几天的消息有同步延迟，补拉近几日数据可能需要隔天重试。

### 参考文档

| 文件 | 内容 |
|---|---|
| [`references/commands.md`](./wechat-smart-organizer/references/commands.md) | wechat-cli 常用命令速查 |
| [`scripts/wechat_preflight.py`](./wechat-smart-organizer/scripts/wechat_preflight.py) | **数据新鲜度前置检查**：微信是否在运行、本地库是否过期，按退出码决定继续/中止 |
| [`scripts/wechat_v2_image_decrypt.py`](./wechat-smart-organizer/scripts/wechat_v2_image_decrypt.py) | V2 图片/视频离线解密（磁盘派生密钥） |
| [`scripts/report_links.py`](./wechat-smart-organizer/scripts/report_links.py) | **周报链接补全的可恢复工具**：status / list / record / apply，进度落 sidecar JSON，中断不丢、幂等可续跑 |
| [`scripts/extract_key_info.py`](./wechat-smart-organizer/scripts/extract_key_info.py) | 从聊天记录提取任务/时间/联系人等结构化信息 |
| [`scripts/save_to_obsidian.py`](./wechat-smart-organizer/scripts/save_to_obsidian.py) | 按类型写入 Obsidian 笔记 |

---

## 2. digital-twin-fidelity-auditor

把数字孪生当作一个**复刻系统**来审计，而不是当作一段 persona prompt。

核心证据原则：

> 写进 Prompt 只能证明设计覆盖；进入运行时只能证明机制生效；跨场景、跨时间且经过独立真人对照，才能证明高质量复刻。

### 三层审计结构

| 层 | 回答的问题 |
|---|---|
| **复刻了什么** — Replication Dimensions | 表征、认知、决策、表达、行为五个复刻层，以及元认知、持续学习、数据治理、安全授权、独立评测等横切系统 |
| **复刻得怎么样** — Replication Quality | Q1 覆盖全面性、Q2 机制有效性、Q3 个体特异性、Q4 跨场景泛化性、Q5 内部一致性、Q6 时间适应性、Q7 不确定性校准、Q8 验证可信度 |
| **能不能真正应用** — Application Readiness | A1 任务有效性、A2 可替代性、A3 风险适配、A4 授权准备度 |

三层不合并成单一分数。审计中会显式识别九类**复刻错觉**（标签覆盖、丰富度、启发式、风格、原型、历史重放、静态快照、自信、架构完整），并按 P0/P1/P2 给出关键缺口与升级优先级。

### 适用 / 不适用

- 适用：个人数字孪生、persona agent、视角 agent、角色扮演 prompt、角色 skill、user-clone 系统、委托型个人 agent 的审计与对比；复刻记分卡校验；holdout / shadow benchmark 设计。
- 不适用：不提供证据支撑的“复刻得像不像”的主观判断——该 skill 明确禁止从 prompt 丰富度、传记体量、命名启发式或风格相似度单独推断保真度。

### 参考文档

| 文件 | 内容 |
|---|---|
| [`references/dimension-rubric.md`](./digital-twin-fidelity-auditor/references/dimension-rubric.md) | 复刻维度细定义（人格、价值观、世界观、个人记忆、问题表征、世界模型等） |
| [`references/quality-rubric.md`](./digital-twin-fidelity-auditor/references/quality-rubric.md) | Q1–Q8 的详细评分标准与测试设计 |
| [`references/fidelity-benchmark.md`](./digital-twin-fidelity-auditor/references/fidelity-benchmark.md) | 基准设计：数据集切分、时间 holdout、泄漏检查、人类基线 |
| [`references/application-readiness.md`](./digital-twin-fidelity-auditor/references/application-readiness.md) | A1–A4 就绪度评分标准 |

---

## 3. structured-technical-report

让报告读起来是**成体系的思想结构**，而不是一堆各自正确的段落。

优化目标链：概念完整性 → 语义层级 → 证据 → 架构耐久性 → 独立评估 → 信息密度 → 独立成篇的终稿质量。

### 主要方法

- **先定文档契约**：读者、报告类型、必须支撑的决策、深度、是否终稿；写一句内部 thesis（“本文存在的目的是确立 ______”），据此删除有意思但结构上不必要的内容。
- **先建语义树再写正文**：H1 只放独立主题，H2 放其组成维度，H3 放定义/机制/证据；宁可少而强的顶层章节，不并列一堆同级章节。
- **总–分–总叙事**：定义与边界 → 理论基础 → 概念框架 → 分解 → 数据与假设 → 技术实现 → 独立评估 → 演进与治理 → 路线图 → 总结。
- **分离抽象层级**：理论、概念模型、产品能力、数据、系统架构、运行机制、实现技术、评估、治理不混写。
- **分离 WHAT/WHY 与 HOW**：先写耐久的需求，再提机制；对任何技术选型都问“如果明年换掉它，概念架构是否仍然成立”。
- **评价作为独立系统**：每个重要论断都要有被验证的能力、ground truth、指标、数据、基线、与构建/调参的独立性、失败分类、不确定性。
- **论断强度匹配证据强度**：区分既有事实、外部研究发现、实证结果、工程判断、假设、待验证假设、建议；不把“某次测试有效”写成“最优架构”。
- **终稿意识**：清除“原方案”“旧架构”“如之前讨论”等起草残留，改写为当前状态的原则表述。
- **修订是累积的**：提取此前已接受的约束 → 合并新反馈 → 检测冲突 → 判断改动层级 → 传播到所有受影响章节 → 全局复查术语与结构。

### 评审 8 道关

结构、概念、架构、证据、评估、技术中立性、终稿质量、修订完整性。

### 参考文档

| 文件 | 内容 |
|---|---|
| [`references/review-checklist.md`](./structured-technical-report/references/review-checklist.md) | 逐项评审清单与常见失败模式 |
| [`references/writing-principles.md`](./structured-technical-report/references/writing-principles.md) | 更深层的原理、示例与报告结构模式（仅在复杂重构或审计时加载） |

---

## 4. ppj-report-review

把草稿、项目笔记或汇报提纲转化为**便于管理层理解与决策**的材料。方法上是金字塔原理（结论先行、分层论证）与战略叙事（SCQA）的结合，流程是「先诊断，再重构，最后按六要素自检」。

### 三种工作模式

按请求选择**评审**、**重构**或**模板**模式；默认输出诊断与重构稿，仅要求评审时不扩写全文，仅要求模板时不虚构原稿问题。

### 核心原则

- **价值先行**：先价值、后挑战，开篇落在收益、改变与可量化的 baseline 上。
- **结论先行**：先给结论与所需决策，再展开论据。
- **MECE**：同层分类互斥且覆盖，战略收益不与战术任务混列。
- **技术是说服力的主战场**：技术部分展示方法与架构，不是功能清单。
- **论断强度匹配证据强度**：数量级表述必须由 baseline 与数据支撑，证据不足时写成假设并给出验证方式。

### 一、诊断逻辑问题

先用四个名字点出典型问题，再逐维检查，每项给出原文依据、影响与修改建议：

| 典型问题 | 表现 |
|---|---|
| 自嗨式汇报 | 一上来就是「我们做了 X、Y、Z」，没有业务背景与关键矛盾 |
| 逻辑层级混乱 | 同一列表里混放战略收益与战术任务（非 MECE） |
| 空中楼阁 | 直接提出宏大平台/战略，没有经过验证的 MVP 或局部快速验证 |
| 逻辑断层 | 章节之间没有时间或角色上的递进 |

逐维检查覆盖八个维度：业务价值、结论与层级、分类完整性、证据与因果、优先级与验证、执行与决策、叙事衔接、技术叙事。**事实约束**：保留原材料的数字、单位、日期和限定条件，区分已验证事实、用户目标、推断与待验证假设；缺失信息标注「待补充」并说明需补什么证据，不编造客户、数据、试点成果、承诺或来源。

### 二、重构汇报

先用一至三句话交代核心结论、证据与期望获得的决策，再默认按四阶段组织正文（用户已有强制模板时映射到该模板；按项目阶段缩减，不把日常进展汇报扩成平台战略）。

| 阶段 | 应呈现的内容 |
|---|---|
| 1. 战略愿景与核心价值（Why） | 结论先行给出突破性价值，做 MECE 价值拆解（规模/数量、精度/质量、速度/效率），用 SCQA 串联现状/矛盾/关键问题/回答 |
| 2. 战略聚焦与 MVP 验证（Where / How） | 场景选择理由、MVP、试点数据与局限；未验证时写实验范围、指标、成功阈值与下一步 |
| 3. 产品化与规模化推广（What） | 按角色或环节组织方案矩阵，时间明确的里程碑（Alpha/Beta/GA），试点进入推广的条件 |
| 4. 未来扩展与行动诉求（Next） | 横向复制路径与前提，具体的资源、决策事项、时间要求与检查点 |

### 三、按六要素验收

一份汇报要同时立住六个面：**价值、指标、数据、技术架构、演示、对比**。任一要素缺失，其余部分的可信度都会被折价。技术叙事推荐的写法是：问题定义 → 方法与取舍 → 架构分层 → 关键机制（公式/伪代码/图示）→ 可量化效果 → 同口径对照。

### 四、默认输出

分三段：🚨 逻辑与证据漏洞（按重要性列「原文依据 → 问题及影响 → 修改建议」）、📊 重构后的汇报（已填入现有事实，或按用户指定格式的可直接使用稿）、💡 叙事改进与待补信息（两至三条表达建议 + 影响决策的最小关键补充项）。

### 交付前自检

So What（价值是否先于挑战出现）、Why This（起点选择是否有依据）、MECE、事实（是否把愿景写成结果或新增无来源数字）、六要素（是否有支撑，还是只能靠「相信作者」）、可行动（读者是否知道谁做什么、何时检查、还缺什么证据）。用户未要求时不输出内部自检过程。

详细内容拆在两个参考文件里：[`references/executive-blueprint.md`](./ppj-report-review/references/executive-blueprint.md)（四阶段蓝图、四类问题详述、一页纸模板、零散笔记重组步骤）与 [`references/quality-rubric.md`](./ppj-report-review/references/quality-rubric.md)（六要素评分、技术叙事写法、正例模式）。该 skill 不依赖特定平台、联网服务或本地路径，没有文件工具时可直接处理粘贴的正文。

---

## 5. search-recommendation-planning

把行业趋势、内部项目证据、能力差距、目标架构和三年路线连接成一条可审计的决策链，覆盖搜索、推荐、主动触达、智能营销/发券和 Agent。

核心约束：

- 每条主路线均能追溯“当前证据 → 关键差距 → 目标能力 → 建设年份 → 验收指标”；
- 三年 Roadmap 使用自然年度，每个目标只保留 1–3 个核心指标；
- 外部案例不直接变成内部收益目标，产品上线、局部正向和因果增量分层表达；
- LLM 与传统搜推按复杂度、时延、成本和风险分工，不以“大模型化”代替业务目标；
- 飞书交付使用原生自动编号和 SVG 画板，并回读作者、位置、编号、画板与原稿保护状态。

详细流程见 [`search-recommendation-planning/SKILL.md`](./search-recommendation-planning/SKILL.md)，证据、报告结构、飞书交付和纠错规则拆分在其 `references/` 下按需读取。

---

## 6. ppj-wechat-writing

把会议纪要、技术总结、研究笔记整理成**一篇读起来不像 AI 写的**公众号长文。风格是「一个做技术的团队负责人，把刚想明白的一件事，平静、具体、有边界地讲给同行听」。

核心取舍：参考卡兹克的具体开头、短段落、口语转场和去套话，但不学他的情绪表演、网络黑话、虚构经历和强行升维。ppj 的风格更克制，结尾落在可执行的动作或具体判断上，常用「以上。」平收。

写作要点：

- 从一个真实数字、一次真会或一个具体坑开头，三句内进入主题。
- 正文不写小标题、bullet、加粗；用口语转场推进，每个观点跟数字、机制或边界。
- 禁用套话（说白了、本质上、意味着、换句话说等）、破折号、双引号和多余冒号；「不是 A，而是 B」全篇最多一处。
- 不编第一人称经历；所有数字与口径对得上原始材料。
- 交付时附 `<!-- 以下为编辑备注，发布前删除 -->` 块，写清事实来源、第一人称补写、合规和版式。

详细流程见 [`ppj-wechat-writing/SKILL.md`](./ppj-wechat-writing/SKILL.md)，风格画像与自检命令见其 `references/`。

---

## 目录结构

```
.
├── wechat-smart-organizer/
│   ├── SKILL.md                      # 主文件：frontmatter + 工作流程
│   ├── agents/openai.yaml            # 接口元数据（display name、icon、可用产品）
│   ├── assets/icon.svg               # skill 图标
│   ├── references/
│   │   └── commands.md               # wechat-cli 命令速查
│   └── scripts/
│       ├── wechat_v2_image_decrypt.py  # V2 图片/视频离线解密
│       ├── extract_key_info.py         # 关键信息提取
│       └── save_to_obsidian.py         # 写入 Obsidian
├── digital-twin-fidelity-auditor/
│   ├── SKILL.md                      # 主文件：frontmatter + 审计流程
│   ├── agents/openai.yaml            # 接口元数据（display name、icon、可用产品）
│   ├── assets/icon.svg               # skill 图标
│   └── references/                   # 按需加载的详细评分标准
│       ├── dimension-rubric.md
│       ├── quality-rubric.md
│       ├── fidelity-benchmark.md
│       └── application-readiness.md
├── structured-technical-report/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── assets/icon.svg
│   └── references/
│       ├── review-checklist.md
│       └── writing-principles.md
├── ppj-report-review/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
│       ├── executive-blueprint.md    # 四阶段蓝图、一页纸模板
│       └── quality-rubric.md         # 六要素评分、技术叙事
├── search-recommendation-planning/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
│       ├── workflow.md
│       ├── evidence-and-metrics.md
│       ├── report-and-visual-contract.md
│       ├── feishu-delivery.md
│       └── corrections-and-red-flags.md
├── ppj-wechat-writing/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
│       ├── style-profile.md          # 风格画像、与卡兹克的取舍、正反例
│       └── self-check.md             # 交付前自检与搜索命令
└── open-source/
    ├── anatomy/
    ├── fact-check/
    ├── feynman-learning/
    ├── k12-core-literacy-planning/
    ├── lecture-style/
    ├── pro-editing/
    └── stage-design/                 # 每个目录内都有独立的 SKILL.md
```

## 安装与使用

把需要的 skill 目录复制或软链到你的 agent 运行时的 skills 目录。个人 Skill 位于仓库一级目录，上游 Skill 位于 `open-source/`；安装时将各个 Skill 目录直接放到运行时的 skills 目录，而不是只放 `open-source/` 这一层。例如安装全部 13 个：

```bash
# 个人级安装（以 ~/.agents/skills 为例）
git clone https://github.com/pjpan/ppj-skills.git
mkdir -p ~/.agents/skills
for skill in wechat-smart-organizer digital-twin-fidelity-auditor structured-technical-report ppj-report-review search-recommendation-planning ppj-wechat-writing; do
  cp -R "ppj-skills/$skill" ~/.agents/skills/
done
for skill in ppj-skills/open-source/*; do
  cp -R "$skill" ~/.agents/skills/
done
```

也可选择软链，便于 `git pull` 后生效（与复制方式二选一）：

```bash
ln -s "$PWD/ppj-skills/wechat-smart-organizer" ~/.agents/skills/wechat-smart-organizer
ln -s "$PWD/ppj-skills/open-source/anatomy" ~/.agents/skills/anatomy
```

此前软链到仓库一级目录中七个上游 Skill 的用户，更新后需将软链目标改为 `ppj-skills/open-source/<skill-name>`；六个个人 Skill 的路径不变。

安装后由运行时根据 `SKILL.md` 的 frontmatter `description` 决定是否自动加载，也可以按名显式调用（如 `/wechat-smart-organizer`）。

> `wechat-smart-organizer` 额外依赖本机环境：`wechat-cli`、运行中的微信客户端、macOS 完全磁盘访问权限，以及脚本用的 Python 3。

### 格式说明

以下格式和设计约定适用于六个个人维护的 Skill；七个上游 Skill 保持原项目的格式与用法。

- `SKILL.md` 的 frontmatter 只依赖 `name` 和 `description` 两个字段，因此不绑定特定厂商的运行时；`agents/openai.yaml` 是 OpenAI/Codex 侧的接口元数据，缺失不影响其他运行时使用。
- `references/*.md` 由主文件按需引用，用来把详细评分标准、清单、设计指南与主流程分离，避免 `SKILL.md` 过长。

## 设计约定

六个个人维护的 skill 共享同一套写作约定：主流程保持精简，只在需要时引导模型读取详细参考文档；概念必须可区分、术语必须一致；论断强度必须匹配证据强度，不把演示效果当作能力证据。

其中五个主流程型 skill 的 frontmatter 仅使用 `name` 与 `description`（`name` 为必填、全小写连字符格式且与目录名一致）；`wechat-smart-organizer` 保留版本、作者和标签等历史元数据。详细材料放在 `references/` 中，由主文件按需引用。

## License

六个个人维护的 Skill 暂未附带许可证；七个上游 Skill 的许可证见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。

<!-- PPJ-WORKFLOWS-V1 -->

## Workflow Orchestration V1.0

The repository includes a portable orchestration layer
for Claude Code, ZCode, WorkBuddy and Codex.

### Professional Workflows

| Workflow | Purpose |
|---|---|
| workflow-router | Automatic task routing |
| llm-training-workflow | LLM post-training experiments |
| inference-debug-workflow | vLLM and CUDA debugging |
| agent-development-workflow | Agent-driven development |
| system-architecture-workflow | System architecture |
| algorithm-evaluation-workflow | Benchmark and evaluation |
| technology-strategy-workflow | Technical strategy |
| skill-evolution-workflow | Skill creation and evolution |

### Installation

```bash
bash scripts/install.sh
python3 scripts/install-instructions.py
```

### Update

```bash
bash scripts/install.sh --update
```

### Validation

```bash
python3 -m unittest discover -s tests -v
```

### Architecture

User Task -> Workflow Router -> Professional Workflow
-> Atomic Skills -> Agent Runtime -> Verification

Workflows use standard SKILL.md instructions and do not
require a vendor-specific SDK.

The workflows.json manifest provides machine-readable
stage definitions for future DAG executor integration.

V1.0 is Agent-interpreted orchestration, not a deterministic
workflow execution engine.

Missing Skills and unsupported runtime capabilities must
be reported explicitly. Installation verification checks
filesystem links; runtime behavior requires separate tests.

<!-- PPJ-WORKFLOWS-V1-END -->
