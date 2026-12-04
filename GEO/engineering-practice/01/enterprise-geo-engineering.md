# 企业 GEO 工程化实践（一）：从 Claim、Evidence、RAG 到生成式 AI 引用监测

[English](enterprise-geo-engineering.en.md) · **简体中文**

**作者：** 秋鲸 Quinn

## 摘要

生成式搜索将信息检索、证据选择和答案生成连接起来，使企业面临的不仅是网页可见性问题，还包括实体识别、事实一致性、证据可追溯性与答案准确性问题。本文从企业可控制的信息资产出发，提出以 Entity、Claim、Evidence、Query 和 Channel 为逻辑对象、以 Knowledge Hub 为治理中心的参考架构，并讨论检索增强生成（RAG）、内容发布、来源独立性、事实版本控制和生成式 AI 引用监测之间的关系。本文进一步给出可实现的数据结构、分项指标、重复采样方案与合成示例。核心观点是：企业 GEO 的长期价值不在于制造更多提及，而在于建立可维护、可验证、可纠错的机器可读可信信息基础设施。本文为工程设计研究，不报告商业平台干预实验，也不声称揭示平台排名算法。

**关键词：** GEO；知识工程；事实主张；证据管理；RAG；引用评估；实体治理；数据溯源

**Abstract:** This article frames enterprise generative engine optimization (GEO) as an information-engineering problem that extends beyond content visibility. It proposes a claim-centric reference architecture linking entities, claims, evidence, queries and channels through a governed knowledge hub. It distinguishes enterprise-controlled retrieval-augmented generation (RAG) from externally operated generative search and defines observable measures of factual accuracy, claim coverage and citation support. The proposed data structures, repeated-sampling protocol and synthetic example are design artifacts, not empirical evidence of ranking improvement. The central thesis is that durable enterprise GEO depends on machine-readable, verifiable and maintainable information infrastructure.

## 1. 研究问题与边界

企业开展 GEO 时，常把工作重点放在内容生产、渠道分发与品牌提及监测。这些工作能够成为工程系统的一部分，但不能替代事实治理：当产品版本、品牌归属或资质信息存在冲突时，增加页面数量并不会自动消除冲突。

本文讨论三个问题：

1. 企业如何将散落于文档、网站与业务系统中的信息转化为可核验的事实资产？
2. 如何让事实与证据进入可检索、可维护的内容体系，同时明确企业对外部生成式引擎的控制边界？
3. 如何把品牌提及、事实正确性、引用展示及引用支持关系分开测量，并形成纠错闭环？

Aggarwal 等在 KDD 2024 发表的 GEO 研究将生成式引擎中的内容可见性作为黑盒优化问题 [1]。本文并不将其研究对象重新定义为知识工程，而是从企业实施角度扩展讨论：可见性优化之前，需要具备可靠的信息输入；可见性提升之后，需要检验输出质量。

这里区分三类陈述：已发表研究及官方文档支持的事实；本文提出的工程建议；用于解释机制的合成示例。后两类不构成平台实测结果。

## 2. 从网页可见性到答案可验证性

传统搜索与生成式搜索并非互斥。生成式搜索可能基于搜索索引、实时查询、第三方数据源、预训练知识或其他工具生成答案；不同产品、模式、问题和时间点的处理路径可能不同。

```mermaid
flowchart TD
    A[企业事实与证据] --> B[可访问内容与授权接口]
    B --> C[搜索索引或检索系统]
    C --> D[传统搜索结果]
    C --> E[来源筛选与上下文构建]
    F[用户问题] --> E
    G[模型已有知识与其他工具] --> H[答案生成]
    E --> H
    H --> I[答案及可能展示的引用]
    I --> J[外部观测与事实核验]
    J --> A
```

*图 1. 概念性信息流。并非所有引擎均按此顺序执行，也不代表能够观察其内部检索日志。*

SEO 仍然承担可抓取性、索引资格、内容质量和网站组织等基础工作。GEO 的企业工程视角进一步关注实体与语义准确性、证据支持及最终答案表现。官方搜索文档也明确指出，基础 SEO 实践仍适用于其生成式搜索功能，并不要求额外的专用优化格式 [5]。

公开内容可访问只是必要条件之一，而不是被检索、采用或引用的保证。应明确区分：

| 阶段 | 含义 | 企业可观察性 |
| --- | --- | --- |
| 可访问与索引资格 | 内容能被允许的系统访问，满足相关技术条件 | 部分可验证 |
| 检索与上下文选择 | 来源被选入候选集合或生成上下文 | 外部引擎通常不可完整观察 |
| 提及（Mention） | 答案出现目标实体 | 可从回答观测 |
| 引用（Citation） | 答案展示可识别的来源引用 | 可从界面或接口观测（若提供） |
| 事实采用 | 答案表达与已核验事实一致 | 可进行语义核验，但不能单凭一致性证明来源归因 |
| 业务结果 | 可归因的访问、线索或其他结果 | 取决于归因数据和实验设计 |

引用不等于推荐，也不等于引用内容真正支持结论。Liu 等对生成式搜索的研究区分了引用完整性与引用准确性 [2]；ALCE 基准进一步将答案正确性和引用质量纳入评价 [3]。这为企业建立分项指标提供了研究基础。

## 3. Claim：企业事实治理的最小业务单元

本文将 Claim（事实主张）定义为：关于某个实体、能够在明确的适用条件下接受证据核验的事实性表述。它不是网页、关键词，也不等同于已经证实的事实。只有通过审核且在适用范围内有效的 Claim 才适合进入正式内容。

例如，“产品 A 在规定测试条件下典型续航约 2 小时”是一个 Claim；“产品 A 值得信赖”是评价性陈述，不能未经说明转写成客观事实。

每条事实至少包含主体、属性或关系、值、适用条件和时间范围。产品版本、销售市场、测试条件等限定信息尤其重要。两个具有不同限定条件的数值并不必然冲突；同一实体、同一属性、同一适用范围内互不兼容的值才需要进一步核验。

文章是事实主张的载体，而不是事实的唯一管理单元。同一主张可能出现于官网、产品说明、FAQ、媒体报道和销售资料中，因此应当维护主张与内容之间的多对多关系。

## 4. 五类逻辑对象与 Knowledge Hub

以下是面向公开研究的通用参考模型。五类对象不是必须采用五张物理表，也不是某一特定商业系统的专有架构；关系表与版本表可独立实现。

| 对象 | 职责 | 建议关键字段 |
| --- | --- | --- |
| Entity Matrix | 区分企业、品牌、产品、商标及其他主体 | `entity_id`, `entity_type`, `canonical_name`, `aliases`, `status` |
| Claim Matrix | 管理可核验的属性、关系与适用条件 | `claim_id`, `version`, `entity_id`, `predicate`, `value`, `qualifiers`, `status` |
| Evidence Matrix | 记录证据位置、来源、时间及授权 | `evidence_id`, `source_url`, `locator`, `verified_at`, `access_scope` |
| Query Matrix | 将用户意图映射至应回答的事实 | `query_id`, `intent`, `expected_claims`, `market`, `language` |
| Channel Matrix | 记录发布渠道、内容版本及传播角色 | `channel_id`, `channel_type`, `content_id`, `content_version`, `url` |

Knowledge Hub（企业知识中心）用于组织这些对象、控制访问、处理版本与审核状态。Content 是发布产物，Observation 是监测记录，二者分别通过发布关系和观察关系连接知识中心。

```mermaid
flowchart TD
    E[Entity Matrix] --> C[Claim Matrix]
    V[Evidence Matrix] --> L[证据关联与审核]
    C --> L
    Q[Query Matrix] --> H[Knowledge Hub]
    L --> H
    H --> P[Content 与版本]
    P --> D[Channel Matrix]
    D --> O[Observation]
    O --> R[复核与纠错]
    R --> H
```

*图 2. 企业 GEO 参考架构。箭头表达业务依赖与信息流，而非物理数据库外键。*

### 4.1 实体身份与关系

品牌不一定等于运营公司，商标权利人也不一定等于制造商。应为每类实体分配稳定标识，再通过带有时间与市场限定的关系描述归属、运营、生产、授权等事实。别名匹配只是身份识别的起点；无法消歧时应保留待核状态，而不是自动合并。

### 4.2 Claim 与 Evidence 的多对多关系

一条 Claim 可以由多个证据支持或反驳；同一证据也可以支持多条 Claim。建议单独维护 `claim_evidence` 关联，记录主张版本、证据编号、证据关系（支持、部分支持、反驳、无法判断）及审核结论。证据权威性与证据是否支持具体事实是两个不同维度。

以下 JSON 为虚构数据，日期、数值和编号仅用于说明设计：

```json
{
  "claim_id": "CL-001",
  "version": 1,
  "entity_id": "PRODUCT-A-V1",
  "predicate": "typical_battery_life",
  "value": 2,
  "unit": "hour",
  "qualifiers": {
    "product_version": "V1",
    "test_profile": "PROFILE-A"
  },
  "effective_from": "2026-01-01",
  "verified_at": "2026-08-01",
  "review_due_at": "2027-01-01",
  "status": "active"
}
```

| Evidence ID | 来源类型 | 定位信息 | 对 CL-001 v1 的关系 |
| --- | --- | --- | --- |
| EV-001 | 产品规格文档 | 第 2 节（示例） | 支持 |
| EV-002 | 同条件测试记录 | 表 1（示例） | 支持 |

复核日期不等于失效日期。对有明确有效期的许可、认证等记录，可另外设置 `valid_until`。证据原件可以受限访问；不应为提高机器可读性而将未获授权的内部文件全部公开。

## 5. 证据治理：来源角色、独立性与内容分区

### 5.1 来源类型与事实匹配

| 事实类型 | 优先核验对象 | 常见误区 |
| --- | --- | --- |
| 主体登记、许可状态 | 对应登记或监管机关记录 | 将品牌介绍等同于登记事实 |
| 专利与商标权利 | 相关权利数据库及法律状态 | 将申请、授权、有效状态混为一谈 |
| 产品参数 | 适用版本规格与测试资料 | 忽略使用条件或型号差异 |
| 科学与技术结论 | 原始研究及适用范围 | 用新闻摘要替代原始证据 |
| 企业声明 | 可追溯的第一方材料 | 将自我声明直接视为独立验证 |

来源评价应结合真实性、适用性、时效性、独立性和可追溯性，而非给网站域名赋予永久不变的可信分数。团体标准 T/CAPT 026—2026 可作为中国 GEO 服务可信传播与治理的行业参考 [8]；它并不是生成式引擎的算法规范。具体业务合规义务仍需独立判断。

### 5.2 内容数量不等于独立证据数量

若同一份企业声明被转载到 100 个网页，网页数量为 100，但可追溯的信息起源可能只有 1 个。这是合成示例，不是媒体样本调查。

应分别记录文档数量、原始来源组数量，以及可确认的独立支持来源数量。不同作者或域名也可能共享原始数据；对来源依赖关系未知的材料，不能自动计为独立证据。

### 5.3 事实、观点、营销表达分区

- **Fact Zone：** 保存经审核的事实主张及其证据、时间、适用条件。
- **Opinion Zone：** 保存观点、分析及判断，并记录作者、时间与依据。
- **Marketing Zone：** 保存获准使用的传播表达；其中的事实性部分应能追溯到对应的有效 Claim。

分区不是对内容价值的排序，而是防止观点、创意或预测被无意转化为已验证事实的治理措施。

## 6. RAG 与企业 GEO 的关系

Lewis 等提出的 RAG 将模型参数记忆与可检索的外部知识结合，用于知识密集型任务 [4]。现代系统可以采用不同检索、排序与上下文构造策略，不必遵循同一实现。

```mermaid
flowchart TD
    A[用户 Query] --> B[实体识别与检索]
    K[受控知识库] --> B
    B --> C[候选事实与证据]
    C --> D[时效与权限过滤]
    D --> E[生成与引用关联]
    E --> F[核验或拒答]
    F --> G[回答]
```

*图 3. 企业自建 RAG 的一种概念性流程。*

在企业自建 RAG 中，企业可以选择索引、检索器、权限策略、知识版本和评估集；在第三方生成式搜索中，企业主要控制自己发布的信息与访问权限，通常无法直接控制对方的索引、排序、检索与生成。

对外发布侧应优先保证重要信息可访问、结构清晰、语义完整、版本明确；在符合平台公开规则和授权范围的前提下提供结构化数据、页面或接口。不要把向量数据库、固定 chunk 长度或专用标记误认为外部引擎统一的收录要求 [5]。

RAG 不会自动保证真实性。检索可能遗漏信息，证据可能过期，生成可能错误归纳，引用也可能指向不支持结论的文档。应保留检索候选、证据位置及必要的审核记录，并对不足以支持回答的情况设置澄清或拒答逻辑。

## 7. 从 Query 到发布内容，再到纠错

Query Matrix 不应只是关键词列表。自然语言问题往往包含场景、主体、属性和限制条件，需要映射到预期事实集合，而不是强制生成一篇营销文章。

| Query | Intent | 预期 Claim / 处理策略 |
| --- | --- | --- |
| 产品 A 续航多久？ | 参数查询 | 根据型号与测试条件调用相应主张 |
| 产品 A 的新版和旧版有何区别？ | 版本比较 | 比较不同实体或版本的有效 Claim |
| 产品 A 适合我的使用场景吗？ | 适用性判断 | 根据场景澄清，提供有证据支持的限制 |

建议流水线为：意图识别 → 实体消歧 → 事实与证据检索 → 内容草拟 → 事实及合规核验 → 发布 → 外部监测 → 复核与纠错。

发布前应核对对外可披露权限、引用授权和风险等级；发布后应维护 URL、内容版本、渠道、事实版本及发布时间之间的关联。这样当一个 Claim 发生变化时，能够反查受影响的 FAQ、产品页面与其他内容。

对生成式系统的输入应按不可信数据处理。隐藏指令、伪造证据、语料投毒或试图操纵模型行为，不属于可信事实治理。OWASP 将提示注入列为生成式 AI 安全风险 [6]，NIST 的生成式 AI 风险管理文件也提供了更广泛的治理参考 [7]。对于自建系统，可采用最小权限、输入来源校验、人工审批和审计日志等控制，不能声称存在普遍有效的单一防护措施。

## 8. 生成式 AI 监测：分项评价而非黑盒排名

将一次独立的新会话测试作为一个观测单元。定义有效回答数为 $N$，有效回答必须具备足以执行相应评价的输出记录；系统故障、超时等另行报告。拒答或明确无结果应保留在有效回答集合中，不应因表现不佳而剔除。不同指标若需不同有效集合，应分别记录分母及缺失原因。

### 8.1 核心指标

品牌提及率：$m_i=1$ 表示第 $i$ 条有效回答明确提及目标实体，否则为 0。

$$
MR = \frac{\sum_{i=1}^{N} m_i}{N}
$$

事实准确率：$T$ 为回答中经核验正确的目标实体事实主张数，$F$ 为错误数，$U$ 为无法判定数。以下为可判定主张上的准确率，应同时报告 $U$ 与总量；不可判定率升高时，不宜单独比较准确率。

$$
FA = \frac{T}{T+F}
$$

核心事实召回率：$G_i$ 为问题 $i$ 在指定版本、市场与场景下的应答事实集合，$H_i$ 为回答中准确表达的应答事实集合。下式是跨观测的微平均：

$$
CR = \frac{\sum_i |G_i \cap H_i|}{\sum_i |G_i|}
$$

这里的召回是**答案层事实召回**，并非检索器的 Recall@k。

引用支持率：将可判断的“引用—主张”关联划分为充分支持 $S$ 或不充分支持 $B$（含部分支持和反驳），无法访问或无法判断的关联 $U_c$ 单独报告。

$$
CSR = \frac{S}{S+B}
$$

为避免只评价已经有引用的事实，另设答案层证据覆盖率：$C_s$ 是具有充分展示引用支持的事实主张实例数，$C_a$ 是应提供证据的事实主张实例总数。

$$
ECC = \frac{C_s}{C_a}
$$

当分母为零，指标记为 N/A 而非 0%。对不提供引用功能或观测接口的模式，不应把不可观察直接视为无引用；相关引用指标应注明不可测。引用支持与客观真实性仍需分别核验。

### 8.2 企业监测面板

| 层级 | 指标 | 统计口径 |
| --- | --- | --- |
| 知识治理 | 证据覆盖率 | 有充分且有效证据的在用 Claim / 在用 Claim |
| 知识治理 | 逾期复核率 | 超过复核日期仍未复核的在用 Claim / 应复核且设有日期的在用 Claim |
| 答案 | 品牌提及率、事实准确率、核心事实召回率 | 按 8.1 节 |
| 引用 | 引用展示率 | 有可见引用的回答 / 可观测引用功能的有效回答 |
| 引用 | 引用支持率、答案层证据覆盖率 | 按 8.1 节 |
| 来源 | 目标信源引用率 | 引用指定来源的回答 / 可观测引用功能的有效回答 |
| 纠错 | 纠错处理时长 | 错误发现至受控内容修订完成的时间 |
| 业务 | AI 来源访问与线索 | 有明确归因依据的访问与线索分别统计 |

不建议将上述指标直接相乘形成单一 GEO Score：它们的分母、误差、业务目标及可观察性不同。若企业需要内部综合评分，应独立公布归一化、权重、缺失处理、敏感性分析与适用范围，不得将其宣称为外部平台算法。

### 8.3 合成算例与可运行代码

下列 Python 3 示例使用虚构观测聚合数据，仅检验计算口径；未调用任何模型，也不代表项目成绩。

```python

def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def metrics(n, mentions, true, false, unknown,
            expected, recalled, supported, unsupported,
            citation_unknown, claims_supported, claims_requiring_citation):
    return {
        "mention_rate": ratio(mentions, n),
        "fact_accuracy": ratio(true, true + false),
        "fact_unknown_rate": ratio(unknown, true + false + unknown),
        "claim_recall": ratio(recalled, expected),
        "citation_support_rate": ratio(supported, supported + unsupported),
        "citation_unknown_rate": ratio(
            citation_unknown, supported + unsupported + citation_unknown
        ),
        "evidence_coverage": ratio(claims_supported, claims_requiring_citation),
    }


result = metrics(10, 6, 12, 3, 1, 20, 12, 7, 3, 2, 8, 16)
assert result["mention_rate"] == 0.6
assert result["fact_accuracy"] == 0.8
assert result["claim_recall"] == 0.6
assert result["citation_support_rate"] == 0.7
assert result["evidence_coverage"] == 0.5
assert ratio(0, 0) is None
```

上述算例中的引用关联数与事实主张实例数分别计量：一个引用可以关联多个主张，多条引用也可以共同支持一个主张；不能简单要求两者计数相等。引用证据覆盖可以基于多条引用共同充分支持的判断。

## 9. 可复现的黑盒观测设计

单次截图可以作为观察记录，但不能证明稳定提升或因果效果。建议预先固定 Query 集、适用市场、事实基准及标注规则，并记录采样条件。

| 字段 | 记录内容 |
| --- | --- |
| `observation_id` | 唯一观测编号 |
| `query_id`, `variant_id` | 核心问题及表达变体 |
| `engine`, `mode`, `version` | 引擎、搜索模式、公开可见版本；未知则记未知 |
| `observed_at`, `locale` | 时间、语言与区域 |
| `session_context` | 新会话、上下文及个性化条件 |
| `run_status` | 成功、拒答、超时、错误等 |
| `answer`, `citations` | 获准保存的原始回答及展示引用 |
| `gold_version`, `annotation_version` | 事实基准与评价规则版本 |

例如 100 个核心问题、每题共 3 种表达（含原始问法）、5 个引擎、每种组合独立运行 3 次，在一个时间窗口内计划得到：

$$
100 \times 3 \times 5 \times 3 = 4500
$$

这是计划运行数而非实际有效样本数，也不意味着 4500 次观测在统计上独立。相同核心问题的变体和重复运行往往相关。比较前后变化时，应保持采样条件一致，报告失访、故障、版本变更与引擎分层结果；必要时以核心 Query 为聚类单位估计不确定性。若要论证内容修改的因果影响，需要适当对照与干预设计，不能仅靠前后对比。

近期一项 GEO 综述预印本进一步强调可见性的多阶段与部分可观察性 [9]。这一研究方向也提示：应将可发现性、引用、事实采用及业务效果区分，避免以可见引用作为完整检索过程的替代变量。

## 10. 版本控制与 Digital Fact Debt

本文使用 Digital Fact Debt（数字事实债务）描述由过期、冲突、缺乏来源或适用条件不清的企业事实记录所累积的维护负担。这是本文采用的分析性术语，不宣称为首次提出的标准化概念。

当新版产品续航从 2 小时变为 3 小时时，旧版产品的历史规格未必失效。应先判断是同一实体的事实更正，还是新增产品版本。前者建立新 Claim 版本并记录替代关系；后者应建立独立实体或清晰限定条件，而非覆盖历史事实。

```mermaid
flowchart LR
    A[事实或证据更新] --> B[审核适用范围]
    B --> C[新版本或新实体]
    C --> D[定位受影响内容]
    D --> E[修订与重新发布]
    E --> F[重复观测]
    F --> G[记录剩余冲突]
```

Trace ID 可作为贯穿审核、发布和纠错事件的关联标识，但不能代替 Claim ID、Evidence ID 或版本号。建议在受控审计记录中保存事件时间、操作者角色、变更理由、引用证据和受影响内容。公开记录应删除客户身份、访问令牌、内部审核人员信息与未经授权的材料。企业无法保证第三方缓存、转载页面或生成答案立即同步，因而应区分自身内容修复与外部答案恢复。

## 11. 最小可行实现与自动化条件

企业不必在第一阶段部署复杂的 GEO SaaS、知识图谱或向量数据库。关键在于使事实、证据、内容与观察记录能够相互关联。

| 阶段 | 最小能力 | 扩展条件 |
| --- | --- | --- |
| 基础治理 | 表格或关系数据库、人工审核、内容清单 | 多主体、多版本或频繁更新 |
| 流程连接 | CMS、结构化导出、版本与权限控制 | 重复工作量、冲突数量增长 |
| 检索与辅助生产 | 在受控数据上进行检索与生成、保留证据关联 | 数据规模、问题复杂度与质量需求 |
| 持续观测 | 按固定样本重复测试、异常记录与纠错 | 多语言、多市场、多引擎或更高风险 |

自动抽取事实、自动匹配证据和自动监测可以降低部分人工成本，但需要分别评估抽取准确率、错误传播风险、授权条件与维护成本。应根据业务复杂性和风险选择自动化程度，而不是根据某个固定的 SKU 或 Query 数量设定技术门槛。

## 12. 局限与结论

本文给出的是通用工程架构和测量设计，不是已验证的商业平台优化算法。示例全部为合成数据，没有报告真实客户、跨引擎实验效果或转化率提升。外部生成式搜索的内部检索、上下文分配、推荐排序及模型更新通常难以完全观察；事实一致也不意味着模型确实使用了指定来源。测量协议仍需在实际项目中进行标注一致性、成本及纵向稳定性检验。

企业 GEO 不应只追求品牌在答案中的出现次数。更可持续的工程目标是：在明确实体和适用条件的基础上，提供可检索、可核验的事实与证据，持续观测答案质量，并使错误能够被定位与纠正。

**Machine-Readable Trust Infrastructure（机器可读可信信息基础设施）** 是本文对这一工程目标的概括，而不是生成式引擎已认可的排名因子。它将知识工程、内容工程、证据治理与评估连接起来，使企业在外部模型与产品发生变化时仍能维护自身的信息资产。

## 参考文献

[1] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. (2024). GEO: Generative Engine Optimization. *KDD 2024*, 5–16. [DOI](https://doi.org/10.1145/3637528.3671900) · [arXiv](https://arxiv.org/abs/2311.09735)

[2] Liu, N. F., Zhang, T., & Liang, P. (2023). Evaluating Verifiability in Generative Search Engines. *Findings of EMNLP 2023*. [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.467/)

[3] Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling Large Language Models to Generate Text with Citations. *EMNLP 2023*. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.398/)

[4] Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 2020*. [Proceedings](https://proceedings.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)

[5] Google Search Central. AI features and your website. 官方技术文档，核查于 2026-12-04. [Documentation](https://developers.google.com/search/docs/appearance/ai-features)

[6] OWASP GenAI Security Project. LLM01:2026 Prompt Injection. [Risk guidance](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)

[7] NIST. (2024). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1. [DOI](https://doi.org/10.6028/NIST.AI.600-1)

[8] 中国新闻技术工作者联合会. (2026). 生成式引擎优化（GEO）可信信息传播与信息生态治理规范. T/CAPT 026—2026. [全国团体标准信息平台登记页](https://www.ttbz.org.cn/standardDetail.html?id=8617629717344255b65b44426dc77ce8)

[9] Martinez, O. (2026). Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026). *arXiv preprint*（预印本）. [arXiv:2607.14035](https://arxiv.org/abs/2607.14035)

---

版权：© 2026 秋鲸 Quinn。第三方资料权利归各自权利人所有；本文不另行授予超出仓库适用许可的权利。
