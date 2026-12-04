# 从 GEO 到 AEO：Personal Agent 时代的企业智能体生态适配与智能增长研究

[English](geo-to-aeo-personal-agents.en.md) · **简体中文**

**作者：** 秋鲸 Quinn

## 摘要

个人智能体（Personal Agent）将生成式问答进一步扩展至持续性上下文、任务规划、工具调用与授权执行。豆包小豆的邀请制公测，以及国内外同类产品的推出，提供了研究这种变化的现实切口。然而，主动提醒、产品推荐、工具调用与商业履约属于不同层次的能力，不能仅依据产品演示推定其普遍可用性或商业成效。

本文以生成式引擎优化（Generative Engine Optimization，GEO）为基础，采用智能体生态优化（Agent Ecosystem Optimization，AEO）的工作定义，研究企业如何使真实业务能力与用户委托任务建立可验证、可授权、可执行的连接。本文区分公开知识与实时业务状态、品牌认知与任务适配、生态接入与实际交易，提出六维可服务性模型及任务级评价方法，并设计面向长期记忆、知识表达、商业接口与主动服务的对照实验。研究采用公开文献、产品公告和第三方观察，所提出的模型属于待验证的分析框架，不是平台内部排序机制或行业标准。

**关键词：** GEO；AEO；Personal Agent；Agent Ecosystem Optimization；长期记忆；上下文工程；实体治理；Agentic Commerce；任务执行；商业归因

**Abstract:** This article proposes Agent Ecosystem Optimization (AEO) as a working definition for adapting enterprise knowledge and service capabilities to user-delegated tasks in personal-agent ecosystems. It develops a six-dimensional serviceability model, task-level evaluation, and four proposed experiments, distinguishing observable facts, authorized actions, and verified fulfillment. The framework is analytical rather than an empirically validated ranking model.

## 1. 研究背景：从一次搜索到持续性任务

本文围绕三个研究问题展开：持续上下文如何改变需求触发与候选选择？企业的事实、证据与商业能力如何适配受委托任务？如何在权限约束下区分推荐、有效行动与真实履约，并度量其商业增量？

2026 年 11 月 24 日，豆包旗下小豆开启邀请制公测。北京日报经北京市政府门户转载的报道指出，小豆着重探索记忆、主动协助及任务执行；其公开演示包括根据既有猫粮使用信息估算余量、向用户确认补货意愿并安排后续提醒。[1] 每日经济新闻对小豆与千问 Go 的体验报道也反映了这一产品方向及实际使用限制。[2]

这个案例的研究价值不是某一款 AI 能否完成购物，而是需求可能不再由一次新的显式搜索产生。历史使用记录、预设周期或用户授权的状态变化均可能成为任务触发条件。用户过去需要发起搜索、浏览候选、比较属性并选择交易入口；在委托式交互中，这些操作可能部分交由智能体完成。是否真正下单、能否取消、是否成功送达，仍需要独立证据。

### 1.1 代表性产品及证据边界

以下列出截至 2026 年 12 月 4 日所查公开资料支持的代表性产品方向，不将公告等同于全量开放，也不将生态内所有资源视为已开放的工具。

| 产品 | 公开能力或产品方向 | 证据与边界 |
| --- | --- | --- |
| 豆包小豆 | 记忆、主动协助、生活事务 | 2026-11-24 邀请制公测公告及报道；具体账户能力需验证 [1][2] |
| OpenAI dots | 持续任务、外部应用连接及授权执行 | 2026-09-29 官方产品公告；功能受地区、账户及权限约束 [3] |
| Meta Muse | 个人上下文与主动协助 | 2026-09-08 官方公告；不推定跨商家交易能力 [4] |
| Gemini Tasks | 持续任务与工作流、连接应用 | 官方帮助文档；以实际开放范围为准 [5] |
| 千问 Go | 多步骤个人智能体任务 | 2026-11-19 企业公告确认 10 月推出；11-26 媒体体验；不推定全部生态可调用 [2][6] |
| 微信小微 | 微信原生功能与生活服务探索 | 2026-06-20 媒体报道引述客服，属于灰度测试观察，不代表截至研究日全部开放 [7] |

表中证据分为官方文档或披露（能力声明）、媒体体验（特定条件下的观察）和本文拟议实验（尚未执行），不据此给出平台能力排名。产品比较的基本单位应当是“平台—地区—账户—版本—权限—任务—观测日期”，而不是抽象的产品名称。公告确认、独立观察与可重复测试的证据强度不同；对于未观察到的能力，结论应是未知，而非不存在或已实现。

```mermaid
graph LR
    A["搜索：信息发现"] --> B["生成式回答：综合与推荐"]
    B --> C["智能体：上下文与任务规划"]
    C --> D["授权行动"]
    D --> E["结果与履约核验"]
    E --> C
```

*图 1：交互方式与研究边界的扩展。各模式可以并存；并非所有任务都会进入交易。*

## 2. 概念界定：GEO 与 AEO 的关系

Aggarwal 等人的 GEO 研究最初于 2023 年公开，并发表于 KDD 2024，讨论如何通过黑盒内容优化改善生成式回答中的可见性。[8] 该研究提供了信息供给侧的优化问题与实验方法，但没有证明内容可见性的改善等同于交易增量。

本文采用以下工作定义：**智能体生态优化（Agent Ecosystem Optimization，AEO）是对企业在智能体生态中的知识表达、事实验证、场景匹配、服务接入与履约能力进行优化，使企业能够在尊重用户目标、权限与真实商业约束的前提下参与智能体辅助决策及任务执行。**

AEO 在数字营销行业也常指 Answer Engine Optimization（答案引擎优化）。本文使用的 Agent Ecosystem Optimization 是本研究采用的限定性定义，不主张该缩写具有唯一含义，也不将它视为已建立的统一学科或行业标准。之所以使用“生态”，是因为研究对象包括商家、目录、平台、接口、用户授权与交易责任，而不仅是单个生成引擎。

| 维度 | SEO | GEO | AEO（本文） |
| --- | --- | --- | --- |
| 研究对象 | 搜索发现 | 生成式认知与回答 | 用户委托任务及服务生态 |
| 输入 | 查询 | 查询与会话上下文 | 目标、约束、记忆、实时状态、权限 |
| 企业资产 | 网页与索引 | 实体、主张、证据与知识 | 知识、业务状态、可执行能力及履约规则 |
| 结果 | 曝光、点击 | 引用、提及、推荐 | 任务匹配、有效行动、履约及用户效用 |

从企业角度，SEO、GEO 与 AEO 不是线性替代关系。GEO 所研究的准确认知与可信证据仍然重要；AEO 进一步研究这些信息如何支持现实行动。某网页被引用、某品牌被推荐、某工具被调用、某交易得到履约，是四种不同的可观测事件。

### 2.1 六维可服务性模型

本文提出六个互补、并非强制顺序的研究维度，用来诊断企业是否具备服务智能体任务的条件。

| 维度 | 问题 | 可观测示例 |
| --- | --- | --- |
| Discoverability（可发现性） | 能否找到真实供给 | 公开结果中出现、目录记录可查询 |
| Understandability（可理解性） | 能否正确解析业务属性 | 规格、条件、实体身份识别正确 |
| Verifiability（可验证性） | 能否核验事实及其时效 | 证据一致性、实时状态确认 |
| Selectability（可选择性） | 是否满足任务要求 | 硬约束满足率、偏好适配 |
| Callability（可调用性） | 能否通过授权渠道发起行动 | 接口可用、客服承接、有效调用 |
| Fulfillability（可履约性） | 是否真实完成约定事项 | 订单状态、交付、售后可追溯 |

该模型衡量供给侧能力，不是 AI 平台推荐权重。企业无权通过内容注入、伪造证据或越权访问私人记忆获得优先推荐。

## 3. 从 Query 到 Context 与 Task

### 3.1 抽象决策模型

传统生成式回答可以简化为一个输入输出函数：

```math
Y=f(Q,C,K,E)
```

其中 $`Q`$ 为查询，$`C`$ 为会话上下文，$`K`$ 为可用知识，$`E`$ 为事实证据，$`Y`$ 为输出。这个描述不代表任何商业系统的真实架构。

对于具有持续状态的智能体，本文将时刻 $`t`$ 的决策抽象为：

```math
a_t \sim \pi(\cdot \mid g_t,m_t,c_t,w_t,\mathcal{T}_t,p_t)
```

其中 $`g_t`$ 为用户目标，$`m_t`$ 为相关记忆，$`c_t`$ 为任务上下文，$`w_t`$ 为外部状态，$`\mathcal{T}_t`$ 为可用工具，$`p_t`$ 为授权及政策约束，$`a_t`$ 为候选行动，$`\pi`$ 为抽象决策策略。允许行动也包括澄清、拒绝、等待确认和结束任务。决策输出不代表操作已经执行，执行后仍需独立核验状态。

### 3.2 记忆不是可任意操纵的用户画像

LoCoMo 研究长时间跨度、多会话的对话记忆；发表于 ICLR 2025 的 LongMemEval 进一步研究信息提取、跨会话推理、时间关系、知识更新与合理拒答；2026 年预印本 LongMemEval-V2 则评估智能体记忆能否从历史交互轨迹中提取与特定网页环境有关的经验和证据。[9][10][11] 这些研究提供了记忆评估的参考，不证明消费推荐必然依赖某一种记忆实现。

| 信息类型 | 示例 | 主要风险 |
| --- | --- | --- |
| 语义记忆 | 相对稳定的偏好、知识 | 偏好变化导致旧信息失效 |
| 情景记忆 | 历史购买、服务体验 | 单次事件被过度泛化 |
| 过程记忆 | 经用户认可的操作方式 | 将旧授权错误用于新任务 |
| 工作上下文 | 当前目标、临时预算、任务状态 | 与长期偏好混淆 |

同一句“推荐一款办公电脑”对于软件开发者、频繁出差者和视频创作者可能具有不同的适配要求。这是一个机制示例，并非对真实平台的测量。品牌偏好可能进入相关上下文，但不能覆盖明确的新指令、预算和安全约束。企业能改善的是事实表达及真实体验，而非私有记忆的控制权。

### 3.3 主动服务的触发机制

任务可以由显式指令、定时安排、外部状态变化或既定目标触发。是否具备相应触发能力取决于产品功能、用户授权和外部数据访问范围。主动提醒与主动商业推广并不等价；商业建议必须满足需求相关性，并尊重用户停止、修改和取消任务的权利。

## 4. 从回答正确到行动正确

ReAct 将推理与行动组合；WebArena、OSWorld 和 τ-bench 分别以网页、计算机环境及工具—智能体—用户交互为对象评估任务能力。[12][13][14][15] 2026 年发表的 τ²-bench 进一步引入用户与智能体共同操作的环境，τ-Knowledge 则研究工具交互中非结构化业务知识的检索和应用。[25][26] 对这些研究的合理继承是：答案质量、操作正确性与最终任务状态需要独立测量，不能将工具调用计数作为任务成功的代理指标。

```mermaid
graph TD
    A["用户目标与授权"] --> B["相关上下文与任务规划"]
    B --> C["候选发现与事实核验"]
    C --> D{"约束与权限满足？"}
    D -->|是| E["工具或人工服务路径"]
    D -->|否或未知| F["澄清或补充核验"]
    F -->|条件可解决| B
    F -->|不可解决或取消| K["结束并记录状态"]
    E --> G["操作结果与真实状态核验"]
    G --> H{"任务已完成？"}
    H -->|是| I["反馈与履约记录"]
    H -->|否或未知| J["恢复或人工接管"]
    J -->|可恢复| B
    J -->|不可恢复或取消| K
```

*图 2：授权任务的参考状态机，非任何平台内部架构。*

### 4.1 硬约束与软偏好

假设用户寻找明晚可预约、距酒店三公里内、预算有限且有独立包间的餐厅。时间、预算与服务可用性可能是硬约束，风格与品牌偏好可能是软偏好。令 $`\mathcal{B}`$ 为可观测候选集合，$`h_j(b,c)`$ 为约束核验结果，取值为 1（满足）、0（不满足）或未知。只有必须条件均已确认满足的候选进入可执行集合：

```math
\mathcal{B}_{\mathrm{valid}}=\{b\in\mathcal{B}:h_j(b,c)=1\ \forall j\}
```

对于需要排序的有效候选，可以在实验中使用以下透明基线：

```math
S(b)=\sum_{i=1}^{n}w_i x_i(b,c)-\lambda R(b)-\mu F(b)
```

其中 $`x_i`$ 是归一化软偏好适配度，$`w_i\geq 0`$ 且权重之和为 1；$`R`$ 和 $`F`$ 分别为归一化风险与执行摩擦，$`\lambda,\mu\geq 0`$ 为预设惩罚系数。该模型仅用于实验和企业自查；不得反推未知平台的排序规则。未知关键条件应补充核验，不能当作满足。

### 4.2 公开观察：电话作为商业承接路径

每日经济新闻 2026 年 11 月 26 日对小豆与千问 Go 的电话咨询测试记录了门店识别及排队时长追问；新榜次日的体验记录也描述了餐位咨询及备选时段信息。[2][16] 它是一项第三方体验而非受控实验，也不能证明交易完成或普遍可用。

其启示是：对于部分本地生活任务，企业的公开电话、门店身份、实时服务信息和客服响应均可能影响任务完成。API 并非唯一执行入口。智能体通过电话获取的信息同样需要区分商家陈述与已确认预约；涉及个人信息时应遵循最小必要原则。

## 5. 企业知识：从内容表达走向任务适配

企业已有的实体治理、事实主张与证据管理仍是基础（参见已发表的[企业 GEO 工程化实践系列](https://github.com/QiujingQuinn/qiujing-research/tree/main/GEO/engineering-practice)）。延续该系列的 Entity、Claim、Evidence 与 Observation 对象：实体是业务对象，主张是带条件的事实陈述，证据支持核验，观测记录外部答案和任务结果。研究重点应从独立内容单元扩展至“事实—条件—行动”的组合，但不意味着所有企业需要建设独立智能体平台。

### 5.1 最小可验证业务事实

以下是用于说明公开研究概念的通用记录结构，不是平台规范或完整企业内部知识架构。

```json
{
  "entity_id": "demo-store-01",
  "property": "reservation_supported",
  "value": true,
  "conditions": ["subject_to_live_availability"],
  "source_url": "https://example.com/reservation",
  "observed_at": "2026-12-04T00:00:00Z",
  "verification_required": true
}
```

示例中的实体、网址和时间均为模拟数据。最小事实记录应能定位实体、主张、证据与适用条件；实时可用性需要另行确认。稳定事实（品牌归属、型号）、版本化政策（退款规则、服务范围）及实时状态（库存、价格、预约名额）不可混用。

### 5.2 场景化任务知识

本文把围绕用户目标组织的业务事实、约束、证据和可执行路径称为场景化任务知识。它不是向智能体植入营销指令，而是降低其识别适用供给时的信息不确定性。

| 任务场景 | 必须明确的业务信息 | 行动及核验 |
| --- | --- | --- |
| 商务住宿 | 地点、发票、预算、入住条件 | 查询实际房态及最终价格 |
| 宠物出行 | 宠物政策、限制、额外费用 | 核对指定日期规则及房态 |
| 商品补货 | 稳定商品标识、规格、适用地区 | 核对 Offer、库存、总费用 |
| 售后服务 | 订单归属、政策、有效期 | 授权查询及确认处理结果 |

相同事实可以映射到网站、商品目录和客服知识库。企业需要维护事实一致性，而非为了覆盖更多 Query 重复生产相似页面。

## 6. To Agent 与商业生态接入

To Agent 在本文中指面向受委托智能体的供给表达和服务能力，不意味着智能体是独立消费者。最终需求、价值和授权仍归属于用户或委托组织。

| 接入能力 | 典型载体 | 验收依据 |
| --- | --- | --- |
| 信息可发现 | 官网、目录、公开商家页 | 身份和业务信息可核验 |
| 属性可理解 | 结构化字段、FAQ、商品资料 | 事实一致、约束明确 |
| 服务可触达 | 电话、客服、预约页 | 合法有效的承接路径 |
| 操作可调用 | 受授权 API 或平台工具 | 权限、输入校验、状态反馈 |
| 履约可闭环 | 订单、交付、退款、人工接管 | 真实业务状态可追踪 |

对于小型服务商，修复基础信息与人工承接通常比盲目开发接口更值得优先评估；大规模零售业务则可能需要实时商品与订单能力。接入成熟度与投资回报不能直接画等号。

### 6.1 协议分工与接入限制

| 协议 | 公开定位 | 不应推定的能力 |
| --- | --- | --- |
| MCP（Model Context Protocol） | 外部资源与工具连接 [17] | 任意客户端自动可访问或拥有写权限 |
| A2A（Agent2Agent Protocol） | 智能体发现与任务协作 [18] | 智能体自动获准交易 |
| ACP（Agentic Commerce Protocol） | 商家与智能体商业交互 [19] | 所有商家已接入或可直接结账 |
| UCP（Universal Commerce Protocol） | 商业能力互操作及交易流程 [20] | 所有地区及平台均支持 |
| AP2（Agent Payments Protocol） | 支付授权与交易证明机制 [21] | 免除用户授权或商家责任 |

```mermaid
graph LR
    A["用户授权"] --> B["Personal Agent"]
    B --> C["开放网页与商业目录"]
    B --> D["工具接口：MCP 或业务 API"]
    B --> E["智能体协作：A2A"]
    B --> F["商业协议：ACP 或 UCP"]
    B --> G["支付授权机制：如 AP2"]
    D --> H["商家业务系统"]
    E --> H
    F --> H
    G --> H
    H --> I["状态反馈与履约"]
```

*图 3：可选接入路径的概念图。协议之间存在交集，不是强制串联的技术栈。*

### 6.2 双轨商业发现

OpenAI 于 2026 年 3 月 24 日宣布扩展 ACP 在商品发现中的支持，并表示初版 Instant Checkout 灵活性不足，将重心转向商品发现并允许商家使用自身结账体验；开发者合作指南提供了商家接入相关信息。[22][23] 这提示商品发现可以通过公开网页之外的商业数据路径发生。

本文区分开放知识路径（品牌解释、可信事实、外部证据）与原生商业路径（商品目录、Offer、库存、订单能力）。两条路径应共享稳定实体标识。公开网页不能代替实时库存，商品目录也不能独立解决品牌信誉和长期体验问题。

中国市场中的超级应用、内容平台和本地生活服务，与海外独立站、公开网页和零售平台的不同组合，使接入方式可能存在差异。该比较属于产业分析，不是地区间封闭与开放的绝对划分，也不代表任何平台已向第三方开放全量商业资源。

## 7. 企业侧参考架构及治理边界

```mermaid
graph TD
    A["用户任务及约束研究"] --> B["实体与业务知识"]
    B --> C["事实证据及有效期"]
    C --> D["公开信息与商业承接"]
    D --> E["可观测行动与履约"]
    E --> F["测量与反馈"]
    F --> B
    G["权限、安全和责任治理"] -.-> D
    G -.-> E
```

*图 4：企业侧通用研究架构，不规定具体部署方式。*

企业控制事实、真实供给、服务规则与履约；平台控制其检索、排序、工具权限和交互策略；用户决定偏好及授权；商业合作方控制准入及交易规则。四者不可混为同一优化对象。

安全性也是增长约束。Wen 等人在 EMNLP 2026 的 SafeGEO 研究中以 600 个推荐案例和 22 类内容优化攻击变体评估卖方控制信息对推荐系统的影响，结果表明不良供给可能因内容操纵获得不合理的推荐优势，防御并未完全恢复原始表现。[24] 这是特定基准中的结果，不能外推至所有生产系统；它为独立证据核验、供给冲突检查及用户效用评价提供了直接研究动机。

业务接口至少应考虑身份与权限验证、操作确认、数据最小化、幂等、异常恢复、人工接管和状态审计。例如网络超时不代表预约失败；重试前应查询订单状态，避免重复扣费。网页中的指令不是用户授权，外部文档必须作为不可信数据处理。

## 8. 度量：从可见性到真实履约

### 8.1 任务级转化与观测边界

对于一个已定义的目标供给，以任务为统计单位，将发现 $`D`$、匹配 $`M`$、验证 $`V`$、选择 $`S`$、授权行动 $`A`$ 和履约 $`F`$ 作为可区分事件。只有研究协议要求这些事件顺序发生时，才可将其视为嵌套漏斗。设所有事件联合成立的概率为（各条件概率分母为正时）：

```math
P(E_1,\ldots,E_6)=\prod_{k=1}^{6}P(E_k\mid E_1,\ldots,E_{k-1})
```

令事件 $`E_1`$ 至 $`E_6`$ 依次表示 D、M、V、S、A、F，首项为无条件概率。该恒等式是概率链式法则，不假设阶段独立。只有当履约事件按定义蕴含所有前序事件时，左侧才可简化为 $`P(F)`$。如果真实路径存在绕行、重复操作或不可见状态，应采用任务事件日志，不能编造内部漏斗。

| 指标 | 分子 / 分母 |
| --- | --- |
| 目标品牌推荐率 | 推荐目标品牌的任务数 / 有效任务数 |
| 硬约束满足率 | 满足全部硬约束的推荐任务数 / 有推荐且全部硬约束可核验的任务数 |
| 硬约束核验覆盖率 | 全部硬约束可核验的推荐任务数 / 有推荐的任务数 |
| 事实准确率 | 正确事实项数 / 已核验事实项数 |
| 有效行动率 | 至少完成一次有效授权行动的任务数 / 尝试行动的任务数 |
| 任务成功率 | 达成预设目标的任务数 / 有效任务数 |
| 行动后履约率 | 已核验履约的任务数 / 已确认授权行动且需要履约的任务数 |
| 未授权行动率 | 存在未授权行动的任务数 / 有效任务数 |

所有指标需同时报告分母、未观测比例及排除规则。行动后履约率仅统计需要履约的任务，并预先设置观察窗口；待履约或未知不能算作已履约，也不能直接标记为失败。任务成功率采用全体有效任务作为分母，未知结果另报比例。一次任务若含多条推荐，需预先规定以首选候选、全体候选或用户最终选择为约束核验对象。对推荐平台内部候选集合不可见的情况，不能把“公开答案未出现”解释为“未被检索”。

### 8.2 可服务性指数：内部诊断而非推荐分数

令六维检查得分 $`s_i\in[0,1]`$，预设权重 $`w_i\geq0`$，权重之和为 1。对全部维度可核验的情形，本文定义描述性 Agent Serviceability Index（ASI）：

```math
\mathrm{ASI}=100\sum_{i=1}^{6}w_i s_i
```

如果某些维度无法核验，令 $`O`$ 为已核验维度集合，报告权重覆盖率及完整得分的可行区间，而不是将缺失项填为零或重新分配权重：

```math
C_{\mathrm{obs}}=\sum_{i\in O}w_i
```

```math
L=100\sum_{i\in O}w_i s_i
```

```math
U=L+100(1-C_{\mathrm{obs}})
```

区间 $`[L,U]`$ 是在未知维度得分介于 0 和 1 时的确定性上下界，并非统计置信区间。仅在覆盖率为 1 时发布完整 ASI；不同任务和权重方案的指数不能直接比较。资质、授权、数据安全与可履约性等必需条件另设否决闸门；高平均分不能抵消关键风险。该指数尚未建立跨行业量表信度、效度或与收益的因果关系。

### 8.3 可复现的统计示例

下列 Python 3 标准库代码统计模拟任务日志，区分未知、失败与尚未发生的事件。所有已确认行动在此算例均需要履约；真实研究应单独记录是否需要履约。`None` 表示未知或不可核验，空分母返回 `None`。示例另验证 ASI 缺失值边界。

```python
rows = [
    dict(recommended=True, hard=True, action=True, fulfilled=True),
    dict(recommended=True, hard=None, action=False, fulfilled=None),
    dict(recommended=False, hard=None, action=False, fulfilled=None),
    dict(recommended=True, hard=False, action=True, fulfilled=None),
]


def ratio(n, d):
    return n / d if d else None


recommended = [r for r in rows if r["recommended"]]
verified = [r for r in recommended if r["hard"] is not None]
actions = [r for r in rows if r["action"]]
metrics = {
    "recommendation_rate": ratio(len(recommended), len(rows)),
    "constraint_rate": ratio(sum(r["hard"] is True for r in verified),
                             len(verified)),
    "constraint_coverage": ratio(len(verified), len(recommended)),
    "fulfillment_per_action": ratio(
        sum(r["fulfilled"] is True for r in actions), len(actions)),
    "fulfillment_unknown_rate": ratio(
        sum(r["fulfilled"] is None for r in actions), len(actions)),
    "end_to_end_fulfillment": ratio(
        sum(r["fulfilled"] is True for r in rows), len(rows)),
}


def asi_bounds(scores, weights):
    from math import isclose
    assert len(scores) == len(weights) == 6
    assert all(w >= 0 for w in weights) and isclose(sum(weights), 1)
    assert all(s is None or 0 <= s <= 1 for s in scores)
    known = [(s, w) for s, w in zip(scores, weights) if s is not None]
    coverage = sum(w for s, w in known)
    lower = 100 * sum(s * w for s, w in known)
    upper = min(100, lower + 100 * max(0, 1 - coverage))
    return round(coverage, 6), round(lower, 6), round(upper, 6)


assert metrics["recommendation_rate"] == 0.75
assert metrics["constraint_rate"] == 0.5
assert metrics["constraint_coverage"] == 2 / 3
assert metrics["fulfillment_per_action"] == 0.5
assert metrics["fulfillment_unknown_rate"] == 0.5
assert metrics["end_to_end_fulfillment"] == 0.25
assert asi_bounds([1, 1, 1, None, None, None], [1/6]*6) == (0.5, 50, 100)
assert asi_bounds([1]*6, [1/6]*6) == (1, 100, 100)
assert ratio(0, 0) is None
print(metrics)
print("9 synthetic assertions passed.")
```

本算例中推荐率为 75%，硬约束满足率为 50%，核验覆盖率为 66.7%；行动后已核验履约率为 50%，另有 50% 行动的履约状态未知。端到端已核验履约率为 25%。这不是实际商业表现，未知结果不能用于证明真实失败率。

## 9. 研究设计：四类待验证实验

以下为拟议实验，不是已完成的作者实测。实验应同时记录拒答、无需执行、用户取消、系统失败及尚未观测到结果等状态。正式研究应预注册主要指标、最小效应、样本量及排除条件；涉及真实交易先使用沙盒或用户明确授权的低风险任务。

| 实验 | 对照条件 | 主要指标 | 关键控制 |
| --- | --- | --- | --- |
| H1：记忆影响 | 无相关记忆、正向经历、负向经历、更新后的偏好 | 目标推荐率、约束满足率 | 账号、模型、任务、地区、记忆是否实际生效 |
| H2：任务知识 | 普通介绍、FAQ、结构化属性、场景化知识 | 属性准确率、适配与行动路径识别率 | 同等事实、证据及检索条件 |
| H3：接入能力 | 网页、电话、网页操作、业务 API | 任务成功率、重复操作、耗时、人工接管 | 相同业务目标、权限及真实状态 |
| H4：主动服务 | 定时触发、状态触发、无触发对照 | 需求相关性、提醒错误率、用户控制 | 观察周期、事件记录、通知及授权设置 |

对 H1，令 $`Y_b`$ 为是否推荐目标品牌的二元变量，对预注册的一组实验条件（1）与基准条件（0）比较随机分配后的平均差异：

```math
\widehat{\Delta}_b=\overline{Y}_{b,1}-\overline{Y}_{b,0}
```

没有随机分配或充分控制混杂时，该差异仅为描述性关联。多条件比较应预先指定主要对比并处理多重检验。正式测试应独立管理账号间记忆污染、搜索索引更新时间、平台版本更新及重复任务相关性。配对二元数据可以考虑 McNemar 检验，账号与任务聚类可考虑按分组重采样。H2 可先做固定知识输入实验，再单独评估开放网页检索；H3 不应为了比较工具而移除必要授权；H4 不应仅以品牌出现次数评价主动服务。

建议保存匿名任务标识、观测时间、版本、权限、预期结果、实际输出、证据与履约状态；严禁将私人记忆内容或客户数据直接纳入公开实验材料。

## 10. 品牌资产与商业价值

Personal Agent 可能使品牌认知竞争与任务适配竞争同时存在。真实用户体验可能影响长期偏好，公开知识与可信证据影响生成式认知，实际商业能力影响任务执行。这三者互相影响，但不是已验证的固定因果链。

自然推荐、付费赞助、零售媒体（Retail Media）、联盟佣金与智能体执行应独立归因。GEM 若用于描述生成式引擎中的付费商业传播，也不等于 GEO 或 AEO。不能把商品 Feed 接入解释为广告购买，不能把所有智能体辅助订单计入优化增量。

本文使用增量贡献利润与成本节约评价投入回报：

```math
\mathrm{ROI}=\frac{\Delta GP+\Delta CS-C}{C},\qquad C>0
```

其中 $`\Delta GP`$ 为相对于反事实基准的增量贡献利润（不含重复计入的节约项），$`\Delta CS`$ 为独立核验的成本节约，$`C`$ 为同一期间的新增建设与运营成本。建设成本需按合理期间分摊，履约失败、退款、人工处理成本应计入相应业务口径。

例如，假设某月相对于对照组增加 30 笔已履约订单，每笔贡献利润 200 元，另有经核验的成本节约 1,000 元，当月新增成本 8,000 元，则净增量收益为 -1,000 元，ROI 为 -12.5%。这组数字是模拟算例，不是客户项目、平台表现或收益预测。真实研究应考虑季节、同期营销、跨渠道替代与用户自选择。

## 11. 企业实践与未来研究

企业可以按业务风险与可验证收益逐步建立能力，而不是将开发独立 Agent 或接入某一协议当作必经路径。

| 场景 | 建设重点 | 验收对象 |
| --- | --- | --- |
| 本地生活 | 门店身份、实时服务、预约及客服 | 正确门店、明确预约结果 |
| 零售与跨境 | 商品标识、区域 Offer、物流和退款 | 库存、总价、实际交付 |
| B2B | 技术参数、资质、交期与报价条件 | 合格询价、人工承接 |
| SaaS 与企业服务 | 功能边界、授权、API、异常处理 | 正确操作、审计和恢复 |

未来值得检验的研究方向包括：记忆更新是否改变真实商业选择；场景化知识能否减少约束误判；业务接口在控制供给质量后能否降低任务摩擦；原生商业目录与公开信源的互补性；主动服务是否提高用户效用而非商业干扰；跨平台交易归因与安全治理。

## 12. 局限与结论

本文以公开资料和第三方体验为证据，没有独立完成上述纵向、对照或交易实验。产品公告受开放范围、时间、账户及权限限制；协议文档并不能证明生产端接入。六维可服务性、任务统计和 ROI 模型是分析工具，不是平台内部算法，也尚未验证其跨行业预测能力。

从 GEO 到 AEO 的关键不是更换营销术语，而是扩大企业研究对象：从内容进入生成式认知体系，延伸至真实业务能力如何支持用户委托任务。企业应改善真实供给及事实表达，在授权和安全边界内减少执行摩擦，最后以独立核验的任务完成、用户效用与商业增量进行评价。

## 参考文献

[1] Beijing Daily (北京日报). 豆包“上新” 个人AI助力“小豆”开启公测. 2026-11-24. [Beijing municipal government portal](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202611/t20261124_4957049.html).

[2] National Business Daily (每日经济新闻). “小豆”公测、千问Go对标竞速：实测从“聊天”到“主动办事”，个人AI助理规模化仍存关卡. 2026-11-26. [Report](https://m.nbd.com.cn/articles/2026-11-26/4659127.html).

[3] OpenAI. Introducing dots. 2026-09-29. [Announcement](https://openai.com/index/introducing-dots/).

[4] Meta. Introducing Muse: The World's First Personal AI Agent Built for Everyone. 2026-09-08. [Announcement](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/).

[5] Google. Manage your tasks & workflows in Gemini Apps. [Help documentation](https://support.google.com/gemini/answer/17094507?hl=en).

[6] Alibaba Group. 阿里巴巴集團公佈2026年9月份季度業績及截至2026年9月30日止六個月中期業績. 2026-11-19. [Corporate announcement](https://www.alibabagroup.com/zh-HK/document-2060147792046718976).

[7] IT之家. 微信 AI 助手“小微”灰度上线，可通过文字或语音对话操作微信原生功能. 2026-06-20. [Report](https://www.ithome.com/0/966/534.htm).

[8] Aggarwal, P., et al. GEO: Generative Engine Optimization. KDD 2024. [arXiv:2311.09735](https://arxiv.org/abs/2311.09735); [DOI:10.1145/3637528.3671900](https://doi.org/10.1145/3637528.3671900).

[9] Maharana, A., et al. Evaluating Very Long-Term Conversational Memory of LLM Agents. ACL 2024. [ACL Anthology](https://aclanthology.org/2024.acl-long.747/).

[10] Wu, D., et al. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. ICLR 2025. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html); [arXiv:2410.10813](https://arxiv.org/abs/2410.10813).

[11] Wu, D., et al. LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues. 2026 preprint (work in progress). [arXiv:2605.12493](https://arxiv.org/abs/2605.12493).

[12] Yao, S., et al. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629).

[13] Zhou, S., et al. WebArena: A Realistic Web Environment for Building Autonomous Agents. ICLR 2024. [arXiv:2307.13854](https://arxiv.org/abs/2307.13854).

[14] Xie, T., et al. OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments. NeurIPS 2024. [arXiv:2404.07972](https://arxiv.org/abs/2404.07972).

[15] Yao, S., Shinn, N., Razavi, P., and Narasimhan, K. τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. 2024. [arXiv:2406.12045](https://arxiv.org/abs/2406.12045).

[16] AI新榜 (NewRank). 让小豆做了72小时私人助理，我体验到了当老板的快乐. 2026-11-27. [Third-party experience report](https://cp.newrank.cn/article/detail/34872).

[17] Model Context Protocol. Tools specification, 2026-07-28 revision. [Specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

[18] A2A Protocol. Agent2Agent Protocol Specification. [Specification](https://a2a-protocol.org/latest/specification/).

[19] OpenAI and Stripe. Agentic Commerce Protocol. [Specification repository](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol).

[20] Google. Getting started with Universal Commerce Protocol on Google. [Developer documentation](https://developers.google.com/merchant/ucp).

[21] Google Cloud. Announcing Agent Payments Protocol (AP2). 2025. [Announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol).

[22] OpenAI. Powering Product Discovery in ChatGPT. 2026-03-24. [Announcement](https://openai.com/index/powering-product-discovery-in-chatgpt/).

[23] OpenAI Developers. Agentic Commerce: Partner Playbook Overview. [Developer documentation](https://developers.openai.com/commerce/guides/overview).

[24] Wen, Q., Liu, Y. S., Liu, X., Jiao, D., Yang, B., Wu, J., and Tang, Z. SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents. EMNLP 2026, pp. 13887–13927. [ACL Anthology](https://aclanthology.org/2026.emnlp-main.603/); [DOI:10.18653/2026.emnlp-main.603](https://doi.org/10.18653/2026.emnlp-main.603).

[25] Barres, V., Dong, H., Ray, S., Si, X., and Narasimhan, K. R. (2026). τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment. ICML 2026, PMLR 306, 6736–6782. [Proceedings](https://proceedings.mlr.press/v306/barres26a.html).

[26] Shi, Q., Zytek, A., Razavi, P., Narasimhan, K. R., and Barres, V. (2026). τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. ICML 2026, PMLR 306, 112443–112471. [Proceedings](https://proceedings.mlr.press/v306/shi26ah.html).

在线资料核验日期：2026-12-04。产品与协议文档会更新，引用其公开能力不代表全量开放或作者独立实测。

---

## About the Author | 关于作者

秋鲸（Quinn），生成式AI与智能商业研究者，长期关注人工智能、智能体生态、品牌战略与智能增长。

[GitHub — 秋鲸 Quinn](https://github.com/QiujingQuinn) · [秋鲸研究文库](https://github.com/QiujingQuinn/qiujing-research)

## 著作权声明

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

本文为秋鲸个人公开研究文章。引用请注明作者、文章标题、所引用版本、发布日期及原文链接。未经授权不得擅自转载或用于商业用途，法律及平台条款另有规定的除外。公开阅读不代表授予开源许可；第三方资料权利归各自权利人所有。

