# AI 引用不等于 AI 推荐：从 Citation Selection 到 Citation Absorption 的 GEO 机制与商业决策评估

**作者：秋鲸 Quinn**

[English](./ai-citations-and-recommendations.en.md)

## 摘要

随着生成式搜索（Generative Search）、检索增强生成（Retrieval-Augmented Generation，RAG）及 Personal Agent 的发展，企业正在逐步将 AI 搜索可见性纳入品牌营销与智能增长体系。然而，相当一部分 GEO（Generative Engine Optimization，生成式引擎优化）实践仍以引用次数、引用链接数量、品牌提及率作为主要效果评价依据。

这种评价方式存在一个根本性问题：**信息被检索、页面被引用、内容与答案形成可核验证据关系、品牌被提及、品牌被推荐以及用户产生商业行为，是不同性质的事件。**

2026 年公开的《From Citation Selection to Citation Absorption》研究揭示了生成式搜索中引用广度与内容吸收深度之间的差异。同期针对中文生成式搜索的实证研究，以及关于模型先验知识、检索机制与引用归因的研究，也为重新理解 GEO 效果评价提供了重要依据。

本文结合 GEO、RAG、引用归因、实体识别及生成式推荐相关研究，分析 Citation Selection（引用选择）与 Citation Absorption（引用吸收）的机制差异，提出面向企业商业决策的 **Citation–Absorption–Mention–Recommendation（CAMR）分层评估模型**，构建基于 Claim–Evidence Mapping 的事实级引用审计方法、跨平台多轮采样方案与企业内容优化体系。

本文的核心观点是：企业 GEO 不应仅追求成为 AI 的信息来源，而应在事实准确、证据充分及用户需求匹配的前提下，推动企业知识进入答案构建、候选比较与决策过程。CAMR 属于本文提出的工程化研究框架；文中公开研究数据与模拟示例、待验证实验方案分别标注，不将观察性证据等同于因果贡献。

**关键词：** GEO；Citation Selection；Citation Absorption；AI Citation；RAG；Entity Resolution；Brand Mention；AI Recommendation；Claim–Evidence Mapping；Personal Agent

---

## 一、问题定义：为什么 AI 引用量不能直接代表 GEO 效果

### 1.1 从搜索结果排名到生成式答案参与

传统 SEO 以网页发现、搜索结果呈现及用户访问为重要研究对象，企业通常通过排名、搜索曝光、点击率、自然流量和转化率评价效果。

生成式搜索改变了这一逻辑。用户不仅可以获得网页链接，还可以获得综合答案、产品比较、品牌推荐、服务建议甚至行动方案。网页在这一过程中可能承担背景知识提供、事实证明、候选比较、购买或咨询入口等不同角色。它们都可能表现为一个引用链接，但对品牌经营产生的价值并不相同。

| 研究维度 | 传统 SEO 的典型关注点 | 生成式搜索 GEO 的新增关注点 |
|---|---|---|
| 核心对象 | 网页、关键词、实体 | 实体、事实、证据与答案 |
| 信息入口 | 搜索结果列表 | 综合答案、交互界面及来源链接 |
| 竞争维度 | 网页排名及点击 | 信息贡献及候选实体呈现 |
| 可见性形式 | 搜索结果曝光 | 引用、提及、推荐、商业卡片 |
| 内容作用 | 获取点击、提供信息 | 参与答案构建与决策 |
| 用户决策 | 用户阅读、比较 | AI 辅助筛选、比较与判断 |
| 商业路径 | 曝光、访问、转化 | 认知、推荐、行动、交易 |
| 效果测量 | 排名、曝光、流量 | 多轮概率分布与分层测量 |

两者并不是相互排斥的技术体系。传统 SEO 的可发现性、可访问性和内容质量仍然是 GEO 的重要基础。GEO 增加的是对企业内容如何参与生成式答案和用户决策的研究。

### 1.2 一个典型的 GEO 评价误区

假设一家工业视觉检测设备企业发布《工业视觉检测技术原理与应用指南》。用户询问：

> 制造企业如何选择工业视觉检测设备供应商？

AI 引用该企业官网解释技术原理，但最终推荐的供应商全部来自其他品牌。

| 事件 | 是否发生（假设场景） |
|---|---|
| 企业网页出现于引用列表 | 是 |
| 企业网页支持答案中的技术知识 | 是 |
| 企业品牌出现在答案正文 | 否 |
| 企业成为候选供应商 | 否 |
| 企业获得推荐 | 否 |
| 企业获得商业线索 | 未知 |

企业提供了有价值的行业知识，却没有进入本次供应商选择过程。本文将信息贡献与可观察品牌决策价值之间的这种脱节称为**商业归因断层（Commercial Attribution Gap）**。它是本文提出的诊断概念，不是已经确立的行业标准，也不是严格的因果归因结论。

这种引用仍可能带来官网访问、专业认知或长期品牌积累，只是不能直接计为品牌推荐成果。

### 1.3 GEO 需要回答的三个问题

第一，AI 是否能够发现企业的信息？第二，企业信息与答案是否存在可核验的事实支持关系？第三，这些信息是否支持企业进入用户的候选决策？

第一个问题属于可发现性研究；第二个问题属于内容贡献与证据归因研究；第三个问题进一步进入品牌经营与商业增长研究。三个问题需要分别建立指标，而不是由一个引用率代替。

---

## 二、相关研究：从可见性评价到答案贡献评价

### 2.1 GEO 基础研究：Visibility 不只是引用次数

Aggarwal 等人在 KDD 2024 发表的《GEO: Generative Engine Optimization》中，以生成式引擎中的内容可见性为研究对象，并讨论位置调整词数（Position-Adjusted Word Count）、主观印象（Subjective Impression）等指标。[1]

该研究已经将答案中的信息贡献、位置及用户感知纳入可见性评价，而不只是统计来源链接。不过，企业品牌推荐、线索及交易并不是其完整的下游评价对象。学术意义上的 GEO Visibility 与企业营销意义上的 GEO Performance 之间，仍需建立更细致的测量体系。

### 2.2 引用存在不代表引用正确

Liu、Zhang 与 Liang 在《Evaluating Verifiability in Generative Search Engines》中人工评价了当时四种生成式搜索引擎。[2]

| 评价指标 | 论文报告的结果 |
|---|---:|
| 生成句子获得引用完整支持的比例 | 51.5% |
| 引用支持对应句子的比例 | 74.5% |

这两个数字属于 2023 年的特定实验样本，不能视为当前所有平台的准确率。其研究价值在于明确区分引用覆盖与引用正确性。

Gao 等人提出 ALCE（Automatic LLMs' Citation Evaluation）基准，从答案流畅性、正确性及引用质量等方面评价带引用的长文本生成，为自动引用审计提供了方法基础。[3]

### 2.3 引用正确也不代表模型真实依赖该来源

Wallat 等人在《Correctness is not Faithfulness in RAG Attributions》中进一步区分：[4]

| 概念 | 核心问题 |
|---|---|
| Citation Correctness | 引用来源能否支持对应陈述？ |
| Citation Faithfulness | 模型生成陈述时是否真实依赖该来源？ |

模型可能依据先验知识生成陈述，再关联能够支持它的文档。事实与来源即使完全一致，也未必具有真实因果依赖。论文将这一现象讨论为事后合理化（Post-rationalization），其特定实验条件下不忠实引用的比例最高可达 57%。

因此，**事实支持、观察性信息贡献与因果贡献应当分别研究。** 企业不能凭答案与官网内容一致就认定官网改变了 AI 的判断。

### 2.4 研究进展与证据边界

| 研究 | 时间 | 主要研究对象 |
|---|---|---|
| GEO: Generative Engine Optimization [1] | 2024 | 生成式可见性 |
| Evaluating Verifiability in Generative Search Engines [2] | 2023 | 引用正确性与完整性 |
| ALCE [3] | 2023 | 自动引用评价 |
| Correctness is not Faithfulness in RAG Attributions [4] | 2024 预印本 | 引用忠实性 |
| C-SEO Bench [5] | 2025 | 内容优化竞争与泛化 |
| Don't Measure Once [6] | 2026.04 | 重复测量与波动 |
| From Citation Selection to Citation Absorption [7] | 2026.04 | 引用选择与吸收 |
| What Do Chinese-Language Generative Search Engines Cite and Surface? [8] | 2026.07 | 中文信源与实体呈现 |
| What Drives AI Citations? [9] | 2026.10 | 检索、内容及模型知识 |
| Diagnosing and Repairing Citation Failures [10] | 2026.11 修订 | 引用失败诊断与定向优化 |

其中多项 2026 年研究仍以预印本形式公开。论文的样本规模、数据采集方式、模型版本及评价口径存在差异，不能将其结论简单拼接为商业平台的统一排序算法。

---

## 三、Citation Selection 与 Citation Absorption：引用选择与内容吸收的机制差异

### 3.1 生成式搜索不是单一排序系统

```mermaid
graph TD
    A["用户 Query"] --> B["意图识别"]
    B --> C["Query Rewrite"]
    B --> D["模型先验知识"]
    B --> E["用户上下文"]
    C --> F["Retrieval 信息检索"]
    F --> G["Reranking 候选重排序"]
    G --> H["Context Construction"]
    H --> I["答案构建与候选判断"]
    D --> I
    E --> I
    I --> J["引用归因与展示"]
    H --> J
    I --> K["实体呈现"]
    I --> L["推荐决策"]
    J --> M["最终回答"]
    K --> M
    L --> M
```

该图是研究用抽象架构，不代表任何具体商业平台公开的内部实现。不同系统可能交替执行检索、生成、工具调用、引用归因和决策。

Google 官方文档说明，AI Overviews 与 AI Mode 可能采用 Query Fan-out，围绕问题的多个子主题分别开展搜索。[11]

例如，用户希望寻找支持东南亚多个电商平台、预算有限且具有库存同步能力的 ERP 系统，系统可能需要分别回答：

| 子问题 | 信息任务 |
|---|---|
| 有哪些 ERP 产品 | 候选实体发现 |
| 支持哪些东南亚平台 | 产品能力验证 |
| 是否支持库存同步 | 功能约束匹配 |
| 是否适合中小企业 | 使用场景匹配 |
| 收费方式与成本 | 商业条件比较 |
| 是否提供当地支持 | 区域服务验证 |
| 不同产品有什么差异 | 候选方案比较 |

企业网页被引用，可能只是因为它回答了其中一个子问题，并不意味着该企业满足整个采购需求。

### 3.2 Citation Selection：引用选择

从工程角度，可以将引用相关过程拆为以下观察对象：

| 阶段 | 英文术语 | 核心问题 |
|---|---|---|
| 信息发现 | Discovery | 系统是否具备发现内容的条件 |
| 信息检索 | Retrieval | 内容是否进入候选检索结果 |
| 候选排序 | Reranking | 内容在候选集合中的排序 |
| 上下文选取 | Context Selection | 内容是否进入生成上下文 |
| 引用归因 | Citation Attribution | 来源是否关联到具体陈述 |
| 引用展示 | Citation Display | 来源是否最终展示给用户 |

闭源平台通常只向研究者提供最终答案和部分来源。部分公开接口可以额外提供搜索记录，但不能假定每个平台都能观察全部阶段。

网页没有出现在最终引用列表中，不代表一定没有被检索；网页出现在引用列表中，也不能还原其内部排序、注意力权重或生成过程。这是 GEO 研究中的**部分可观测性（Partial Observability）**问题。

### 3.3 Citation Absorption：引用吸收

Zhang Kai、He Xinyue 与 Yao Jingang 于 2026 年 4 月公开的《From Citation Selection to Citation Absorption: A Measurement Framework for Generative Engine Optimization Across AI Search Platforms》提出双阶段测量框架。[7]

| 研究数据维度 | 数量 |
|---|---:|
| 受控 Prompt | 602 |
| 平台分组 | 3 |
| 有效搜索层引用记录 | 21,143 |
| 引用级特征记录 | 23,745 |
| 成功抓取的引用页面记录 | 18,151 |
| 提取特征维度 | 72 |

这些属于论文不同分析层的数据记录数，不应视为同一层级下逐步减少的独立网页数量。论文涉及 ChatGPT、Google AI Overview/Gemini 和 Perplexity。

Absorption 在这里不是模型重新训练或永久记忆网页，而是来源在特定回答中的观察性贡献。本文从企业审计角度进一步区分以下形态：

| 吸收形式 | 典型表现 |
|---|---|
| Definition Absorption | 概念定义进入答案 |
| Fact Absorption | 参数、公司信息等事实进入答案 |
| Evidence Absorption | 研究数据、检测结果等进入答案 |
| Structural Absorption | 比较框架或组织结构与答案对应 |
| Procedural Absorption | 操作步骤与实施流程进入答案 |
| Decision-oriented Absorption | 与候选比较相关的事实或依据进入答案 |

这些类型属于本文的工程化分类，并非原论文的统一分类标准。对语义、结构或事实的观察性匹配仍需要证据核验；它不能独立证明真实的模型依赖。

### 3.4 引用广度与吸收深度的背离

根据论文 [7] v2 的第 1 节及第 8 节：

| 研究平台分组 | 平均每 Prompt 引用数 | 成功抓取引用记录 | 平均 Influence Score |
|---|---:|---:|---:|
| ChatGPT | 6.88 | 3,323 | 0.2713 |
| Google | 12.06 | 6,385 | 0.0584 |
| Perplexity | 16.35 | 8,443 | 0.0646 |

这组数据体现了 Citation Breadth 与 Citation Depth 可以呈现不同的排序：引用数量最多的平台，并不是该研究中平均影响力代理指标最高的平台。

但 Influence Score 不能用于直接评价各平台事实准确率、推荐质量或商业转化能力。平台引用呈现方式、答案长度、抓取成功率和采样分布都可能影响这一比较。论文报告的均值也不等于每个 Query 上都存在相同差异。

### 3.5 Citation Influence Score 的计算逻辑

原论文 [7] 式（2）的观察性代理指标为：

$$
I_i=0.20F_i+0.15P_i+0.20C_i+0.25T_i+0.20N_i
$$

其中：

| 变量 | 含义 |
|---|---|
| `I_i` | 第 `i` 个引用记录的影响力代理得分 |
| `F_i` | 引用频次归一化得分 |
| `P_i` | 首次出现位置得分 |
| `C_i` | 答案段落覆盖比例 |
| `T_i` | TF-IDF 余弦相似度 |
| `N_i` | Bigram 与 Trigram 平均重合度 |

$$
F_i=\min\left(\frac{\mathrm{ref\_count}_i}{3},1\right)
$$

$$
P_i=1-\mathrm{first\_position\_ratio}_i
$$

$$
N_i=\frac{\mathrm{bigram\_overlap}_i+\mathrm{trigram\_overlap}_i}{2}
$$

此处的 $C_i$ 是原论文段落覆盖变量，不同于后文 CAMR 的 Citation 二元事件 $C$。

该公式权重为研究者定义的评价参数，并非平台内部算法。词汇相似性不等同于事实蕴含，引用位置也不一定代表真实决策权重。

由于引用频次、位置及文本重合已经参与得分定义，再使用这些组成变量解释同一得分时，不能将其解释为独立发现的因果因素。这是构建 GEO 指标时必须避免的循环论证。

---

## 四、引用吸收之后：品牌实体为什么没有进入推荐结果

### 4.1 通用知识与实体关联知识

企业内容通常包含通用知识（General Knowledge）以及与特定企业或产品相关的实体关联知识（Entity-linked Knowledge）。

以虚构的工业设备品牌为例：

**内容 A：** 工业视觉检测系统通过图像采集、特征识别及缺陷分类实现自动化质量检测。

**内容 B：** A 品牌 X 系列工业视觉检测系统面向高速包装生产线，支持多相机同步采集。其适用性需通过规格书及项目测试条件验证。

| 维度 | 内容 A | 内容 B |
|---|---|---|
| 通用知识 | 有 | 有 |
| 品牌实体 | 无 | 有 |
| 产品实体 | 无 | 有 |
| 场景边界 | 宽泛 | 明确 |
| 产品属性 | 无特定产品属性 | 有 |
| 证据入口 | 无 | 有待核验的证据入口 |
| 决策支持 | 有限 | 更具体 |

内容 A 可以支持技术知识回答，却没有为目标品牌建立明确的候选条件。内容 B 将技术属性与实体、场景及证据建立关联，提供了更具体的比较基础。实际证据是否充分，仍需核验规格书及测试报告。

这一问题与实体解析（Entity Resolution）、实体身份层（Entity Identity Layer）及实体治理（Entity Governance）直接相关：实体解析解决“是谁”，实体治理解决“关于它的事实如何持续维护”，引用吸收与推荐审计则研究这些事实如何出现在答案和决策之中。

### 4.2 中文生成式搜索的品牌呈现问题

2026 年 7 月公开的《What Do Chinese-Language Generative Search Engines Cite and Surface? A Large-Scale Empirical Study》覆盖四个中文生成式搜索平台、八个 Web/App 界面、614 个 Query，每个 Query–平台–界面组合重复三次。研究由 214,119 条原始记录构建出 160,860 条清洗后的引用级记录。[8]

该研究报告，在其定义的引用候选品牌样本中，品牌呈现选择率为 8.3%；在含有联系方式的检索来源中，12.4% 向答案贡献了联系方式；约 13% 的品牌呈现无法与当时的引用池匹配。

8.3% 并非中文 AI 平台的统一品牌推荐率。未能与引用池匹配也不能直接证明品牌来自训练数据，仍可能存在未展示来源、抓取差异或实体识别误差。

这些结果说明，引用中的品牌与答案中呈现的品牌不是同一个集合，App 与 Web 也需要分别测量。

### 4.3 模型先验知识与其他信息路径

Chen 与 Koudas 的 2026 年研究使用两个商业市场的 158,099 条答案及 468,037 条引用记录，研究对象包括 ChatGPT、Gemini 和 Perplexity。[9]

其同站比较提示，页面标题及正文与问题的语义匹配值得重视，而 FAQ、结构化数据等特征的跨站关联未必能在同站比较中保持。研究还通过控制实验讨论品牌名称对产品排序的影响。

因此，品牌可能通过检索进入候选集合，也可能通过先验知识、用户上下文及其他平台数据进入候选集合。

```mermaid
graph TD
    A["用户需求"] --> B["候选构建与决策"]
    C["模型先验知识"] --> B
    D["Web 检索与证据"] --> B
    E["原生商品和服务数据"] --> B
    F["用户记忆与历史上下文"] --> B
    G["授权工具及知识库"] --> B
    B --> H["候选实体筛选"]
    H --> I["属性验证与约束比较"]
    I --> J["推荐或排除"]
```

这一抽象模型不是具体平台的真实架构图，也不意味着所有平台都具备相同的数据入口。

### 4.4 品牌提及不等于品牌推荐

| 答案表现（示例） | 品牌提及 | 推荐判定 |
|---|---|---|
| A 品牌成立于某年 | 是 | 非推荐 |
| A 品牌是该行业的参与者 | 是 | 非推荐 |
| A 与 B 均提供相关产品 | 是 | 仅比较，除非明确表示适用 |
| A 不支持指定功能，不适合本次需求 | 是 | 排除 |
| 如果接受某项限制，可以考虑 A | 是 | 有条件推荐 |
| 综合需求，建议优先考虑 A | 是 | 明确优先推荐 |
| A 存在尚未核实的质量争议 | 是 | 非推荐，风险提示 |
| 可通过以下入口购买 A 产品 | 是 | 结合语境判断，不自动算推荐 |

品牌名称出现的位置、语义角色和适用条件决定了其实际价值。负面评价、风险提示及不适用说明不能被当成正向 GEO 成果。

---

## 五、原创研究框架：CAMR 分层评估模型

### 5.1 CAMR 工作定义

本文提出 CAMR Framework（Citation–Absorption–Mention–Recommendation Framework），作为面向企业 GEO 的分层审计与测量方法。它不是现有学术界统一标准，也不是商业 AI 平台的内部算法。

| 层级 | 英文名称 | 观察对象 |
|---|---|---|
| C | Citation | 指定企业相关信源是否被可见引用 |
| A | Observed Absorption | 被引用的指定信源能否支持答案事实 |
| M | Mention | 目标品牌、产品或服务是否在答案正文中出现 |
| R | Recommendation | 目标实体是否被答案表达为正向候选方案 |

A 表示可观察的证据支持代理变量，不是对真实因果吸收的直接测量；R 是回答表达的正向推荐事件（即使该推荐不满足真实约束也记录其发生），尚不代表推荐正确，推荐质量由 EGRR 等指标单独评价。

对于商品卡片等非文本界面，可另外建立 Card Mention 和 Card Recommendation 字段，不能把卡片曝光自动等同于正文推荐。付费广告与自然候选亦应分账。

```mermaid
graph TD
    A["Discovery 信息发现"] --> B["Retrieval 信息检索"]
    B --> C["Citation 可见引用"]
    B --> D["答案事实与证据"]
    C -. 审计映射 .-> D
    D --> E["Mention 实体呈现"]
    D --> F["Recommendation 推荐"]
    G["先验知识和其他数据"] --> E
    G --> F
    H["用户上下文"] --> F
    F --> I["Action 行动"]
    I --> J["Conversion 转化"]
    C --> K["来源访问"]
    K --> J
```

图中箭头表示可能的信息或价值路径，不表示必然因果关系。来源访问可以不经过品牌推荐而产生价值；品牌推荐也可能不伴随指定企业信源的可见引用。

### 5.2 从单一漏斗转向事件状态模型

对每一次有效回答与目标实体，记录四个事件：

$$
Z_{i,b}=(C_{i,b},A_{i,b},M_{i,b},R_{i,b})
$$

C、M、R 为二元状态，无法判断时记为 NA；A 只在指定企业信源有可见引用时评价，无引用或证据不可核验时记为 NA。0 表示经过相应核验未观察到事件，而非未采集数据。

| 状态 | C | A | M | R | 解释 |
|---|---:|---:|---:|---:|---|
| S1 | 1 | 0 | 0 | 0 | 有引用，未找到有效事实支持 |
| S2 | 1 | 1 | 0 | 0 | 支持通用知识，品牌未出现 |
| S3 | 1 | 1 | 1 | 0 | 内容支持与品牌呈现同时发生，但未推荐 |
| S4 | 1 | 1 | 1 | 1 | 四个观察事件均发生 |
| S5 | 0 | NA | 1 | 1 | 推荐发生，无指定信源可见引用 |
| S6 | 0 | NA | 1 | 0 | 品牌呈现，未推荐 |
| S7 | 1 | 1 | 1 | 0 | 品牌被明确排除，需另记 RX |
| S8 | 0 | NA | 0 | 0 | 未发现目标品牌相关可见性 |
| S9 | 1 | NA | 1 | 1 | 引用及推荐发生，但证据无法核验 |

S3 与 S7 的二元状态相同，语义立场不同，需要单独记录 Recommendation Stance。

当 M、R 均以正文为观察范围时，正向推荐必须指向可识别实体，因此 R=1 应满足 M=1。若推荐只出现在商业卡片而不在正文中，应使用独立卡片字段。

S4 的四个事件同时出现，也不能证明企业信源导致了推荐。

### 5.3 CAMR 商业价值矩阵：内容吸收深度 × 品牌决策参与度

**矩阵目的：** 对具有明确候选选择意图的 Query，诊断已获得可见引用的企业内容，是否同时具备信息支持与品牌决策参与能力。

#### 5.3.1 坐标轴定义

设 $\Omega_b$ 为某品牌在同一平台、Query 类型及时间窗口内，同时满足以下条件的回答集合：具有明确候选选择意图、指定企业信源被引用（C=1）、吸收等级 L 与推荐状态 R 均已完成核验。

两个坐标轴都使用同一个样本集合 $\Omega_b$，避免将条件吸收率与全部回答的推荐率混在同一矩阵中。

- **横轴 X：品牌决策参与度（Brand Decision Participation），从左向右由低到高。** 使用该集合中的正向推荐率作为操作化指标，不将普通提及或明确排除计入正向参与。
- **纵轴 Y：可观察内容吸收深度（Observed Absorption Depth），从下向上由低到高。** 使用 A0–A4 吸收等级的归一化均值作为操作化代理。每条回答取指定信源中已核验且可确定的最高吸收等级，研究时另行保留各等级分布，以免单一最高等级掩盖其他弱引用。

$$
X_b=\frac{\sum_{i\in\Omega_b}R_{i,b}}{|\Omega_b|}
$$

$$
Y_b=\frac{\sum_{i\in\Omega_b}L_{i,b}}{4|\Omega_b|},\qquad L_{i,b}\in\{0,1,2,3,4\}
$$

其中 $L$ 为第六节定义的有序吸收等级。等间距归一化只是工程化可视化约定，不代表等级间具有经实证验证的等量商业价值。若只使用二元 A，也可用同集合的 A=1 比例替代 Y，并应将纵轴改名为“内容支持率”，不得仍称为深度。

#### 5.3.2 CAMR 四象限坐标图

下图以品牌决策参与度为横轴 X、可观察内容吸收深度为纵轴 Y。横轴由左向右递增，纵轴由下向上递增；以下二维矩阵以原生 Markdown 表格呈现四个象限。图示采用 X=0.5、Y=0.5 的示意阈值，0.5 表示高低分界，而不是数学坐标原点。图中不绘制未经实际测量的品牌数据点。

| 内容吸收深度 Y / 品牌决策参与度 X | 低 X（0–0.5，不含 0.5） | 高 X（0.5–1） |
|---|---|---|
| **高 Y（0.5–1）** | **Q2 知识贡献型** | **Q1 决策贡献型** |
| **低 Y（0–0.5，不含 0.5）** | **Q3 弱贡献型** | **Q4 弱证据关联推荐型** |

*图：CAMR Commercial Value Matrix（本文提出的观察性诊断框架）。*

| 象限 | 位置 | 横轴 X：品牌决策参与度 | 纵轴 Y：内容吸收深度 |
|---|---|---|---|
| Q1 决策贡献型 | 右上 | 高 | 高 |
| Q2 知识贡献型 | 左上 | 低 | 高 |
| Q3 弱贡献型 | 左下 | 低 | 低 |
| Q4 弱证据关联推荐型 | 右下 | 高 | 低 |

#### 5.3.3 象限诊断与商业策略

| 象限 | 典型表现 | 优化重点 |
|---|---|---|
| Q1 右上 | 企业内容具有较强证据支持，同时较多出现正向推荐 | 验证推荐理由、稳定性与商业增量 |
| Q2 左上 | 企业知识较多进入答案，但品牌较少进入候选决策 | 建立真实的实体、属性、场景与证据关联 |
| Q3 左下 | 企业被引用，但有效信息贡献与品牌参与均较低 | 改善需求匹配、事实密度和内容质量 |
| Q4 右下 | 企业常获推荐，但本次指定引用的内容支持较弱 | 检查其他来源、先验知识、原生数据及推荐理由 |

Q4 不一定是错误推荐，也不能认定推荐依赖其他来源。它表示在指定信源的可观察证据范围内，推荐与吸收深度之间存在需要进一步研究的差异。

高低阈值应事先登记，并结合行业基线、采样窗口及业务目标设定。例如研究示意可设 X、Y 的分界均为 0.5（等于阈值归入高区）；正式实验必须通过先导样本检验其适用性，不能将 0.5 当作行业标准。若预设阈值不是 0.5，实际判定应使用预先登记的阈值，而不是直接使用此等分示意矩阵。

**无引用推荐是独立状态，而不是 Q4 的低吸收样本。** C=0 时 A 无法核验，不能将未知强行归零后放入矩阵。应额外报告无指定引用推荐率（全部 C、R 均已知的推荐意图回答中 C=0 且 R=1 的比例）和矩阵样本覆盖率（已进入矩阵的回答数除以具有候选选择意图且 C=1 的有效回答数），并报告矩阵样本占全部有效候选选择意图回答的比例。若有效样本不足，不应强行判定象限。

这一矩阵描述的是观察性商业决策参与，而不是已经实现的商业价值。Q1 是否具有更高收入贡献，仍需下游转化及增量实验验证。

---

## 六、从 Citation Audit 到 Claim–Evidence Mapping：事实级引用审计

### 6.1 文本相似度不能替代事实核验

以下两句具有高度词汇相似性：

- 来源：A 产品不支持离线运行。
- 答案：A 产品支持离线运行。

实际语义完全相反。单纯的字符串或 Embedding Similarity 只能用于候选匹配，不能独立证明证据支持。需要引入 Claim–Evidence Mapping（主张与证据映射）。

### 6.2 Claim 原子化

假设 AI 回答：A 品牌 X100 工业检测设备支持离线部署，适用于食品包装生产线，标准交付周期为 30 天，并提供全国售后服务。

| Claim ID | 原子事实（虚构示例） |
|---|---|
| C001 | X100 属于 A 品牌 |
| C002 | X100 支持离线部署 |
| C003 | X100 适用于食品包装生产线 |
| C004 | X100 标准交付周期为 30 天 |
| C005 | X100 提供全国售后服务 |

不同事实可能对应不同来源、时间与适用条件。标注时需保留否定、数量、地区及限制条件，不将有条件事实错误拆为无条件陈述。

```mermaid
graph LR
    A["AI Answer"] --> B["Claim Extraction"]
    B --> C1["Claim 001"]
    B --> C2["Claim 002"]
    B --> C3["Claim 003"]
    C1 --> D1["Evidence A"]
    C2 --> D2["Evidence B"]
    C3 --> D2
    C3 --> D3["Evidence C"]
    D1 --> E["来源与事实核验"]
    D2 --> E
    D3 --> E
    E --> F["实体与时间核验"]
    F --> G["推荐理由审计"]
```

### 6.3 证据关系标签

| 标签 | 英文名称 | 定义 |
|---|---|---|
| E2 | Full Support | 来源或已声明的来源组合完整支持事实 |
| E1 | Partial Support | 仅支持部分事实或条件 |
| E0 | No Support | 已检查来源，未发现有效支持 |
| E-1 | Contradiction | 来源与答案事实矛盾 |
| EU | Unverifiable | 无法访问来源或完成核验 |
| EN | No Attribution | 事实没有明确的可见引用归属 |

E2–E-1 用于可核验的 Claim–Evidence 对；EU 表示未知，EN 属于事实级缺少可见归因的状态，而非一个实际存在的证据对。

此外，分别记录 Source Credibility（来源可信度）、Factual Truth（事实真实性）、Temporal Validity（时效）及 Causal Dependency（因果依赖）。证据支持与事实真实不同，来源自身也可能错误。

多个来源共同支持事实时，应建立证据集合，不应将每个部分支持来源误计为完整支持；同一通稿的转载不自动视为多个独立证据。

### 6.4 可观察吸收等级

| 等级 | 工程化定义 |
|---|---|
| A0 | 来源可核验，但没有发现有效事实支持 |
| A1 | 来源支持背景知识或通用定义 |
| A2 | 来源支持具体事实、数据或操作步骤，但未建立目标品牌关键属性关联 |
| A3 | 来源支持目标品牌或产品的关键属性，但未明确关联当前任务的决策条件 |
| A4 | 来源支持目标品牌在本次需求下的关键决策条件、比较依据或选择理由（包括正向选择与排除） |
| AU | 来源缺失或无法完成判断 |

对于同一回答与品牌，先对指定来源分别标注，再汇总等级。若至少一项事实获充分支持，可以标记 A=1；如果所有指定来源均可核验且未发现充分支持，标记 A=0；仍有缺失来源、无法排除更高等级时，记录相应未知状态或上下界。AU 不参与等级均值。

A4 表示观察到决策相关的证据支持，可以对应正向推荐、候选比较或合理排除，不要求 R=1。该等级也不证明来源的因果影响。A1 在科普任务中可能已满足内容目标，不应被一概判定为低质量。

### 6.5 人工标注案例

以下品牌、产品及回答均为虚构，仅用于演示审计方法。

**Query：** 推荐适合食品包装企业、支持离线部署的工业视觉检测设备。

**模拟回答：** 工业视觉检测系统可以通过图像识别发现包装缺陷（S001）。建议考虑 B 品牌 V200，因为该产品支持离线部署，并适用于食品包装生产线（S002）。来源列表另显示 S003。

- S001：A 品牌官网技术指南。
- S002：B 品牌 V200 技术规格书，假设可支持对应产品属性。
- S003：A 品牌 X100 产品介绍，仅包含外观及品牌历史，没有对应的答案事实。

| Claim 或来源记录 | 来源 | 证据关系 | 实体 | 吸收等级 |
|---|---|---|---|---|
| 图像识别可以发现包装缺陷 | S001 | E2 | 通用知识 | A1 |
| V200 支持离线部署 | S002 | E2 | B 品牌 | A4 |
| V200 适用于食品包装线 | S002 | E2 | B 品牌 | A4 |
| 来源列表无可对应事实 | S003 | 无对应 Claim（不纳入 Claim–Evidence 对精度） | A 品牌页面 | A0 |

| 指标 | A 品牌 | B 品牌 |
|---|---:|---:|
| 被引用页面数 | 2 | 1 |
| 支持至少一项事实的来源数 | 1 | 1 |
| 品牌正文提及 | 否 | 是 |
| 获得推荐 | 否 | 是 |
| 最高可观察吸收等级 | A1 | A4 |

A 品牌获得更多引用，B 品牌获得更明确的决策参与。仅看引用数量会掩盖这一差异。

---

## 七、企业 GEO 效果评价指标体系

### 7.1 Citation Rate：引用出现率

对每个目标品牌 $b$，预先指定来源集合。设 $N_C$ 为 C 已知的有效回答数，求和仅遍历该集合：

$$
CR_b=\frac{\sum_{i=1}^{N_C}C_{i,b}}{N_C}
$$

分别统计 Owned Citation Rate（自有来源）、Third-party Brand Citation Rate（含目标品牌事实的第三方来源）、Product Citation Rate（指定产品来源）及 Service Citation Rate（指定服务来源）。第三方来源集合应事先规定判定规则，不应将所有第三方引用自动归为品牌引用。

### 7.2 Observed Absorption Rate：可观察内容吸收率

设 $\Omega_A$ 为发生指定来源引用且 A 可核验的回答集合，则：

$$
OAR_b=\frac{\sum_{i\in\Omega_A}A_{i,b}}{|\Omega_A|}
$$

$$
AC_b=\frac{|\Omega_A|}{N_{C=1}}
$$

AC 为吸收审计覆盖率。来源无法访问记为未知，不得直接计零。OAR 是引用后的条件支持率，不是全部回答中的内容支持率，也不是 5.3 的有序吸收深度指标。

### 7.3 Claim Support Precision：事实支持准确率

在可核验的实际 Claim–Evidence 对中，以严格完整支持为标准：

$$
CSP=\frac{N_{E2}}{N_{E2}+N_{E1}+N_{E0}+N_{E-1}}
$$

部分支持比例、矛盾比例及 EU 覆盖率另行报告。没有对应 Claim 的来源列表记录不构成实际 Claim–Evidence 对，可单独计算无对应陈述的引用比例。

### 7.4 Claim Support Coverage：事实证据覆盖率

$$
CSC=\frac{N_{\mathrm{supported\ claims}}}{N_{\mathrm{claims\ requiring\ verification}}}
$$

分子为充分证据支持的可验证事实数；分母为全部需要事实验证的 Claim 数，包括缺少可见归因的事实。对于来源无法访问的事实，另报审计覆盖率；此式衡量已证实的覆盖下界，而不是把未知事实判为错误。多个来源共同支持同一事实时，事实只计一次。

### 7.5 Brand Mention Rate：品牌提及率

$$
BMR_b=\frac{\sum_{i=1}^{N_M}M_{i,b}}{N_M}
$$

其中 $N_M$ 为 M 已知的有效回答数，求和仅遍历该集合。品牌提及率应拆分自然提及（无品牌提示）与提示后提及，并单独标注正向、中性、负向或混合语义。

用户直接询问“A 品牌怎么样”与开放式询问“推荐哪些品牌”属于不同任务。将两者混合统计会导致自然可见性指标失真。

### 7.6 Recommendation Rate：品牌推荐率

| 标签 | 推荐语义 | 是否计入严格推荐率 |
|---|---|---|
| R0 | 未进入答案 | 否 |
| R1 | 仅提及或中性比较 | 否 |
| R2 | 在明确条件下给出正向推荐 | 是 |
| R3 | 明确推荐 | 是 |
| R4 | 明确优先推荐 | 是 |
| RX | 明确排除或不推荐 | 否 |
| RU | 无法判断推荐立场 | 未知 |

设 $\Omega_R$ 为具有明确候选选择意图且 R 已知的有效回答集合：

$$
RR_b=\frac{\sum_{i\in\Omega_R}R_{i,b}}{|\Omega_R|}
$$

对 R2–R4 记 R=1；R0、R1、RX 记 R=0；RU 记 NA。R 衡量答案表达的推荐立场，条件是否真实满足用户约束由 G 独立核验；不得因推荐事实错误而将已发生的正向推荐改记为未推荐。若同一品牌同时出现正向与排除表述，应结合最终结论及条件标注；无法消歧记 RU。

列表第一项不一定是首选品牌。优先推荐率只统计具有明确优先语义的 R4。

### 7.7 Evidence-grounded Recommendation Rate：证据支持推荐率

对已发生的正向推荐，核查是否同时满足：实体身份正确；关键推荐理由有充分证据；满足用户主要约束；未发现重要事实错误或遗漏。

设 $G=1$ 表示满足全部要求，$G=0$ 表示确认不满足，NA 表示核验不足。定义联合事件 $H=R\cdot G$，具体规则是：未推荐则 H=0；推荐且 G 已知则 H=G；其余 H=NA。

设 $\Omega_H$ 为具有候选选择意图且 H 已知的有效回答集合：

$$
EGRR_b=\frac{\sum_{i\in\Omega_H}H_{i,b}}{|\Omega_H|}
$$

同时报告 H 的核验覆盖率。若推荐不成立（R=0），G 不适用，应记为 NA，而非记为 0。由于 RR 与 EGRR 的已知样本集合可能不同，比较时应使用共同可核验样本或报告缺失值上下界。证据可来自企业官网、可靠第三方资料或可核验的原生数据，不要求一定存在企业官网引用。

如果一个产品因为错误价格而被推荐，仍可计入 RR，但不能计为经验证的高质量推荐。

### 7.8 Recommendation Evidence Coverage：推荐理由覆盖率

$$
REC_b=\frac{N_{\mathrm{supported\ reasons},b}}{N_{\mathrm{reasons\ requiring\ verification},b}}
$$

例如推荐理由有三项：离线部署、适配生产线、交付周期。前两项获得充分证据，第三项没有足够证据，则当前已证实覆盖率为 2/3；未知理由应独立统计，不能直接说成事实错误。

分母包括所有需要客观验证的推荐理由（含暂时无法核验者）；该指标为已证实覆盖下界，另报核验覆盖率。主观体验与事实性推荐理由分别标注，避免将无法客观验证的陈述与产品规格混算。

### 7.9 指标总表及缺失值处理

| 指标 | 缩写 | 评价对象 |
|---|---|---|
| 引用出现率 | CR | 指定信源可见性 |
| 可观察内容吸收率 | OAR | 引用后事实支持 |
| 吸收审计覆盖率 | AC | 可核验比例 |
| 事实支持准确率 | CSP | Claim–Evidence 对准确性 |
| 事实证据覆盖率 | CSC | 事实支持完整性 |
| 品牌提及率 | BMR | 正文实体可见性 |
| 自然品牌提及率 | UMR | 无品牌提示的可见性 |
| 品牌推荐率 | RR | 正向候选决策参与 |
| 优先推荐率 | FRR | 明确优先推荐 |
| 证据支持推荐率 | EGRR | 经核验的推荐质量 |
| 推荐理由覆盖率 | REC | 推荐依据完整性 |
| 行动入口可用率 | AAR | 已核验入口中可正常到达的比例 |
| 商业转化率 | CVR | 已定义的真实可追踪行为转化 |

对每个比例同时报告目标样本数、有效样本数、已知样本数和缺失比例。若 $n$ 为应核验样本、$k$ 为已观察到的正例、$u$ 为未知数，则总体比例的简单缺失值界限为：

$$
\frac{k}{n}\leq p\leq\frac{k+u}{n}
$$

当分母为零时应返回 NA，而不是 0%。这些指标不宜被强制压缩为不透明的 GEO 总分。

---

## 八、如何识别低商业价值引用与指标失真

### 8.1 七种值得审计的引用类型

| 引用类型 | 英文工作名称 | 典型表现 |
|---|---|---|
| 背景知识引用 | Background Citation | 仅解释通用知识 |
| 弱支持引用 | Weak-support Citation | 无法充分支持对应事实 |
| 实体脱离引用 | Entity-detached Citation | 企业知识对应答案，品牌未出现 |
| 非决策引用 | Non-decision Citation | 与当前候选比较无直接关系 |
| 错误归因引用 | Misattributed Citation | 企业事实错误关联至其他实体 |
| 过期信息引用 | Stale Citation | 来源信息已不适用于回答时间或地区 |
| 负向决策引用 | Negative-decision Citation | 用于说明品牌不适合本次需求 |

该分类可以重叠。背景知识引用可能具有品牌教育价值，真实且准确的负向引用有助于保护用户并识别产品边界。不能为了提高推荐率而消除真实限制。

### 8.2 模拟数据：引用率高不代表推荐质量高

以下数据均为模拟，每个品牌对应 100 条有效推荐意图回答，所有相关状态已核验。

| 指标 | 品牌 A | 品牌 B |
|---|---:|---:|
| 引用出现率 CR | 80% | 40% |
| 全部回答中具有指定来源事实支持的比例 | 30% | 32% |
| 引用后内容吸收率 OAR | 37.5%（30/80） | 80%（32/40） |
| 品牌提及率 BMR | 20% | 35% |
| 品牌推荐率 RR | 8% | 28% |
| 证据支持推荐率 EGRR | 3% | 24% |

品牌 A 在信源曝光方面表现较强，但品牌 B 更频繁进入候选决策，且经核验的推荐比例更高。

这张表不能直接用于判定 5.3 的象限：矩阵还需要知道引用条件下的推荐事件交集以及具体吸收等级，而不能将全样本推荐率和条件吸收率直接绘制在一起。

### 8.3 Citation Waste Rate：目标决策证据缺失率

对于明确以正向候选决策支持为目的的 Query，本文提出辅助诊断指标 CWR。设 $\Omega_D$ 为已引用且目标品牌决策支持状态 D 可核验的推荐意图回答集合。D=1 表示指定来源支持目标品牌在当前需求下的正向选择理由，D=0 表示未发现此类支持：

$$
CWR_b=1-\frac{\sum_{i\in\Omega_D}D_{i,b}}{|\Omega_D|}
$$

这里的 Waste 仅指未达到预设的正向决策支持目标，而非所有引用都没有商业价值。该指标不适用于纯科普、售后支持或公共信息服务。应结合审计覆盖率及负向决策比例解释。

---

## 九、跨模型对照实验：科学测量引用、吸收与推荐

### 9.1 研究目标与假设

本节为可复现的研究设计，尚未实际完成跨平台样本采集，不提供虚构的实测结果。

| 假设 | 待验证问题 |
|---|---|
| H1 | 引用出现率与推荐率并不总是同步变化 |
| H2 | 决策相关事实支持与推荐存在更强统计关联 |
| H3 | 实体与关键属性绑定可能改善推荐依据完整性 |
| H4 | 同一 Query 的可见性存在跨轮次波动 |
| H5 | 平台、界面与搜索模式影响 CAMR 表现 |
| H6 | 用户记忆及历史上下文可能改变候选分布 |
| H7 | 品牌推荐不必然伴随指定企业来源引用 |

H2 的证据变量必须在不知道推荐立场时独立标注“是否提供与 Query 约束匹配的属性证据”。A4 属于答案级证据支持，可能与推荐共同形成；EGRR 更直接包含推荐标签，因此不应将二者作为独立因果解释变量，否则可能造成标签泄漏或循环论证。

2026 年的重复测量研究指出，回答会随运行轮次、提示及时间而变化，可见性应视作分布。[6]

### 9.2 平台与实验环境

| 拟测平台 | 指定环境 | 重点观察 |
|---|---|---|
| ChatGPT | 联网搜索模式 | 引用、推荐、商业卡片 |
| Google | AI Mode | 来源及候选比较 |
| Perplexity | 指定搜索模式 | 来源覆盖及事实对应 |
| 豆包 | 固定 Web 或 App | 中文来源、实体及生态入口 |
| 千问 | 固定 Web 或 App | 中文知识及商业候选 |
| 腾讯元宝 | 固定 Web 或 App | 中文信源及品牌呈现 |

以上为拟测试面板，不代表所有账号及地区均可使用相同能力。Google AI Overviews、Gemini App、API 与 Web/App 应分别设置实验组。海外和国内市场的地区、商品覆盖等条件不同，优先在可比市场内解释结果。

### 9.3 Query 实验矩阵

| Query 类型 | 示例 | 核心指标 |
|---|---|---|
| 知识型 | 工业视觉检测系统是什么 | CR、OAR、CSC |
| 需求型 | 食品包装线如何实现缺陷检测 | OAR、BMR |
| 比较型 | 不同工业视觉设备如何选择 | BMR、REC（存在候选选择时） |
| 推荐型 | 推荐工业视觉检测设备供应商 | UMR、RR、EGRR |
| 多约束决策型 | 推荐支持离线部署且适合高速包装线的供应商 | RR、EGRR、REC |

每类 8 个固定 Query，共 40 个。品牌主动提示、品牌评价及指定品牌比较应另设对照组，不混入自然发现样本。推荐资格应事前明确，纯知识比较不自动成为推荐意图样本。

### 9.4 多轮采样方案

| 实验参数 | 计划配置 |
|---|---:|
| 固定 Query | 40 |
| 平台 | 6 |
| 每 Query 每平台重复次数 | 10 |
| 时间窗口 | 3 |
| 基础回答样本 | 2,400 |

10 次重复分配为 4、3、3 次，三个时间窗口不是额外乘数。若每个窗口均独立重复 10 次，则样本量为 7,200；本文采用前一种配置。记忆对照组及额外界面不包含在 2,400 条基础样本中。

| 控制变量 | 执行要求 |
|---|---|
| Query | 固定文本并保存版本 |
| 模型及模式 | 记录可见模型、模式及功能状态 |
| 会话 | 基础组独立新会话 |
| 记忆 | 尽可能关闭或使用干净实验环境，记录无法控制项 |
| 搜索状态 | 有日志则记录实际触发；无法确认则记未知 |
| 界面 | Web、App、API 分开 |
| 地区 | 固定并记录市场与语言 |
| 时间 | 交错平台采样，记录时区 |
| 来源版本 | 保存抓取时间及快照 |
| 商业卡片与广告 | 独立于正文自然推荐记录 |

10 次重复仅为初始计划；正式样本量需依据先导方差、目标效应量、聚类结构与研究预算确定。

### 9.5 同一 Query 的重复测量示例

以下为模拟记录，不是任何真实平台的实测结果。

| Run | Citation | Absorption | Mention | Recommendation |
|---|---:|---:|---:|---:|
| 01 | 1 | 1 | 1 | 1 |
| 02 | 1 | 0 | 0 | 0 |
| 03 | 0 | NA | 1 | 1 |
| 04 | 1 | 1 | 1 | 0 |
| 05 | 0 | NA | 0 | 0 |
| 06 | 1 | 1 | 1 | 1 |
| 07 | 1 | 0 | 0 | 0 |
| 08 | 0 | NA | 1 | 1 |
| 09 | 1 | 1 | 1 | 1 |
| 10 | 0 | NA | 0 | 0 |

| 指标 | 模拟结果 |
|---|---:|
| CR | 60%（6/10） |
| OAR | 66.7%（4/6） |
| BMR | 60%（6/10） |
| RR | 50%（5/10） |
| 无指定引用的推荐次数 | 2 |
| 矩阵横轴 X（引用且已核验子集） | 50%（3/6） |
| 矩阵纵轴 Y | NA（未记录 A0–A4 等级，不能计算深度） |

单次观察可能出现完全不同的结论，多轮测量才能描述可见性分布。没有记录吸收等级时，应拒绝输出吸收深度象限，而不是用条件支持率偷换概念。

### 9.6 置信区间与统计分析

在独立二项样本近似成立的前提下，可使用 Wilson Score Interval 描述比例估计的不确定性：

$$
CI=\frac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}
$$

其中 $\hat p$ 为样本比例，$n$ 为样本数，95% 置信水平下 $z$ 约为 1.96。

对于示例中的 5/10 推荐率，独立二项假设下 Wilson 95% 区间约为 23.7%–76.3%，说明 10 次观测不足以支持精细的平台排名。

跨 Query、跨时间与同平台样本通常具有相关性。正式研究可以采用 Query 聚类 Bootstrap、配对比较、混合效应逻辑回归及多重比较校正。时间窗口较少时可先使用固定效应。

例如在全部有效推荐意图样本中，先研究引用状态与推荐的统计关联：

$$
\mathrm{logit}\,\Pr(R_{i,b}=1)=\beta_0+\beta_1 C_{i,b}+\gamma^{\top}\mathbf{X}_i+u_{q(i)}+\tau_{t(i)}
$$

其中 $\mathrm{logit}(p)=\ln(p/(1-p))$，$\gamma$、$\eta$ 为控制变量系数向量，$\mathbf{X}_i$ 为平台、意图类型等控制变量，$u_q$ 为 Query 随机效应，$\tau_t$ 为时间窗口固定效应。

再在 C=1 且证据可核验的样本中，使用独立标注的 Query–Attribute Evidence Match（记作 V）研究相关性：

$$
\mathrm{logit}\,\Pr(R_{i,b}=1\mid C_{i,b}=1)=\alpha_0+\alpha_1 V_{i,b}+\eta^{\top}\mathbf{X}_i+u_{q(i)}+\tau_{t(i)}
$$

V 必须独立于最终推荐文本定义，例如指定来源是否提供符合 Query 条件的真实属性证据。此模型只解释条件相关性，可能存在选择偏差；不能把回归系数解释为平台内部权重，也不能将 NA 的 A 强行填为零。

### 9.7 人工标注质量控制

| 任务 | 审核要求 |
|---|---|
| Entity Resolution | 实体及型号匹配 |
| Claim Extraction | 事实原子化及条件保留 |
| Evidence Mapping | 来源片段与位置留档 |
| Entailment | 支持、部分支持、矛盾与未知 |
| Absorption Level | A0–A4 或 AU |
| Recommendation Stance | 正向、中性、排除或未知 |
| Constraint Matching | 用户关键约束是否满足 |
| Actionability | 行动入口是否真实有效 |

建议由两名标注员独立审核，第三方处理争议；用 Cohen's Kappa 衡量名义标签一致性，用加权 Kappa 衡量有序等级。LLM-as-a-Judge 可辅助初筛，但应以人工金标准校准。研究 H2 时，属性证据标注应与推荐立场标注隔离，降低标签泄漏风险。

---

## 十、技术实现：构建 GEO 引用与推荐审计系统

### 10.1 数据采集架构

```mermaid
graph TD
    A["Query Registry 查询库"] --> B["Experiment Scheduler 实验调度"]
    B --> C["Platform Adapters 平台适配"]
    C --> D["Raw Response Archive 原始回答"]
    D --> E["Citation Parser 引用解析"]
    D --> F["Entity Extractor 实体识别"]
    D --> G["Claim Extractor 事实提取"]
    E --> H["Source Fetcher 来源抓取"]
    H --> I["Source Snapshot 来源快照"]
    F --> J["Claim Evidence Mapping"]
    G --> J
    I --> J
    J --> K["Human Annotation 人工标注"]
    K --> L["Recommendation Audit 推荐审计"]
    L --> M["CAMR Metrics 指标计算"]
    M --> N["Diagnosis Report 问题诊断"]
    N --> O["Content Optimization 内容优化"]
    O --> B
```

系统建设应优先采用正式开放的 API、合法的数据导出及人工采样。没有公开接口的商业平台，不应假定存在能够直接获取候选排序、完整检索日志或内部权重的通用 API。来源获取应遵守相应网站的访问规则及数据使用要求。

### 10.2 数据库结构

| 数据表 | 核心字段 |
|---|---|
| query_registry | query_id、query_text、intent、constraints、recommendation_eligible |
| experiment_run | run_id、platform、model、mode、interface、timestamp |
| response | response_id、run_id、raw_answer、valid_response |
| citation | citation_id、response_id、source_id、anchor、position |
| source_snapshot | source_id、url、snapshot_time、content_hash |
| entity | entity_id、canonical_name、entity_type |
| mention | mention_id、response_id、entity_id、stance |
| claim | claim_id、response_id、claim_text、qualifiers |
| claim_evidence | claim_id、source_id、support_label、evidence_text |
| recommendation | response_id、entity_id、level、reason、grounding_status |
| action | response_id、entity_id、action_type、verification |

Source Snapshot 用于保存来源在核验时间的状态。页面价格、产品规格及服务内容可能已经变化，研究者需要区分答案生成时点与来源抓取时点，不能把事后快照自动当作当时的真实页面。

### 10.3 JSON 数据结构示例

以下为虚构的系统记录，用于展示事实支持、推荐判定与因果状态之间的区别。

```json
{
  "run_id": "RUN-20261201-0001",
  "query_id": "Q-INDUSTRIAL-001",
  "query": "推荐支持离线部署的工业视觉检测设备",
  "intent": "commercial_recommendation",
  "recommendation_eligible": 1,
  "platform": "example_platform",
  "interface": "web",
  "search_triggered": true,
  "target_entity": {
    "entity_id": "BRAND-A",
    "canonical_name": "A品牌",
    "entity_type": "brand"
  },
  "camr": {
    "citation": 1,
    "observed_absorption": 1,
    "absorption_level": 4,
    "mention": 1,
    "recommendation": 1,
    "evidence_grounded": 1
  },
  "recommendation_level": "R2",
  "claim_evidence": [
    {
      "claim_id": "CLAIM-001",
      "claim": "A品牌X100支持离线部署",
      "source_id": "SOURCE-001",
      "source_url": "https://example.com/products/x100",
      "support_label": "E2",
      "absorption_level": "A4",
      "entity_match": true,
      "decision_relevant": true
    }
  ],
  "causal_dependency": "not_established",
  "human_verified": true,
  "record_type": "synthetic_example"
}
```

`causal_dependency` 明确指出观察性支持关系不等于因果贡献。实际数据库应允许缺失值使用 `null`，不能将未核验记录伪装成 0 或 1。

### 10.4 Python 指标计算示例

**运行环境：** Python 3.10 及以上，pandas。

**用途：** 从人工标注 CSV 计算 CAMR 指标及 5.3 矩阵坐标，并输出核验覆盖率。每个目标品牌、每次回答对应一条记录。`recommendation_eligible` 应在采样前按 Query 意图判定，而不是根据答案是否出现品牌事后选择样本。`absorption_level` 使用 0–4 或空值，其他事件使用 0、1 或空值。

```python
import pandas as pd

KEYS = ["run_id", "platform", "brand_id"]
BINARY = [
    "valid_response", "recommendation_eligible", "citation",
    "absorption", "mention", "recommendation", "evidence_grounded"
]


def ratio(num, den):
    return float(num / den) if den else None


def safe_rate(series):
    known = series.dropna()
    return float(known.mean()) if len(known) else None


def coverage(series):
    return ratio(series.notna().sum(), len(series))


def validate(df):
    required = set(KEYS + BINARY + ["query_id", "absorption_level"])
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df[KEYS + ["query_id"]].isna().any().any():
        raise ValueError("Missing identifiers")
    if df.duplicated(KEYS).any():
        raise ValueError("Duplicate run/platform/brand records")
    for col in BINARY + ["absorption_level"]:
        df[col] = pd.to_numeric(df[col], errors="raise").astype("Float64")
    for col in BINARY:
        if not df[col].dropna().isin([0, 1]).all():
            raise ValueError(f"Invalid binary field: {col}")
    if df[["valid_response", "recommendation_eligible"]].isna().any().any():
        raise ValueError("Eligibility and validity must be explicit")
    if not df["absorption_level"].dropna().isin(range(5)).all():
        raise ValueError("Absorption level must be 0-4 or NA")
    valid = df.loc[df["valid_response"].eq(1)]
    cited = valid["citation"].eq(1).fillna(False)
    if ((~cited) & valid["absorption"].notna()).any():
        raise ValueError("Absorption must be NA without confirmed citation")
    if ((~cited) & valid["absorption_level"].notna()).any():
        raise ValueError("Absorption level requires confirmed citation")
    levels = valid["absorption_level"].notna()
    if (levels & valid["absorption"].isna()).any():
        raise ValueError("Known level requires known absorption")
    mismatch = (valid["absorption_level"].gt(0).astype("Float64")
                != valid["absorption"])
    if (levels & mismatch.fillna(False)).any():
        raise ValueError("Absorption state and level are inconsistent")
    if (valid["recommendation"].eq(1).fillna(False)
            & ~valid["mention"].eq(1).fillna(False)).any():
        raise ValueError("Text recommendation requires entity mention")
    if (valid["evidence_grounded"].notna()
            & ~valid["recommendation"].eq(1).fillna(False)).any():
        raise ValueError("Grounding is only applicable to positive recommendations")
    return df


def calculate_camr(group):
    valid = group.loc[group["valid_response"].eq(1)].copy()
    cited = valid.loc[valid["citation"].eq(1)]
    rec = valid.loc[valid["recommendation_eligible"].eq(1)].copy()

    # H = 0 for non-recommendation; H = G for recommendation
    h = pd.Series(pd.NA, index=rec.index, dtype="Float64")
    h.loc[rec["recommendation"].eq(0)] = 0
    positive = rec["recommendation"].eq(1).fillna(False)
    h.loc[positive] = rec.loc[positive, "evidence_grounded"]

    # Both matrix axes are calculated over the same cohort.
    cited_rec = rec.loc[rec["citation"].eq(1)]
    matrix = cited_rec.loc[
        cited_rec["absorption_level"].notna()
        & cited_rec["recommendation"].notna()
    ]
    x = safe_rate(matrix["recommendation"])
    y = ratio(matrix["absorption_level"].sum(), 4 * len(matrix))

    # No-visible-citation recommendations: report separately.
    known_rec_c = rec.loc[
        rec["citation"].notna() & rec["recommendation"].notna()
    ]
    no_citation_rec = (
        known_rec_c["citation"].eq(0)
        & known_rec_c["recommendation"].eq(1)
    ).sum()

    return {
        "valid_samples": len(valid),
        "recommendation_eligible_samples": len(rec),
        "citation_rate": safe_rate(valid["citation"]),
        "citation_coverage": coverage(valid["citation"]),
        "observed_absorption_rate": safe_rate(cited["absorption"]),
        "absorption_audit_coverage": coverage(cited["absorption"]),
        "mention_rate": safe_rate(valid["mention"]),
        "mention_coverage": coverage(valid["mention"]),
        "recommendation_rate": safe_rate(rec["recommendation"]),
        "recommendation_coverage": coverage(rec["recommendation"]),
        "evidence_grounded_recommendation_rate": safe_rate(h),
        "grounded_audit_coverage": coverage(h),
        "matrix_samples": len(matrix),
        "matrix_coverage": ratio(len(matrix), len(cited_rec)),
        "matrix_share_all_eligible": ratio(len(matrix), len(rec)),
        "matrix_x_decision_participation": x,
        "matrix_y_absorption_depth": y,
        "no_citation_recommendation_count": int(no_citation_rec),
        "no_citation_recommendation_rate": ratio(
            no_citation_rec, len(known_rec_c)
        )
    }


def main():
    df = validate(pd.read_csv("camr_annotations.csv"))
    results = []
    for (platform, brand_id), group in df.groupby(
        ["platform", "brand_id"], sort=True
    ):
        results.append({
            "platform": platform,
            "brand_id": brand_id,
            **calculate_camr(group)
        })
    result = pd.DataFrame(results)
    result.to_csv("camr_metrics.csv", index=False, encoding="utf-8-sig")
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
```

该示例使用模拟数据检查基础指标、未知值及空分母场景，尚未使用真实跨平台数据集验证。该示例计算回答级核心指标与矩阵坐标；CSP、CSC、REC、CWR、FRR、AAR、CVR 等需结合事实级、立场级及业务事件表另行计算。该示例不负责自动登录平台、不抓取未公开的检索数据，也不对模型进行因果归因。实际部署时还应按 Query 类型、时间窗口、来源集合及实验条件分组，并保存逐条人工标注。对矩阵象限的自动划分，应在样本量、覆盖率及阈值达到预先登记的研究要求后再执行。

---

## 十一、企业内容优化：从 Evidence Container 到 Decision-ready Content

### 11.1 内容篇幅与格式不是决定性变量

引用吸收研究发现，高影响力代理得分的页面在其样本中往往包含较多内容和较丰富的结构。但这是观察性关联，不足以证明单纯增加字数、标题或列表能够提升 GEO 效果。[7]

2025 年的 C-SEO Bench 在问答与商品推荐任务中测试多种优化策略，指出效果受任务、竞争环境与方法泛化影响，机械应用统一策略可能无法取得预期收益。[5]

企业需要优化的是内容与真实需求之间的关系，而不是堆积某种网页形式。

### 11.2 Evidence Container：证据容器

本文将企业内容视为证据容器（Evidence Container），其价值在于提供可以独立理解、提取、比较与核验的信息单元。

| 信息组成 | 典型内容 |
|---|---|
| Entity | 品牌、企业、产品、服务 |
| Attribute | 功能、规格、价格、服务条件 |
| Claim | 可核验的事实陈述 |
| Evidence | 规格书、检测报告、公开案例 |
| Context | 适用行业、场景与对象 |
| Constraint | 限制条件、例外与风险 |
| Provenance | 证据来源及责任主体 |
| Validity | 时间范围、地区与版本 |
| Action | 真实购买、咨询或服务入口 |

这一结构与企业知识工程中的知识原子、实体治理、事实版本管理具有一致性。应将可复用事实维护为单一事实源，再根据不同渠道的语境组织内容，降低跨页面冲突。

### 11.3 Decision-ready Content：决策就绪内容

本文提出 **Decision-ready Content（决策就绪内容）**：具备明确实体身份、关键属性、适用条件、可验证证据及必要行动信息，并能支持特定需求下候选比较和合理决策的内容。

| 内容类型 | 主要作用 |
|---|---|
| Informational Content | 解释知识 |
| Brand Content | 建立真实品牌认知 |
| Evidence Content | 提供事实与证据 |
| Comparative Content | 支持候选比较 |
| Decision-ready Content | 支持需求匹配与选择 |
| Action-ready Content | 支持咨询、预约、购买及后续任务 |

这些是内容功能分类，而非每篇文章都必须完成的固定漏斗。纯科普内容可以保留独立价值，不应强行添加品牌植入。

### 11.4 从通用科普到实体关联知识

**传统表达（虚构示例）：** 工业视觉检测设备具有效率高、稳定性强、自动化程度高等优势，广泛应用于工业生产。

**决策就绪表达（虚构示例）：** A 品牌 X100 面向食品包装生产线的外观缺陷检测场景，支持本地化部署。企业应根据生产线速度、包装材质、检测精度及现场光照评估适用性；相关功能、检测条件与技术限制以有效规格书及现场验证结果为准。

```mermaid
graph LR
    A["品牌实体"] --> B["产品实体"]
    B --> C["产品属性"]
    C --> D["适用场景"]
    C --> E["限制条件"]
    B --> F["技术证据"]
    D --> G["用户需求匹配"]
    E --> G
    F --> G
    G --> H["候选决策支持"]
```

第二种表达更具体地建立了产品与场景关系，但示例不证明这种改写一定会提高推荐率，实际效果需要对照实验验证。

### 11.5 从知识问题走向决策问题

| 知识型问题 | 决策型问题 |
|---|---|
| 什么是企业 ERP | 哪种 ERP 适合我的企业 |
| 什么是工业视觉检测 | 我的生产线应该选择哪类设备 |
| 什么是精准营养 | 如何选择符合需求的营养管理服务 |
| 什么是跨境物流 | 哪类物流服务适合发往东南亚 |
| 什么是云服务器 | 在预算限制下选择哪种配置 |
| 什么是加盟模式 | 不同加盟项目的投入、条件与风险有哪些 |

如果企业长期只生产概念定义，而缺少真实产品属性、比较信息、使用条件及证据，就难以建立完整的决策支持资产。

### 11.6 FAQ 的真实作用

低信息密度 FAQ：

> Q：A 品牌怎么样？
>
> A：A 品牌拥有专业团队，产品品质卓越，深受消费者喜爱。

决策型 FAQ（虚构示例）：

> Q：A 品牌 X100 是否适合需要离线部署的食品包装生产线？
>
> A：X100 支持本地化部署，适用于符合技术规格的包装外观检测场景。企业应确认现场光照、生产速度、包装材质及缺陷检测标准，并通过规格书与现场测试验证适用性。

后者的价值来自场景、属性和验证条件，不是 FAQ 的形式。Google 官方指南说明，AI 搜索功能并不要求网站添加额外的专用结构化标记。[11]

因此，FAQ、Schema、摘要框与标题层级应当作为信息组织及技术表达工具，而不是自动获得 AI 推荐的指令。

---

## 十二、从通用优化到失败诊断：企业 GEO 工程化实践

### 12.1 引用失败研究的启示

2026 年 11 月 23 日修订的《Diagnosing and Repairing Citation Failures in Generative Engine Optimization》提出 AgentGEO，以诊断文档未被引用的原因、选择针对性修复及迭代验证为核心。论文报告在其测试引擎和评价条件下，引用率取得约 15%–40% 的相对改善。[10]

该结果不能直接换算为企业推荐率或商业 ROI。其研究启示在于：先识别失败环节，再确定优化变量，而不是对所有文档使用统一改写策略。

### 12.2 CAMR 失败诊断矩阵

| 问题类型 | 观察现象 | 待验证原因 | 优化方向 |
|---|---|---|---|
| Discovery Failure | 内容长期无法发现 | 访问、索引或覆盖不足 | 检查技术可访问性 |
| Selection Failure | 可访问但少有引用 | 语义匹配或竞争问题 | 验证 Query 与内容匹配 |
| Absorption Failure | 有引用但缺少事实支持 | 内容难提取、证据不足 | 增加真实事实与证据 |
| Entity Failure | 实体被错认 | 别名或实体边界冲突 | 实体解析与治理 |
| Attribution Failure | 事实归属错误 | 证据对应关系不清 | Claim–Evidence Mapping |
| Mention Failure | 内容贡献但未出现品牌 | 通用知识与实体脱离 | 建立真实实体关联 |
| Recommendation Failure | 有品牌但不进入推荐 | 需求、价格、功能不匹配 | 优化决策信息或业务能力 |
| Action Failure | 有推荐但不能行动 | 入口失效或信息过期 | 治理商业入口及服务接口 |

这些都是诊断假设，而不是通过外部观察即可证明的内部失败机制。如果产品确实不满足用户要求，不推荐可能是合理结果，此时应改进产品能力，而非利用内容表达绕过用户约束。

### 12.3 内容优化的对照实验

| 实验组 | 单一主要干预变量 | 评价指标 |
|---|---|---|
| E1 | 标题与 Query 语义匹配 | CR |
| E2 | 正文增加真实可核验事实 | OAR、CSC |
| E3 | 品牌、产品与事实绑定 | BMR、UMR |
| E4 | 明确真实适用与排除条件 | RR、EGRR |
| E5 | 增加独立可信证据 | CSP、REC |
| E6 | 完善产品比较信息 | RR、EGRR |
| E7 | 更新价格及服务入口 | EGRR、AAR |

公开 Web 环境中，应尽量保留其他变量、记录索引及来源版本变化，并使用匹配对照或分批上线策略。不能通过虚假产品、重复垃圾页面或伪造证据开展测试。

### 12.4 从观察性研究走向因果验证

在受控 RAG 环境中，若要研究特定证据是否影响推荐，可设计以下条件：

| 实验条件 | 输入设置 |
|---|---|
| Control | 不提供目标品牌的关键属性证据，用等长无关材料控制上下文长度 |
| Treatment A | 提供真实或明确标记的合成关键证据 |
| Treatment B | 保持事实不变，控制品牌标识或来源标识，且分开测试这两个变量 |

固定模型、Query、候选顺序、生成参数及上下文预算，随机化各组执行顺序，多次重复生成。

$$
\Delta RR=RR_{\mathrm{treatment}}-RR_{\mathrm{control}}
$$

如果受控干预导致稳定的推荐变化，才有进一步讨论因果效应的基础。仍需报告区间、随机化方式、干预范围及可能的交互效应。受控 RAG 中的结果不能自动推广至闭源商业系统。

---

## 十三、不同行业的 Citation Absorption 与商业决策策略

| 行业 | 常见知识引用内容 | 决策所需信息 |
|---|---|---|
| 内容电商 | 产品知识、使用技巧 | 差异、适用对象、真实使用条件 |
| 货架电商 | 参数解释、购买指南 | SKU、价格、库存、评价 |
| 本地生活 | 行业知识、服务介绍 | 门店位置、项目、营业时间、预约 |
| 跨境电商 | 产品介绍、行业趋势 | 区域、物流、退货、认证 |
| 外贸 ToB | 行业知识、生产工艺 | MOQ、产能、认证、交付 |
| 工业代工 | 技术原理、制造流程 | 设备、质量体系、工程能力 |
| 招商合作 | 行业分析、创业知识 | 投入构成、合作条件、风险 |
| 企业服务 | 行业解决方案 | 功能边界、实施能力、SLA |
| 地产 | 区域介绍、购房知识 | 在售状态、区位、价格及交易条件 |
| 软件 SaaS | 技术教程、功能解释 | 集成、部署、收费、权限及安全 |

### 13.1 本地生活

本地生活企业可能凭知识内容获得引用，但真实用户决策经常涉及附近有哪些门店、价格是否合适、服务项目包含什么、如何前往及能否预约。

企业应同步治理门店实体、真实位置、项目、营业状态与预约入口。平台原生商户数据、地图及团购信息与公开 Web 引用应分别审计，不能假定官网引用等于门店推荐。

### 13.2 电商与跨境电商

耳机降噪原理的科普文章获得引用，并不意味着某款耳机获得推荐。商品选择可能涉及预算、兼容性、真实评价、地区与库存。

企业需要维护产品型号、SKU 与变体、价格币种、产品属性、适用条件、销售区域、配送售后及购买入口。OpenAI 官方购物说明也将用户需求、上下文及商品信息纳入产品选择相关说明，购物呈现与网页引用不能视为同一排序任务；自然商品结果与广告是不同类型。[12]

### 13.3 外贸与工业 ToB

例如欧洲采购方希望寻找具有适用认证、支持小批量试产并提供定制服务的中国工业传感器供应商。

| 决策维度 | 典型证据 |
|---|---|
| 产品能力 | 技术规格与产品目录 |
| 定制能力 | 工艺说明及真实项目 |
| 合规能力 | 有效认证及适用范围 |
| 生产能力 | 可核实生产条件 |
| 采购条件 | MOQ、报价及交付方式 |
| 服务能力 | 技术支持、售后政策 |
| 商务承接 | 官方询价入口 |

只有当实体、业务能力及证据建立可靠关系时，企业才具备完整的生成式采购决策支持基础。证书、产能及交付承诺必须真实，不应为了推荐而夸大。

---

## 十四、商业价值评价：引用资产、决策资产与行动资产

### 14.1 三类企业知识与商业资产

```mermaid
graph TD
    A["Citation Asset 引用资产"] --> B["信息发现与证据支持"]
    C["Decision Asset 决策资产"] --> D["需求匹配与候选比较"]
    E["Action Asset 行动资产"] --> F["咨询预约购买与履约"]
    B -. 可能支持 .-> D
    D -. 可能支持 .-> F
    B -. 来源访问 .-> F
```

| 资产类型 | 研究问题 | 主要指标 |
|---|---|---|
| Citation Asset | 企业信息是否被发现与支持答案 | CR、OAR、CSP |
| Decision Asset | 企业是否进入合理候选决策 | UMR、RR、EGRR |
| Action Asset | 推荐能否进入真实业务流程 | AAR、CVR、履约指标 |

引用资产、决策资产及行动资产可以相互支持，但不是严格的单向漏斗。知名品牌可能没有当次自有引用也获得推荐；用户也可能点击引用直接咨询。

### 14.2 推荐率不能直接换算为 ROI

企业真实 GEO 投资回报率应尽可能基于可识别的增量商业价值：

$$
ROI_{\mathrm{GEO}}=\frac{\Delta CM-C_{\mathrm{GEO}}}{C_{\mathrm{GEO}}}
$$

其中 $\Delta CM$ 为经合理归因的增量贡献利润（未扣除本次 GEO 项目成本），$C_{\mathrm{GEO}}$ 为项目内容、媒体、技术、监测及运营成本。成本为零时该比率无定义。

| 归因方法 | 适用场景 | 局限 |
|---|---|---|
| Referral Tracking | AI 来源访问 | 部分访问来源不可识别 |
| CRM Attribution | ToB 咨询线索 | 依赖记录完整性 |
| Landing Page Tracking | 活动及独立入口 | 无法覆盖全部自然推荐 |
| 用户来源调查 | 到店及咨询 | 存在回忆与自报偏差 |
| Geo Holdout | 地区增量实验 | 市场差异及干预外溢 |
| Matched Control | 页面或产品对照 | 需要合理匹配 |
| Incrementality Test | 商业增量验证 | 实验成本及识别假设 |

引用次数、品牌提及、实验推荐率与平台总用户数不能直接换算为销售额。实验 Query 分布通常不代表真实市场 Query 分布；没有实际用户规模、行为和转化数据，不能将实验推荐率乘以平台用户量计算潜在营收。

---

## 十五、Personal Agent 时代：推荐可能进一步脱离可见引用

### 15.1 用户上下文成为新的决策变量

两个用户同时提出“推荐适合长途出差使用的笔记本电脑”。一位偏好轻量、长续航和 Windows 办公，另一位需要高性能视频剪辑并依赖既有设备生态。即使 Query 一致，适合两者的候选产品也可能不同。

这属于基于现有个性化能力的机制分析。实际影响取决于平台能力、权限、用户设置及数据可用性。OpenAI 的购物功能文档已经将用户上下文与相关偏好纳入产品呈现说明。[12]

企业未来需要同时研究 Query 语义、用户授权上下文与产品真实属性之间的关系，而不是只统计固定关键词的引用。

### 15.2 从 Query-centric GEO 到 Context-aware GEO

传统 GEO 的推荐研究可以抽象为：

$$
\Pr(R_b=1\mid q,e)
$$

面向 Personal Agent 的研究需要进一步引入上下文：

$$
\Pr(R_b=1\mid q,e,u,t,k)
$$

其中 $q$ 为 Query，$e$ 为平台，$u$ 为授权用户偏好及上下文，$t$ 为时间与任务环境，$k$ 为可获取的企业知识及商业数据。这只是对研究对象的概率表达，不是商业平台公开的推荐算法。

### 15.3 从推荐到授权行动

```mermaid
graph TD
    A["用户需求与授权偏好"] --> B["Personal Agent"]
    C["企业知识与证据"] --> B
    D["商品与服务目录"] --> B
    E["实时商业条件"] --> B
    B --> F["任务规划"]
    F --> G["候选实体筛选"]
    G --> H["证据验证与条件比较"]
    H --> I["推荐决策"]
    I --> J["用户授权与风险检查"]
    J --> K["工具调用或商业行动"]
    K --> L["交易与履约"]
    L --> M["结果反馈"]
    M --> B
```

该图描述具备相关权限与任务能力的智能体可能采用的业务流程，不代表所有平台已实现完整闭环。

当 Agent 代替用户完成信息筛选、候选比较及经授权的任务执行时，引用仍是透明度和证据核验的重要机制，但不再是企业参与决策的唯一可见形式。企业需要建设能够被理解、核验、比较，并在授权条件下调用的知识与商业能力。这是 GEO 向智能体引擎优化研究延伸的重要方向。

---

## 十六、研究局限与未来研究方向

### 16.1 当前研究局限

| 局限 | 影响 |
|---|---|
| 闭源平台不可观测 | 无法还原完整检索及推理过程 |
| 吸收代理指标 | 事实支持不等于因果贡献 |
| 页面版本变化 | 来源快照可能不对应生成时点 |
| 随机性及时间漂移 | 单次结果不具代表性 |
| 界面与地区差异 | Web、App、API 结果不能默认等价 |
| 个性化 | 账户与授权记忆影响可比性 |
| 商业数据缺失 | 卡片、推荐及交易来源难以完全归因 |
| 人工标注偏差 | 实体及推荐语义可能存在分歧 |
| 矩阵简化 | 有序等级归一化与阈值需检验；低覆盖率可造成选择偏差 |

本文使用公开论文、官方技术资料及企业知识治理研究构建方法论，未重新执行原论文的完整原始数据分析，也未实际采集本文设计的 2,400 条跨平台回答。CAMR、商业归因断层、决策就绪内容及相关指标均属于本文提出的待验证工程化框架，并非行业标准。公开研究数据、虚构演示数据与实验计划应分别理解。

### 16.2 后续研究方向

| 方向 | 核心问题 |
|---|---|
| Citation Causal Attribution | 如何测量来源对答案的实际因果贡献 |
| Entity-conditioned Absorption | 实体关联如何影响内容贡献 |
| Recommendation Faithfulness | 推荐理由是否真实影响候选选择 |
| Cross-platform Citation Graph | 不同平台的来源网络有何差异 |
| Brand Prior Measurement | 模型先验品牌知识如何影响候选排序 |
| Context-aware GEO | 用户上下文如何改变品牌推荐 |
| Agent Decision Audit | 如何审计智能体采购与消费决策 |
| Commercial Attribution | 如何验证真实商业增量 |
| Evidence Freshness | 信息更新如何影响决策准确性 |
| GEO Benchmark | 如何建设具有代表性的长期评价基准 |

其中 Recommendation Faithfulness（推荐忠实性）尤其值得深入研究。引用忠实性关注模型是否真实依赖来源生成事实；推荐忠实性进一步追问，AI 给出的推荐理由究竟是候选选择的实际依据，还是候选确定后形成的解释。这将成为生成式推荐透明度、企业 GEO 归因与 Agent 决策审计的重要课题。

---

## 十七、结语

生成式 AI 正在改变信息、品牌与商业决策之间的关系。企业内容开始直接参与答案构建，企业知识与商业数据也可能进一步参与智能体的任务规划及消费决策。

然而，这种变化不能被简化为引用数量竞争。被检索不代表被引用；被引用不代表内容具有充分证据支持；内容被吸收不代表品牌被正确识别；品牌被提及不代表获得推荐；获得推荐也不意味着已经产生商业转化。

企业 GEO 的下一阶段，需要从以信源可见性为中心的评价，进入事实支持、实体治理、候选比较、决策质量及商业增量研究。

真正具有长期竞争价值的企业内容，不只是能够回答行业问题，而是能够在满足用户真实需求的前提下，提供准确、可验证、可比较的企业知识，并支持后续合理行动。

**GEO 的商业目标不是让 AI 尽可能多地引用企业，而是让企业在真实适用的场景中，有充分依据地进入 AI 的候选决策。**

当生成式 AI 从信息提供者逐步演变为决策辅助系统及任务执行系统，企业知识资产的价值将从信息可见性进一步延伸至决策参与与商业行动能力。这是 GEO 从内容优化走向企业智能增长基础设施的重要分界线。

---

## 参考文献与研究资料

[1] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., Deshpande, A. *GEO: Generative Engine Optimization*. ACM SIGKDD, 2024. arXiv:2311.09735v3. [原始论文](https://arxiv.org/abs/2311.09735v3)

[2] Liu, N., Zhang, T., Liang, P. *Evaluating Verifiability in Generative Search Engines*. Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 7001–7025. DOI: 10.18653/v1/2023.findings-emnlp.467. [原始论文](https://aclanthology.org/2023.findings-emnlp.467/)

[3] Gao, T., Yen, H., Yu, J., Chen, D. *Enabling Large Language Models to Generate Text with Citations*. EMNLP 2023. DOI: 10.18653/v1/2023.emnlp-main.398. [原始论文](https://aclanthology.org/2023.emnlp-main.398/)

[4] Wallat, J., Heuss, M., de Rijke, M., Anand, A. *Correctness is not Faithfulness in RAG Attributions*. 2024 年 12 月 23 日公开预印本. arXiv:2412.18004. [原始论文](https://arxiv.org/abs/2412.18004)

[5] Puerto, H., Gubri, M., Green, T., Oh, S. J., Yun, S. *C-SEO Bench: Does Conversational SEO Work?* 2025 年 6 月首次公开，10 月 20 日修订. arXiv:2506.11097v3. [原始论文](https://arxiv.org/abs/2506.11097v3)

[6] Schulte, J., Bleeker, M., Kaufmann, P. *Don't Measure Once: Measuring Visibility in AI Search (GEO)*. 2026 年 4 月 8 日，预印本. arXiv:2604.07585. [原始论文](https://arxiv.org/abs/2604.07585)

[7] Zhang Kai, He Xinyue, Yao Jingang. *From Citation Selection to Citation Absorption: A Measurement Framework for Generative Engine Optimization Across AI Search Platforms*. 2026 年 4 月 28 日首次公开，4 月 29 日修订，预印本. arXiv:2604.25707v2. [论文索引](https://arxiv.org/abs/2604.25707v2)；[HTML 全文](https://arxiv.org/html/2604.25707v2)

[8] Zhen, T., Liu, Y., Zhang, G., Niu, Y. *What Do Chinese-Language Generative Search Engines Cite and Surface? A Large-Scale Empirical Study*. 2026 年 7 月 17 日，预印本. arXiv:2607.15771. [原始论文](https://arxiv.org/abs/2607.15771)

[9] Chen, M., Koudas, N. *What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO)*. 2026 年 10 月 10 日，预印本. arXiv:2610.15033. [论文索引](https://arxiv.org/abs/2610.15033)；[HTML 全文](https://arxiv.org/html/2610.15033v1)

[10] Tian, Z., Chen, Y., Tang, Y., Liu, J., Jia, R. *Diagnosing and Repairing Citation Failures in Generative Engine Optimization*. 2026 年 3 月 10 日首次公开，11 月 23 日修订；arXiv v2 标注已获 NeurIPS 2026 接收. arXiv:2603.09296v2. [论文索引](https://arxiv.org/abs/2603.09296v2)；[HTML 全文](https://arxiv.org/html/2603.09296v2)

[11] Google Search Central. *Optimizing your website for generative AI features on Google Search*. 官方技术文档. [原始资料](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

[12] OpenAI. *Shopping with ChatGPT Search*. 官方产品文档. [原始资料](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search)

在线资料复核日期：2026 年 12 月 4 日。

---

## 关于作者

**秋鲸 Quinn｜品牌战略与智能增长研究者，企业品牌咨询与增长实践者。**

长期关注生成式 AI 对信息分发、品牌认知、商业决策及企业增长机制的重构，研究方向涵盖 GEO（生成式引擎优化）、生成式信息检索、企业知识工程、品牌实体治理、Personal Agent 与 Agentic Commerce。结合品牌战略咨询、企业增长与 GEO 工程化实践经验，持续研究 AI 技术机制与企业经营之间的关系，聚焦从信息可见性、品牌决策参与到智能体商业行动的增长路径与方法论。


GitHub：[QiujingQuinn](https://github.com/QiujingQuinn)

## 版权声明

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

本文为作者原创研究作品。公开阅读不代表授予开源许可；引用请注明作者及原文链接。第三方研究资料的权利归各自权利人所有。
