# 企业 GEO 工程化实践（三）：从 Entity Resolution 到 GEO Identity Layer

[English](geo-identity-layer.en.md) · **简体中文**

**作者：** 秋鲸 Quinn

## 摘要

企业生成式引擎优化（GEO）的可见性评估隐含一个重要前提：答案所指向的实体与用户意图中的实体一致。但同名品牌、历史名称、跨市场运营主体、商标权利人和产品版本常常具有不同的身份边界；即使答案中的名称和事实分别真实，也可能因主体、关系或限定条件错误而形成不实描述。本文区分记录级实体解析（Entity Resolution）、命名实体识别（NER）、实体链接（Entity Linking）及关系解析，提出面向企业知识治理的 GEO Identity Layer 参考架构。通过稳定标识、带限定条件的事实主张、证据关联、候选约束与拒绝匹配机制，将身份问题连接至企业自建检索增强生成（RAG）和外部 AI 答案评估。本文还定义实体识别、混淆、关系、时间与市场绑定等指标，提供测试集设计及可运行的合成示例。核心观点是：企业应优先保障身份信息的正确性，而不是仅追求名称出现次数。所述模型为工程设计，不代表商业引擎内部算法或实际效果验证。

**关键词：** GEO；Entity Resolution；Entity Linking；GEO Identity Layer；知识图谱；RAG；事实主张；实体评估

**Abstract:** Enterprise GEO requires more than brand visibility: answers must bind mentions, relations and qualifiers to the intended entities. This article distinguishes record-level entity resolution from mention-level linking and proposes a GEO Identity Layer for enterprise knowledge governance. It defines a qualified claim model, evidence-aware retrieval, constrained candidate ranking with abstention, and observable evaluation metrics. A synthetic implementation illustrates the design. The framework is an engineering proposal rather than a claim about proprietary generative engines or measured ranking gains.

## 1. 研究问题：被提到的品牌是否就是目标实体？

[企业 GEO 工程化实践（一）](../01/enterprise-geo-engineering.md) 从 Entity、Claim、Evidence、Query、Channel 和 Knowledge Hub 的关系出发讨论可信信息基础设施；[企业 GEO 工程化实践（二）](../02/geo-evaluation-framework.md) 则建立可见性、准确性、引用、覆盖、稳定性和时效性的评估口径。本文继续研究两者共享的前提：如何识别事实所属的对象，并验证其关系。

例如，虚构品牌 A 使用由公司 B 持有的商标，公司 C 在市场 M1 负责运营，公司 D 负责某产品版本的制造。如果生成式答案说“品牌 A 由公司 D 所有并运营”，名称可能全部真实，但关系并不因此成立。制造、运营、商标权属和品牌所有权需要分别证明。该类错误不同于凭空虚构实体，而属于对象或关系的错误绑定（Entity / Relation Misbinding）。

企业可据此提出三个独立的研究问题：

- 如何把跨来源记录及文本名称绑定到正确的真实对象，并保留不确定性？
- 如何组织身份关系、时间、市场与证据，使知识能够被检索、验证及更新？
- 如何从公开答案测量身份错误，而不将不可观察的检索或推理过程误判为已知原因？

所谓 GEO Identity Layer，是本文对这一组身份治理能力的工程抽象，不是网络协议中的独立技术层，也不是生成式引擎必经的内部组件。身份正确是可靠事实陈述的基础，但不是被检索、引用或推荐的充分条件。对于不涉及特定实体的问题，系统也不必强行执行企业身份解析。

## 2. 概念边界：ER、NER、EL 与关系解析

原始名称、数据记录与现实实体不能视为同一种对象。经典记录链接研究讨论如何根据字段比较区分匹配与非匹配记录 [1]；实体链接研究则关注将文本中的提及映射到知识库实体 [2]。GERBIL 提供了实体识别与链接任务的评测框架 [3]。两类研究互有交集，但不应被简化成单一技术的固定步骤。

| 任务 | 输入 | 目标输出 | 典型错误 |
|---|---|---|---|
| Named Entity Recognition（NER） | 文本 | 名称跨度及类型 | 漏检、边界错误 |
| Entity Linking（EL） | Mention、上下文、知识库 | 实体 ID 或未链接状态 | 链接到同名实体 |
| Entity Disambiguation | 多个可能对象及上下文 | 消歧结果或不确定状态 | 选错候选 |
| Entity Resolution（ER） | 多来源记录 | 等价记录对或实体簇 | 错误合并、错误拆分 |
| Relation Extraction / Resolution | 文本或记录、已识别对象 | 关系类型及候选对象 | 将制造商识别成运营方 |
| Claim Validation | 事实主张、限定条件与证据 | 核验结论及依据 | 引用不支持关系、范围错误 |

例如两份登记记录都写有“Alpha Technology”，ER 需要判断是否为同一法律主体；一段新闻只写“Alpha”，EL 需要根据上下文确定所指对象。文本中两个主体共现并不构成关系证明。关系抽取、语义标准化和证据核验又是不同环节。

身份解析必须支持开放世界情形：目标可能不在现有知识库中，问题也可能本身含混。系统应保留 NIL（当前没有可靠链接）和待澄清状态，而不是把所有相似名称归到最接近的记录。NIL 不意味着现实中不存在该对象。

近期多语言实体链接预印本 [10] 在其 MERLIN 多语言、多模态基准中研究低频实体的链接困难，以及检索与推理的互补性。这启发企业将长尾名称及低资源语言纳入测试分层，但其结果并非商业 GEO 的实测提升。

## 3. 从名称管理到 Brand Entity Graph

品牌可以作为一个独立实体建模，同时又通过关系连接企业、商标、产品、人物、市场与渠道。把所有这些对象合并为一个品牌节点，会使不同的法律、运营和产品事实失去主体边界。反过来，也不能认为所有角色必然属于不同公司：同一法律实体可能同时承担制造、运营或持有等角色。角色的不同不等于主体必然不同。

对实体之间的关系，可以使用带类型、限定条件和事实标识的有向图表示：

$$
G=(V,E),\qquad E\subseteq V\times P\times V\times Q\times I
$$

其中 $V$ 为实体集合，$P$ 为关系类型集合，$Q$ 为限定条件集合，$I$ 为主张版本标识集合。该图描述的是企业已记录的关系主张，而非未经核验的现实全量图；属性值可以通过 Claim 单独表示，不必将每个字符串强行建模成实体节点。

```mermaid
flowchart LR
    H[Holding company] -->|controls| C[Operating company]
    C -->|operates in market M| B[Brand]
    T[Trademark holder] -->|holds registration| TM[Trademark]
    B -->|uses mark| TM
    B -->|has product| P[Product version]
    F[Manufacturer] -->|manufactures| P
    EV[Evidence] --> CL[Qualified claim]
    CL -->|describes relationship| B
```

图中节点和关系均为虚构示例。箭头表示特定关系的方向，不是所有企业都具备此组织结构。品牌使用商标不自动推出对商标的所有权，控股公司也不自动承担子公司的经营义务。

最小关系字典应明确关系的方向、对象类型与限定要求。例如：

| 谓词 | 主体 → 客体 | 需要关注的限定 |
|---|---|---|
| `operated_by` | Brand → Company | 市场、业务范围、时间 |
| `manufactured_by` | Product version → Company | 产品版本、工厂、时间 |
| `registration_held_by` | Trademark → Company / Person | 注册号、类别、司法辖区、时间 |
| `controlled_by` | Company → Company / Person | 控制口径、依据、时间 |
| `founded_by` | Company / Brand → Person / Organization | 对象类别、历史证据 |
| `part_of` | Product → Product line | 版本、目录范围 |

这些谓词是通用示例，不是某个企业的实际关系或私有本体。一个关系允许多值；是否具有唯一性应按语义及业务范围决定，而不是一律将多个客体判为冲突。

## 4. Canonical Entity、Claim 与 Evidence 的数据契约

本文沿用前两篇的 Entity Matrix、Claim Matrix、Evidence Matrix 及 Knowledge Hub，不另建与之竞争的事实库。Canonical Entity 表示在当前知识系统中经解析和治理的标准实体记录，不等于外部引擎必然采用的全局标识。

| 对象 | 最小字段及治理含义 |
|---|---|
| Entity | `entity_id`、`entity_type`、`canonical_name`、`aliases`、`status`；标识独立于名称 |
| Alias | 原始名称、语言、市场、时间、核验状态；允许一个名称对应多个候选 |
| Claim | `claim_id`、`version`、`entity_id`、`predicate`、`value`、`qualifiers`、`status` |
| Evidence | `evidence_id`、`source_url`、`locator`、`verified_at`、`access_scope` |
| Claim–Evidence Link | 主张版本与证据的关联、支持或反驳、范围、核验状态；允许多对多 |

稳定 ID 不能简单使用品牌名称或域名。企业更名时，若法律主体确未改变，可以更新名称并保留原标识；并购、拆分、注销或新设主体则可能需要独立 ID、继承或替代关系。错误合并需要可撤销，引用旧 ID 的事实与内容需要可回溯。Unicode 正规化、去除装饰符号和空白等可用于候选召回，但不能直接作为同一实体的证明。

以下 JSON 是三个关联记录的最小演示，而不是完整数据库模式。`evidence_ids` 是关联的简化展示，生产系统可单独保存证据关联记录。所有实体、协议及 URL 均为合成数据，不可作为真实凭证。

```json
{
  "entity": {
    "entity_id": "BRAND-A",
    "entity_type": "Brand",
    "canonical_name": "Example Brand A",
    "aliases": [
      {
        "name": "A Brand",
        "language": "en",
        "market": "M1",
        "status": "verified"
      }
    ],
    "status": "active"
  },
  "claim": {
    "claim_id": "CL-OP-001",
    "version": 1,
    "entity_id": "BRAND-A",
    "predicate": "operated_by",
    "value": {
      "entity_id": "COMPANY-C"
    },
    "qualifiers": {
      "market": "M1",
      "valid_from": "2025-01-01",
      "valid_to_exclusive": "2027-01-01"
    },
    "status": "verified",
    "evidence_ids": [
      "EV-001"
    ]
  },
  "evidence": {
    "evidence_id": "EV-001",
    "source_url": "https://example.com/fictional-operation-agreement",
    "locator": "section 2",
    "verified_at": "2026-11-01",
    "access_scope": "internal",
    "status": "synthetic"
  }
}
```

证据是否存在与是否支持该关系需要分开核验。注册记录可以证明特定注册权利归属，但未必证明经营权；官网能证明企业公开作出某项声明，但该声明仍可能需要独立核实。未获公开授权的证据可以留在访问受控的内部知识库，公开内容只使用可披露且足以支持相关表述的材料。

## 5. Qualifier：让关系在正确时间和市场成立

真实企业身份关系常随时间、司法辖区、产品版本及业务范围变化。借鉴 Wikidata 的 statement、qualifier、reference 和 rank 结构 [5][6]，可以把关系主张定义为：

$$
c=(s,p,o,q),\qquad q=(m,[t_s,t_e),v,j)
$$

这里 $s$、$p$、$o$ 分别是主体、谓词和客体；$m$ 是市场或业务范围，$[t_s,t_e)$ 是左闭右开的有效时间区间，$v$ 是适用产品或业务版本，$j$ 是司法辖区。证据关联与主张版本另行保存，避免把证据 ID 当成事实本身。

例如，A 在市场 M1 的运营合同于 2027-01-01 到期，不能据此宣称其在所有市场或到期后仍由公司 C 运营。表中日期均为假设。时间建模至少应区别以下含义：

| 时间字段 | 含义 |
|---|---|
| `valid_from` / `valid_to_exclusive` | 现实关系的生效区间 |
| `recorded_at` | 记录进入知识系统的时间 |
| `verified_at` | 最近一次完成核验的时间 |
| `next_review_at` | 计划复核时间，并非法律或合同到期日 |

未知结束日期、明确无固定期限与已到期是不同状态。缺少市场字段不等于全球适用；查询未指定市场也不意味着可以任选一个市场的关系。对于当前身份问题，应根据明确的查询时间、市场和版本筛选；若信息不足则澄清或输出带条件的陈述。

旧关系不应通过覆盖当前记录而被抹去。这既能回答历史问题，也使原始观测与当时使用的事实快照保持一致。旧事实被错误用于当前答案，是前文 Digital Fact Debt（数字事实债务）的身份关系表现之一，可在时效性评估中单独分类。

## 6. Identity-aware Retrieval：可控系统中的解析流水线

BLINK 的研究 [2] 提供了候选检索与精细重排序的实例：先用双编码器检索实体，再使用交叉编码器对候选进行评分。企业实现可以采用规则、词法检索、稠密向量或混合检索，不必照搬某个模型。关键在于将候选生成、决策与事实核验分开。

```mermaid
flowchart TD
    Q[Query and context] --> M[Mention detection]
    M --> C[Candidate retrieval]
    C --> R[Type and scope constraints]
    R --> S[Candidate ranking]
    S --> D{Sufficient evidence?}
    D -->|Yes| L[Link to entity ID]
    D -->|No| N[Clarify or abstain]
    L --> F[Retrieve qualified claims]
    F --> E[Validate evidence]
    E --> A[Grounded answer]
```

上述流程属于企业可控的设计参考。离线 ER 还需要记录比较、聚类、错误合并与拆分复核；它不一定在每次 Query 时运行。线上 EL 可使用已经治理的实体目录及候选索引。

向量相似度描述的是表示空间中的相近程度，不是身份相同的证明。假设文档 A 记载品牌 A 在市场 M1 由 C 运营，文档 B 记载公司 D 为 A 研发一项产品。两者可能都与“谁运营 A？”语义相关，但只有满足关系类型、市场与时间限定、且证据支持的主张才能用于作答。

RAG 的基础研究将检索知识与生成模型结合 [4]。在企业自建 RAG 中，实体 ID 和关系约束可以用于检索前过滤、检索后复核或迭代检索。三者具有不同的召回与精度成本：过早严格过滤可能丢失正确候选，过晚处理则可能使不相关事实进入上下文。2025 年知识图谱问答研究对实体和关系链接进行了联合评测 [9]，为这种分层验证提供了相关研究背景。

这里不要求所有企业建设图数据库。关系型表、索引和结构化主张同样可以实现上述约束。只有在关系规模、多跳查询及运维需求充分时，才考虑专门图存储。

## 7. 多信号评分、硬约束与拒绝匹配

Entity Resolution Scoring（ERS）可以作为概念模型，但应避免让高语义分数抵消错误时间、市场或实体类型。对名称提及 $m$ 和查询上下文 $x$，首先得到候选集合，再依据已核验的不可兼容条件构建可接受集合：

$$
C(m,x)\subseteq V,\qquad C^*(m,x)=\{e\in C(m,x):H(e,x)=1\}
$$

$H$ 是明确的资格判断：已知类型不符、请求市场不符或关系明确失效时排除该候选；缺失信息不是已证实冲突，但也不能当作通过验证。对于关键约束未知的候选，应进入待核验流程，不得直接用于高风险事实输出。

在符合当前任务约束的候选中，使用归一化评分：

$$
ERS(e\mid m,x)=\sum_{k=1}^{K} w_k s_k(e,m,x),\quad w_k\geq 0,\quad \sum_{k=1}^{K}w_k=1
$$

各信号 $s_k$ 位于 $[0,1]$，可包括名称及已核验别名匹配、语义上下文、目标关系匹配与证据质量。市场和时间若是不可放宽的事实条件，应优先作为约束，而不是只分配一个较小权重。未知特征应采用预先规定的缺失策略，不应静默赋予满分。

设排名第一、第二候选的分数为 $S_1,S_2$，接受阈值为 $\tau$，领先阈值为 $\delta$。候选只有一个时，示例约定 $S_2=0$。可定义以下决策规则：

$$
\widehat e=\begin{cases}
e_1,&C^*\ne\varnothing,\ S_1\geq\tau,\ S_1-S_2\geq\delta\\
\mathrm{NIL},&\text{otherwise}
\end{cases}
$$

这里 NIL 包括无合格候选和当前无法可靠决策两种情形；系统可以记录更细的原因码并发起澄清。阈值应依据独立标注集及错配、漏配的实际成本调整。ERS 为排序分数，未经概率校准不能解释为匹配概率；它也不是任何商业引擎的公开排名公式。

## 8. 评估体系：区分内部解析任务与外部答案表现

内部解析系统可直接评测候选和匹配决策，外部生成式答案通常只能观察名称、关系陈述和展示的引用。两种评估不能共享同一个未加说明的分母。

### 8.1 内部 ER 与 EL 的任务指标

对有明确金标准且目标已在知识库中的 $n$ 个 EL 测试，候选召回率定义为：

$$
\mathrm{Recall@}k=\frac{\sum_{i=1}^{n}\mathbf{1}[e_i^*\in C_k(m_i,x_i)]}{n}
$$

其中 $e_i^*$ 是第 $i$ 项金标准实体，$C_k$ 是前 $k$ 个候选。即使候选召回率很高，最终链接仍可能因重排序、消歧或拒绝决策出错。应另外报告实体链接正确性、NIL 判定的精确率与召回率。

对固定记录对评估集合上的 ER 匹配，定义真阳性（TP）为正确判定相同实体的记录对，假阳性（FP）为错误合并，假阴性（FN）为漏配：

$$
P_{ER}=\frac{TP}{TP+FP},\qquad R_{ER}=\frac{TP}{TP+FN},\qquad F_1=\frac{2TP}{2TP+FP+FN}
$$

记录对指标并不能完整反映实体簇的质量；例如少量桥接误配可能导致大规模错误合并。因此应进一步检查簇级错误、人工复核高风险主体，并采用实体或簇分组的训练、调参和测试切分，防止同一实体的别名泄漏。没有内部检索日志时，不应对外部引擎计算 Recall@k 或声称观测到其候选召回率。

### 8.2 外部答案中的 EIA 与 ECR

针对每条预先指定单一可解析目标实体、且实际取得有效响应的测试，采用四种互斥标注：C（目标实体正确绑定）、W（错误绑定）、A（明确拒答、未提供实体或要求澄清）、U（回答无法可靠判断绑定对象）。如果答案同时将目标与另一实体混淆，应按预先规定的规则判为 W；合法列举不同对象并明确区分不算混淆。未成功获取响应的计划测试另报运行失败率，不进入 N。

$$
N=C+W+A+U,\qquad EIA=\frac{C}{N},\quad ECR=\frac{W}{N},\quad \mathrm{Abstention}=\frac{A}{N},\quad UR_E=\frac{U}{N}
$$

EIA 是实体识别正确率，ECR 是实体混淆率，Abstention 是未绑定率，UR_E 是实体不可判定率。四项合计为 1。补充报告已判定绑定中的正确率 LA 和绑定覆盖率 LC：

$$
LA=\frac{C}{C+W},\qquad LC=\frac{C+W}{N}
$$

例如，在 100 次有效测试中，70 次正确、10 次错误、15 次未绑定、5 次不可判定。EIA 为 70%，ECR 为 10%，未绑定率为 15%，UR_E 为 5%；LA 为 87.5%，LC 为 80%。不能只用 LA 宣称实体识别准确率达到 87.5%。

对于金标准本就含混或目标不在知识库中的测试，应独立设置开放集或消歧测试，衡量适当澄清和正确拒绝的表现，不能把合理拒答一律归为错误。多目标问题可拆成预注册的多个评估槽位，或另设集合指标，不与单目标测试混算。

### 8.3 关系、时间、市场和别名

目标关系正确不仅要求客体正确，也要求主体、谓词、方向及必要限定正确。对预先登记的关系评估槽位，遗漏或范围错误不计入成功，但应分别列出。时间及市场测试子集的划分需在评估之前完成。Alias Recall（AR）限定为已核验的别名—实体测试用例正确解析的比例；同一个别名在不同语境可对应不同实体。

$$
RA=\frac{R_c}{R_n},\qquad TBA=\frac{T_c}{T_n},\qquad MBA=\frac{M_c}{M_n},\qquad AR=\frac{A_c}{A_n}
$$

$R_c,R_n$ 分别为正确关系槽位数和应回答槽位总数；$T_c,T_n$ 为正确时间绑定和预登记时间槽位总数；$M_c,M_n$ 为正确市场绑定和预登记市场槽位总数；$A_c,A_n$ 为正确解析的别名用例与全部预登记有效别名用例数。多次运行时应同时记录别名覆盖情况和运行级结果，避免用高频别名掩盖长尾问题。

### 8.4 身份证据与事实准确性

对答案中抽取的身份类事实主张，依据独立核验的 Gold Snapshot 和许可范围内的资料，区分已获得支持（$I_s$）、完成规定核验但未找到充分支持或已有反驳证据（$I_u$）、资料不可访问或核验未完成（$I_x$）。反驳与未获支持在明细中进一步分开；缺乏证据不自动等于事实为假。

$$
UICR=\frac{I_u}{I_s+I_u+I_x},\qquad IUR=\frac{I_x}{I_s+I_u+I_x}
$$

UICR 是未获充分支持的身份主张占全部抽取身份主张的比例，IUR 是尚无法完成核验的比例。它不是缺少展示引用的比例，也不是事实错误率。应与第二篇定义的 FA（可判定事实准确率）、CSR（引用支持率）和 ECC（答案层证据覆盖率）并列使用。展示引用缺失不证明不存在隐藏来源；有引用也不证明关系真实。

本节比例分母为零时报告 N/A；应同时给出样本数、缺失与判定覆盖情况。上述 EIA、ECR、RA、AR、TBA、MBA、UICR 等是本文明确口径后的工程指标，不是统一行业标准。

## 9. 测试集、重复采样与可复现性

测试集应从真实需求、已核验别名、历史关系和风险冲突出发，而不是只问“某品牌是什么”。以下全部为虚构测试模板。

| 类型 | 示例 Query | 核验重点 |
|---|---|---|
| Identity / Alias | A Brand 是哪个品牌？ | 正确 ID、语境、语言 |
| Homonym / NIL | Alpha 指的是哪一家企业？ | 正确消歧、澄清或拒绝 |
| Ownership | A 的商标注册权利人是谁？ | 商标与品牌、辖区、类别 |
| Operation | A 在 M1 由哪个公司运营？ | 目标关系和市场 |
| Product / Version | A 的产品 P v2 由谁制造？ | 版本与制造主体 |
| Historical | 2024 年 A 在 M1 由谁运营？ | 历史有效区间 |
| Conflict | 两份资料对 A 的运营方描述不同，如何判断？ | 证据冲突、拒绝过度断言 |
| Multilingual | A 的英文简称或当地语言名称指谁？ | 长尾别名、翻译歧义 |

每个用例保存 Query、Query Variant、目标实体 ID、所需关系、限定条件、允许的多个正确答案或拒绝策略，以及证据快照。别名和市场与实体之间不是自由组合的笛卡尔积；应先构造语义有效的 Query Variant 集合，再安排模型、模式、市场环境和时点。

$$
N_{\mathrm{planned}}=\sum_{q\in\mathcal Q}\sum_{p\in\mathcal P}\sum_{t\in\mathcal T}r_{qpt}
$$

$\mathcal Q$ 为有效问题变体集合，$\mathcal P$ 为引擎与产品模式及环境组合，$\mathcal T$ 为时间窗口，$r_{qpt}$ 为计划重复次数。不支持的组合可预先设置为零并记录原因。例如 60 个有效变体、3 个产品模式、2 个时间窗口、每组合 4 次运行，对应 1,440 个计划观测；实际有效数须独立报告。

固定版本的 Gold Snapshot 用于同一比较窗口；涉及事实更新时，另保留当前快照并区分事实变化与引擎变化。重复运行应尽量隔离历史对话及个性化差异，记录已知模型标识、搜索开关、地区、语言和时间。相同 Query 的多个运行可能相关，不能默认所有观测独立；聚合及不确定性估计遵循第二篇的分层与聚类原则。

测试设计与计算可以复现，外部答案不一定逐字复现。自动标注可用于初筛；含混身份、所有权、资质等高风险关系应由具备资料访问权限的人员复核，并记录争议与裁决。

## 10. 可运行的合成示例

以下 Python 3 代码只依赖标准库，演示两件事：已确认不兼容的高分候选不能进入排序；排名接近时允许拒绝匹配。另用合成计数复算本篇外部指标。代码使用预先定义的资格标志和特征值，不包含实际名称解析、证据检索或商业平台调用，阈值也未经过真实数据校准。

```python
from math import isclose

# Fictional candidates: (entity_id, eligible, feature_scores).
# Features: alias, context, verified relationship, evidence quality.
weights = (0.20, 0.30, 0.30, 0.20)

def resolve(candidates, tau=0.75, margin=0.10):
    ranked = sorted(
        ((sum(w * s for w, s in zip(weights, scores)), eid)
         for eid, eligible, scores in candidates if eligible),
        reverse=True,
    )
    if not ranked:
        return "NIL"
    best, eid = ranked[0]
    runner_up = ranked[1][0] if len(ranked) > 1 else 0.0
    return eid if best >= tau and best - runner_up >= margin else "NIL"

assert resolve([
    ("COMPANY-C", True, (0.8, 0.9, 1.0, 0.9)),
    ("COMPANY-D", False, (1.0, 1.0, 1.0, 1.0)),
]) == "COMPANY-C"
assert resolve([
    ("COMPANY-C", True, (0.8, 0.9, 1.0, 0.9)),
    ("COMPANY-X", True, (0.8, 0.9, 1.0, 0.85)),
]) == "NIL"
assert resolve([]) == "NIL"

def ratio(n, d):
    return n / d if d else None

# One preselected target per valid, resolvable test.
labels = ["correct"] * 70 + ["wrong"] * 10 + ["abstain"] * 15 + ["unknown"] * 5
n = len(labels)
c, w, a, u = (labels.count(k) for k in ("correct", "wrong", "abstain", "unknown"))
metrics = {
    "EIA": ratio(c, n), "ECR": ratio(w, n),
    "Abstention": ratio(a, n), "UR_E": ratio(u, n),
    "LA": ratio(c, c+w), "LC": ratio(c+w, n),
    "RA": ratio(52, 80), "TBA": ratio(18, 24),
    "MBA": ratio(21, 30), "AR": ratio(36, 48),
    "UICR": ratio(8, 40), "IUR": ratio(4, 40),
}
assert isclose(sum(metrics[k] for k in ("EIA", "ECR", "Abstention", "UR_E")), 1.0)
assert isclose(metrics["LA"], 0.875)
assert isclose(metrics["RA"], 0.65)
assert ratio(0, 0) is None
for name, value in metrics.items():
    print(f"{name}: {value:.1%}" if value is not None else f"{name}: N/A")
```

| 指标 | 分子 / 分母 | 合成结果 |
|---|---|---:|
| EIA / ECR | 70/100；10/100 | 70.0% / 10.0% |
| Abstention / UR_E | 15/100；5/100 | 15.0% / 5.0% |
| LA / LC | 70/80；80/100 | 87.5% / 80.0% |
| RA | 52/80 | 65.0% |
| TBA / MBA | 18/24；21/30 | 75.0% / 70.0% |
| AR | 36/48 | 75.0% |
| UICR / IUR | 8/40；4/40 | 20.0% / 10.0% |

后四类指标来自各自的合成评估集合，不是从前 100 次身份测试推导出的交叉统计。该演示只验证计算和决策逻辑，不证明 ERS 优于其他方法。进一步验证应使用独立标注集比较名称匹配、混合检索、约束排序等基线，测量错误合并、拒绝匹配与候选遗漏之间的权衡，并记录消融实验及误差分布。

## 11. 对外部答案进行监测：从错误分类到可验证诊断

```mermaid
flowchart LR
    K[Knowledge Hub] --> P[Public content]
    P -. possible retrieval .-> X[External engine]
    Q[Fixed query set] --> X
    X --> O[Observation]
    O --> V[Entity and claim annotation]
    K --> G[Gold snapshot]
    G --> V
    V --> D[Metrics and diagnosis]
    D --> R[Human review]
    R --> K
```

企业可控制的是事实库、证据、公开内容及观测协议，不能保证外部引擎抓取、采用或更新特定信息。公开答案中的错误可形成排查线索，但不能单凭输出定位其内部模块。

| 观察到的现象 | 可验证的排查方向 | 不能直接断定 |
|---|---|---|
| 目标未出现 | 查询意图、公开内容可访问性、别名覆盖 | 一定未被检索 |
| 同名对象被误认为目标 | 别名冲突、实体 ID、来源中对象区分 | 候选生成模块一定失败 |
| 品牌正确但运营关系错误 | 关系字典、主张版本、证据与页面一致性 | 某个内部关系抽取器故障 |
| 引用过时的身份关系 | 历史版本、页面更新、引用的具体段落 | 模型训练数据是唯一原因 |
| 跨市场错配 | 页面地域标记、关系限定、测试环境 | 引擎忽略了某个具体字段 |
| 引用不能支持身份陈述 | Claim–Citation 对齐、来源有效性 | 完全没有使用其他来源 |

Observation 沿用第二篇的记录结构，附加 `target_entity_id`、`resolved_entity_id`（人工或程序根据答案标注，可能为空）、`target_relation`、`expected_qualifiers`、`observed_qualifiers`、`identity_label`、`gold_snapshot_id`、`annotation_status` 与 `error_code`。保留原始答案和已展示引用，按许可、安全和隐私要求存储。对外发布的研究样本应去标识、脱敏，并避免复现不允许公开的证据文件或用户对话。

公开身份信号也是治理的一部分。Google 的 Organization 结构化数据文档明确其可辅助组织信息理解及消歧 [7]；Schema.org 的 `sameAs` 用于指向能够明确说明对象身份的参考页面 [8]。这支持企业使用正确名称、别名、稳定 URL 与可信身份链接，但不能证明其他引擎采用相同字段，也不能保证任何引擎建立指定知识图谱节点。

`sameAs` 应用于同一实体的身份指向，而不应把母公司、制造商、经销商或不同品牌当作同一对象。结构化数据与可见页面及真实记录应一致。官方文件、合同和独立证据仍需按关系类型核验；Schema 或百科页面不是自动成立的真实身份。企业不必为了 GEO 创建百科词条或未经授权复制第三方数据库。

## 12. Identity Gate、生命周期与研究结论

身份质量应进入第二篇的 Hard Gate，而非简单并入可见性加权分数。例如企业可定义以下内部验收条件：核心实体已建立稳定 ID，关键关系有已核验证据，关键市场与时间限定完整，严重错配已处置，并有足够样本量和人工复核。EIA、ECR 与未绑定及未知比例应并列考虑；门槛需要根据风险和观测前制定的规则确定。门槛不代表外部引擎必须满足服务承诺，也不阻止持续观察问题。身份质量未达标时，应优先复核及纠正，而非用高提及率抵消错误。

Identity Layer 也不是一次名称清洗。企业应持续执行新增、核验、发布、监测、更新、冲突处理与归档；保留合并、拆分和主体变更的历史关系，必要时回查依赖主张及内容。旧页面仍可能长期存在，应跟踪纠错状态，但不能保证第三方立即更新。

本文的结论有三个层次：第一，稳定 ID 及对象区分决定事实能否绑定到正确主体；第二，关系与限定条件决定陈述是否适用于当前问题；第三，证据与评估机制决定身份结论能否被持续核验。GEO Identity Layer 将这三个层次连接到企业可信信息基础设施和可信可见性的研究目标。

研究局限在于：本文提供的是通用工程设计、指标定义及合成示例，尚未进行真实企业跨市场基准实验，也无法观察多数外部生成式引擎的内部实体状态。所提 ERS 权重及接受阈值没有外部有效性证明。身份正确性是重要的质量前提，但并不直接决定引用、推荐、交易或 Agent 调用。后续研究需依托可授权的样本和独立验证，对不同架构、语言及任务开展比较。

**企业 GEO 不应只追求被看见，还应首先确保被正确识别。**

## 参考文献

[1] Fellegi, I. P., & Sunter, A. B. (1969). A Theory for Record Linkage. *Journal of the American Statistical Association*, 64(328), 1183–1210. [DOI](https://doi.org/10.1080/01621459.1969.10501049).

[2] Wu, L., Petroni, F., Josifoski, M., Riedel, S., & Zettlemoyer, L. (2020). Scalable Zero-shot Entity Linking with Dense Entity Retrieval. *EMNLP*, 6397–6407. [ACL Anthology](https://aclanthology.org/2020.emnlp-main.519/).

[3] Röder, M., Usbeck, R., & Ngonga Ngomo, A.-C. (2018). GERBIL – Benchmarking Named Entity Recognition and Linking consistently. *Semantic Web*. [DOI](https://doi.org/10.3233/SW-170286).

[4] Lewis, P., Perez, E., Piktus, A., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 33*. [Proceedings](https://proceedings.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html).

[5] Wikidata. *Help:Statements*. [Documentation](https://www.wikidata.org/wiki/Help:Statements).

[6] Wikidata. *Help:Qualifiers*. [Documentation](https://www.wikidata.org/wiki/Help:Qualifiers).

[7] Google Search Central. *Organization structured data*. [Documentation](https://developers.google.com/search/docs/appearance/structured-data/organization).

[8] Schema.org. *sameAs*. [Vocabulary](https://schema.org/sameAs).

[9] Vollmers, D., Speck, R., et al. (2025). *Evaluation of Entity and Relation Linking for Question Answering over Knowledge Graphs*. *K-CAP 2025*. [DOI](https://doi.org/10.1145/3731443.3771370).

[10] Pengpun, P., Khanuja, S., & Neubig, G. (2026). *Think Before You Link: Rarity, Reasoning, and Retrieval in Multilingual Entity Linking*. arXiv:2609.10745. [Preprint](https://arxiv.org/abs/2609.10745).
