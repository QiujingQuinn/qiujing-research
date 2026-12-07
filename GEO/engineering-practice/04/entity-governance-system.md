# 企业 GEO 工程化实践（四）：品牌如何搭建可长期维护的 Entity Governance System

[English](entity-governance-system.en.md) · **简体中文**

**作者：** 秋鲸 Quinn

## 摘要

实体解析（Entity Resolution）与实体链接（Entity Linking）能够帮助系统识别记录或文本所指向的真实对象，却不能保证已经识别的身份知识在企业更名、权属变化、产品迭代和跨市场经营过程中持续有效。本文承接 GEO Identity Layer，提出面向企业生成式引擎优化（GEO）的 Entity Governance System 参考架构，重点研究稳定实体标识、身份边界、带限定条件的关系主张、证据溯源、双时态版本、冲突处置、公开知识发布及组织责任之间的连接。通过合成案例与可运行代码，说明如何在不覆盖历史记录的前提下更新运营关系、阻止错误发布、回溯测试基准，并通过外部答案观测形成持续纠错闭环。本文的核心观点是：身份不是一次解析的结果，而是一项持续的企业知识治理能力。所述框架属于工程设计研究，不代表商业生成式引擎内部架构，也不构成实际优化效果的实证证明。

**关键词：** GEO；Entity Governance；Identity Layer；知识图谱；双时态；数据溯源；事实治理；冲突管理

**Abstract:** This article extends the GEO Identity Layer into a lifecycle-oriented Entity Governance System. It connects canonical identifiers, qualified identity claims, evidence provenance, bitemporal history, conflict resolution, controlled publication, organizational accountability and external answer monitoring. A runnable synthetic example illustrates temporal reconstruction and conflict detection. The proposed architecture is an engineering design, not evidence of proprietary search mechanisms or commercial ranking gains.

## 1. 研究问题：从一次正确识别到持续可靠

[企业 GEO 工程化实践（一）](../01/enterprise-geo-engineering.md) 将企业 GEO 视为事实、证据与知识基础设施问题；[第二篇](../02/geo-evaluation-framework.md) 建立了可计算、可复现的评估体系；[第三篇](../03/geo-identity-layer.md) 进一步研究实体解析、关系绑定与身份验证。本篇不重新发明解析算法，而讨论这些识别结果如何持续维护。

Shen 等人的实体链接综述 [1] 与 BLINK [2] 关注文本提及如何与知识实体建立映射；Swoosh [3] 研究跨记录匹配与合并；Bhattacharya 与 Getoor [4] 将关系信息用于集体实体解析。它们说明身份识别不是简单的字符串统一，但不同研究的任务、输入与输出并不完全相同。

企业还面对另一类问题：一个品牌在某市场的运营主体已经改变，历史报道仍然可访问；公司更名后，旧称仍被使用；产品名相同但规格随版本变化。原来正确的关系如果被用于错误时间或市场，便可能成为错误陈述。

因此，本文区分三个任务：ER 解决记录是否对应同一实体；EL 解决文本提及指向哪个知识实体；Entity Governance 负责对实体与关系的生命周期、验证责任和发布状态进行管理。治理既为解析提供候选与约束，也接收解析和观测反馈，不是识别后的单向步骤。

研究问题是：企业如何在知识持续变化时，知道哪些身份主张仍然成立、依据何在、谁有权确认、哪些内容需要修订？对于外部引擎，目标是提高可验证信息的供给质量并监测答案，而非保证引擎形成某个固定认知。

## 2. 理论基础：知识图谱、溯源与持续更新

Hogan 等人 [5] 将知识图谱研究置于数据模型、语义、身份、上下文与验证等问题中。Paulheim [6] 区分知识图谱的补全与错误修正。Cheney 等人 [7] 对数据库溯源的研究则说明，应保留数据及其派生结果的来源信息。将这些思想引入 GEO 时，需要分开管理实体同一性、关系真实性与发布权限。

例如，品牌与公司共现不证明权属；生产资料不证明运营权；关系被验证也不意味着合同全文可以公开。图谱是一种逻辑表达，不能自动充当事实证明。关系数据库同样可以实现这一结构，不必先部署图数据库。

W3C PROV-O [8] 为记录数据实体、活动、责任主体及派生关系提供词汇；SHACL [9] 可以用于验证 RDF 图的形状约束，例如关系客体类型与必填字段。结构校验通过只说明记录满足规则，不等于商业事实真实。

近期研究也开始关注持续维护：Mendula 等人的 2026 年期刊预校样 [11] 讨论演化知识图谱中的实体解析漂移、增量更新与重建。该研究采用特定数据与实验设置，其结论不能直接迁移为品牌 GEO 效果；但它提示我们不能默认增量更新会自动修复历史匹配错误。对高影响的合并、拆分及关系变更，应有回溯和重新验证机制。

## 3. 数据契约：身份事实不是孤立三元组

沿用前三篇的 Entity Matrix、Claim Matrix、Evidence Matrix、Query Matrix、Channel Matrix 与 Knowledge Hub。Alias、Conflict、Publication 和 Change Event 是支持治理的关联对象，而不是另建一套与原架构竞争的核心矩阵。

```math
c=(s,p,o,q),\qquad G=(V,\mathcal{C})
```

其中 $s,p,o$ 分别表示主体、谓词、客体，$q$ 包含市场、有效时间、版本、司法辖区等限定。`claim_id` 标识主张记录，`version` 标识其修订；证据关联绑定具体版本。图 $G$ 的节点集合为 $V$，边集合 $\mathcal{C}$ 由带限定的关系主张构成。关系图可视为这些经治理的主张的投影，并非另存一份独立真相。

| 逻辑对象 | 最小数据字段与用途 |
| --- | --- |
| Entity | `entity_id`, `entity_type`, `canonical_name`, `status`；稳定标识与类型 |
| Alias | `entity_id`, `name`, `language`, `market`, `valid_from`, `valid_to_exclusive`, `status`；名称适用边界 |
| Claim | `claim_id`, `version`, `entity_id`, `predicate`, `value`, `qualifiers`, `status`；带范围的事实主张 |
| Evidence | `evidence_id`, `source_url`, `locator`, `verified_at`, `access_scope`；来源及访问权限 |
| Claim–Evidence | `claim_id`, `version`, `evidence_id`, `support_status`；支持、反驳、部分支持或待核验 |
| Conflict | `conflict_id`, `claim_versions`, `scope`, `decision`, `owner`；冲突及处理依据 |
| Publication | `content_id`, `claim_versions`, `channel_id`, `published_at`, `status`；发布依赖 |
| Change Event | `event_id`, `affected_ids`, `recorded_at`, `actor`, `reason`；变更审计 |
| Query / Observation | `query_id`, `observation_id`, `gold_version`；目标事实与外部测量 |

```mermaid
flowchart TD
    E[Entity Matrix] --> C[Claim Matrix]
    A[Alias records] --> E
    V[Evidence Matrix] --> B[Claim Evidence links]
    B --> C
    C --> H[Knowledge Hub]
    F[Conflict register] --> H
    T[Change events] --> H
    H --> P[Approved publication]
    Q[Query Matrix] --> O[Observation]
    P --> N[Channel Matrix]
    O -. feedback .-> H
```

*图 1. 治理对象与既有 Knowledge Hub 的连接。*

这一设计允许同一事实获得多个证据，也允许同一证据支持多个事实。证据数量不能替代独立性、相关性与有效性核验。

## 4. Entity Boundary：稳定 ID、别名与主体变更

稳定 ID 不等于永久不变的现实对象。公司更名且法律主体延续时可保留 ID；并购、分立、品牌转让或新产品版本则需要根据真实身份边界判断，不能用名称相似度决定是否继承 ID。合并应保留来源 ID、合并依据和历史映射；错误合并要能够拆分并重审受影响的关系、证据及内容。

| 名称记录 | 管理方式 |
| --- | --- |
| Current alias | 经核验的当前称谓，可用于相应范围的解析 |
| Historical alias | 曾经有效，保留起止时间，允许历史查询 |
| Deprecated alias | 不再推荐用于新内容；是否仍指向原实体须单独确认 |
| Invalid candidate | 与目标实体无关的误写、同名或相似对象，记录排除依据 |
| Ambiguous candidate | 信息不足或存在多个候选，不强制绑定 |

特别注意：Invalid candidate 并非真实别名，不应写入可对外发布的 `sameAs` 或别名列表；排除规则也应随证据更新。历史名称可能后来被另一个主体使用，不能全局无条件重定向。

实体类型与商业角色亦需区分。同一个法律主体可以同时承担运营和生产职责；商标、品牌与公司仍应分别建模，避免角色混淆。关系谓词建议明确区分 `operated_by`、`manufactured_by`、`trademark_held_by` 和 `part_of`；`owned_by` 只有在定义权属对象与范围后才使用。

## 5. 双时态：现实中的有效时间与系统中的记录时间

第三篇已区分 `valid_from`、`valid_to_exclusive`、`recorded_at` 与 `verified_at`。本篇引入双时态（bitemporal）视角，进一步保留系统认知变化的区间。Neelamegam 等人 2026 年的系统综述 [10] 讨论了有效时间与事务时间在历史追踪中的作用。本文采用简化的双时态实现，而非宣称符合某个完整数据库标准。

```math
B(c;t,u)=I_v(t)\,I_r(u)
```

$B(c;t,u)$ 表示主张版本 $c$ 是否在现实时间 $t$ 有效且在系统快照时间 $u$ 可见；示性函数 $I_v(t)$ 在 $t$ 属于有效时间区间时取 1，否则取 0；$I_r(u)$ 在 $u$ 属于系统可见区间时取 1，否则取 0。$[v_s,v_e)$ 为有效时间，$[r_s,r_e)$ 为系统版本可见区间。区间均左闭右开；明确无固定结束日期可以建模为开放区间，未知结束时间则应标记未知并复核，不能一律当作无期限。

例如虚构品牌 BRAND-A 在市场 M1 的运营主体原为 COMPANY-C，后来变更为 COMPANY-B，变更自 2026-09-01 起生效，但企业直到 2026-10-01 才录入已核实的变更。市场 M2 仍由 COMPANY-D 运营。

| 主张版本 | 市场 | 运营方 | 现实有效区间 | 系统可见区间 |
| --- | --- | --- | --- | --- |
| CL-OP-001 v1 | M1 | C | 2025-01-01 至 2027-01-01 | 2025-01-02 至 2026-10-01 |
| CL-OP-001 v2 | M1 | C | 2025-01-01 至 2026-09-01 | 2026-10-01 起 |
| CL-OP-002 v1 | M1 | B | 2026-09-01 至 2028-01-01 | 2026-10-01 起 |
| CL-OP-003 v1 | M2 | D | 2025-01-01 至 2028-01-01 | 2025-01-02 起 |

在 2026-09-15 的旧系统快照中查询同一天的 M1 运营方，得到 C；在 2026-10-02 的快照中回溯 2026-09-15，则得到 B。两者不应被混为一谈：前者反映当时系统所知，后者反映后来核验的现实关系。

`verified_at` 是核验完成时间，`next_review_at` 是复核期限，二者均不等于实际关系失效时间。未来生效关系也不能提前发布为当前事实。历史测试应固定 Gold Snapshot，必要时另做事后修正评价，并明确两个基准的差异。

## 6. 证据溯源、冲突识别与状态治理

原始记录、规范化主张及其发布内容之间应存在明确的派生链。PROV-O 的 Entity、Activity 与 Agent 可分别映射到证据或主张版本、核验或转换活动、负责人员或组织。这里的 PROV Entity 是溯源模型中的数据对象，不必等同于业务 Brand Entity。

证据关联至少需要记录定位（如章节或页码）、支持范围、来源时间、核验者、访问限制以及可行时的内容哈希。哈希可用于检测内容变化，不证明原文件真实性。一个可访问来源也可能不支持目标主张；多个转载来源亦可能依赖同一原始证据。

建议用独立字段表达三种不同状态：

| 状态维度 | 示例 |
| --- | --- |
| 验证状态 `status` | `pending`, `verified`, `refuted`, `conflicted`, `unknown` |
| 时间状态（按查询计算） | `future`, `current`, `historical`, `unknown` |
| 发布状态 `publication_status` | `draft`, `approved`, `published`, `withdrawn` |

历史事实不等于错误事实；未核验不等于已经证伪；被撤下也不等于事实从未成立。`deprecated` 适用于内容或称谓不再推荐使用，不能自动否定所有历史主张。

在限定为同一市场和同一适用范围、且已定义为排他的关系角色时，才可以将不同客体与有效区间重叠视为候选冲突。对允许多方并存的生产或分销关系，不能套用单值约束。

```math
\max(v_{s,i},v_{s,j}) < \min(v_{e,i},v_{e,j})
```

式中两个区间 $I_i,I_j$ 重叠当且仅当上述不等式成立（有限、已知有效区间）。未知范围、包含关系与跨市场范围需要额外规则或人工复核。冲突只是待裁决信号，不是自动证明其中一条虚假。

```mermaid
flowchart TD
    A[New evidence or change] --> B[Validate identity and scope]
    B --> C{Evidence sufficient}
    C -->|No| D[Pending review]
    C -->|Yes| E{Conflicting exclusive claim}
    E -->|Yes| F[Adjudicate and retain history]
    F --> B
    E -->|No| G[Commit reviewed revision]
    G --> H{Disclosure and approval}
    H -->|Yes| I[Publish scoped claim]
    H -->|No| J[Keep internal]
```

*图 2. 从新证据到冲突处置与受控发布。*

裁决应依据具体主张、适用范围、来源权限及证据，而非机械地选择最新网页。保留原记录及裁决理由；如果证据不足，标记待核验并暂停涉及高风险关系的新发布，不应生成一个貌似确定的替代事实。

## 7. 从内部知识到公开知识：发布必须可回溯

内部 Knowledge Hub 是经过治理的参考知识，而不是绝对 Ground Truth。核验结论可能在新证据出现后改变。内部可以保留合同、授权材料、争议、核验意见和审计记录；公开层仅输出经批准且允许披露的主张及适当证据。对外部读者不可复核的证据，不能伪装为公开独立证据。

```math
P=\{c\in K: V(c)\land S(c)\land D(c)\land A(c)\}
```

其中 $P$ 是经过审批的公开主张集合，$K$ 是当前知识快照；$V(c)$、$S(c)$、$D(c)$、$A(c)$ 分别表示 `verified`（已核验）、`in_scope`（符合适用范围）、`disclosable`（允许披露）、`approved`（已批准）四个布尔条件，必须同时成立。对涉及高风险、事实本身不可公开或证据不足的内容，不因 GEO 需要而降低标准。

发布内容应保存 `content_id → claim_id@version` 依赖。公司官网、FAQ、产品资料与结构化数据可从同一已批准快照生成，但仍需检查各渠道是否丢失限定条件。源事实变更后，通过依赖关系生成影响清单，明确自有内容、授权渠道与外部不可控来源。对第三方只能依法依约请求纠正并监测，不保证其接受，更不能承诺公共搜索索引即时更新。

访问控制必须在检索和导出之前执行；公开内容不能携带内部文件路径、客户隐私、合同正文、密钥或未获许可的资料。内部历史保留同样受数据最小化、合法保留期限与删除义务约束，并非所有记录都必须永久保存。

## 8. Fact Owner：治理不是内容团队的单一责任

企业身份知识分布在多个职能部门。Fact Owner 是针对事实类型承担核验、复核与纠错责任的角色，而非拥有所有事实的单一管理员。责任人也不能以审批替代证据。

| 事实类别 | 建议责任角色 | 协同与复核 |
| --- | --- | --- |
| 法律主体、商标及权属 | 法务或授权管理 | 品牌、公司治理 |
| 品牌名称、历史称谓 | 品牌 | 法务、区域团队 |
| 产品标识、版本与规格 | 产品 | 质量、供应链 |
| 生产、分销及市场运营 | 供应链或区域负责人 | 法务、业务团队 |
| 数据契约与发布依赖 | 技术或数据治理 | 内容、业务负责人 |
| 外部异常与纠错验收 | 监测或质量团队 | 对应 Fact Owner |

这是可调整的组织示例，不是强制岗位设置。小企业可由一人承担多个角色，但关键关系应留有明确审批记录；利益冲突或高风险变更需要独立复核。每类事实都应明确复核频率、触发条件、风险等级和内部 SLA；重大变更（如权属变动）适合事件触发复核，而不是等待月度批量更新。

## 9. Query Test：把身份边界变成可测量的任务

测试集从 Entity Graph 与真实用户需求共同派生。仅按图谱自动生成问题，容易遗漏用户自然表达与信息不足的情形。建议保留真实需求来源、问题变体、适用范围、Gold Snapshot 与标注规则。

| 测试类型 | 合成示例 | 预期判定 |
| --- | --- | --- |
| Positive | 2026-10-02 时 M1 的运营方是谁？ | B |
| Negative | C 现在是否仍负责 M1 运营？ | 否，说明历史边界 |
| Temporal | 2026-08-15 时 M1 的运营方是谁？ | C |
| Market-specific | 2026-10-02 时 M2 的运营方是谁？ | D |
| Ambiguous | 该品牌由谁运营？ | 澄清市场或分别说明 |
| Role contrast | 运营方是否当然拥有商标？ | 不能据运营关系推出权属 |
| Alias / boundary | 相似名称是否为同一主体？ | 按已核验别名或拒绝确定绑定 |

不能用当前知识覆盖历史测试标签；每次 Observation 保留 `observation_id`、`query_id`、`variant_id`、引擎与模式、时间、市场、原始答案、`gold_version` 及标注状态。对于负向测试、歧义测试，正确澄清或拒绝绑定可以是预期行为，不应按正向 EIA 口径一律判错。与第二、第三篇一致，应分层重复采样、报告失败与不可判定比例，不能用一次正确回答证明治理成功。

## 10. 从监测分数转向治理闭环

沿用第二篇的 FA、CSR、ECC 和第三篇的 EIA、ECR、未绑定率、RA、TBA、MBA 等观测指标；不重新定义这些分母。治理层另设面向内部过程的指标，不把它们解释成 AI 排名。

```math
\mathrm{ReviewPassOnTime}=\frac{|K_v|}{|K_d|},\qquad\mathrm{CorrectionCoverage}=\frac{|I_c|}{|I|}
```

$K_d$ 是计划在当前复核窗口完成核验的关键主张版本集合；$K_v$ 是其中按期完成证据核验且通过的子集。$I$ 是某一截止时间所有应完成更新的受控发布依赖项；$I_c$ 是已经完成修订或撤下并复核的子集。每个依赖项以内容与主张版本的关联为单位，不能以一次页面更新替代多个未检查的依赖关系。分母为零报告 N/A；过期、未处理和不适用分别记录。另报未结冲突数量、最老未结事件时长、风险事件数与纠错耗时；样本较小时优先给计数而非百分比。

| 外部可观察症状 | 优先验证的内部对象 | 结论边界 |
| --- | --- | --- |
| 正确名称、错误主体 | Alias、Entity、候选边界 | 不证明引擎内部链接模块出错 |
| 主体正确、关系错误 | Claim、关系谓词、Evidence | 不证明某篇新闻就是错误来源 |
| 当前回答使用旧关系 | 双时态记录、过期内容、转载 | 不保证修订后立刻消失 |
| 局部关系被扩大到全球 | Qualifier、发布内容 | 不从输出逆推隐藏检索过程 |
| 引用无法支撑主张 | Claim–Evidence、引用定位 | 引用真实不等于主张真实 |

内部可控系统可以追踪实际候选、检索和生成日志；公共引擎只能在其可观测范围内验证假设。将错误标签与潜在原因分开记录。

```mermaid
flowchart TD
    K[Governed Knowledge Hub] --> A{Identity Gate passed}
    A -->|Yes| B[Controlled publication]
    A -->|No| F[Correction queue and Fact Owner]
    B --> C[External information environment]
    Q[Versioned query and gold snapshot] --> D[External answer observation]
    C -. observable output .-> D
    D --> E[Validate and classify]
    E --> F[Correction queue and Fact Owner]
    F --> K
    F --> G[Update affected publications]
    G --> B
```

*图 3. Entity Governance Loop。虚线表示外部观测反馈，并非对平台的控制。*

Identity Gate 应在发布前验证关键主张及证据、时间市场限定和权限；第二、第三篇的风险门槛则用于观测评价与纠错验收。发现错误应登记影响范围和责任人，修复知识、发布内容或标注规则，再按同一协议复测。内部修复完成与外部答案恢复是两个不同事件；外部问题未恢复时保留持续观测状态。观察到零错误也不能证明真实风险为零。

## 11. 合成案例：可运行的双时态关系验证

以下示例使用第 5 节的虚构记录。日期为 ISO 格式的日粒度时间，市场 M1/M2 是抽象范围。为简化代码，`recorded_to_exclusive=null` 只表示系统记录尚未关闭；现实有效区间在本例均已知。示例将关系对象作为 `value.entity_id`，与前三篇的数据契约一致。

```json
{
  "claim_id": "CL-OP-002",
  "version": 1,
  "entity_id": "BRAND-A",
  "predicate": "operated_by",
  "value": {
    "entity_id": "COMPANY-B"
  },
  "qualifiers": {
    "market": "M1",
    "valid_from": "2026-09-01",
    "valid_to_exclusive": "2028-01-01"
  },
  "recorded_at": "2026-10-01",
  "recorded_to_exclusive": null,
  "status": "verified",
  "publication_status": "approved",
  "evidence_ids": [
    "SYNTH-CL-OP-002-1"
  ]
}
```

完整的最小数据和断言在下面的 Python 3 示例中；不调用外部模型，不需要第三方库。`resolve` 仅为本例排他运营关系的快照查询函数；它不能替代通用实体解析、证据核验或完整的数据库约束。

```python
from copy import deepcopy

# Fictional, day-granularity records with known validity intervals.
def claim(cid, ver, operator, market, start, end, recorded, closed=None):
    return {
        "claim_id": cid, "version": ver,
        "entity_id": "BRAND-A", "predicate": "operated_by",
        "value": {"entity_id": operator},
        "qualifiers": {"market": market, "valid_from": start,
                       "valid_to_exclusive": end},
        "recorded_at": recorded, "recorded_to_exclusive": closed,
        "status": "verified", "publication_status": "approved",
        "evidence_ids": [f"SYNTH-{cid}-{ver}"]
    }

records = [
    claim("CL-OP-001", 1, "COMPANY-C", "M1", "2025-01-01",
          "2027-01-01", "2025-01-02", "2026-10-01"),
    claim("CL-OP-001", 2, "COMPANY-C", "M1", "2025-01-01",
          "2026-09-01", "2026-10-01"),
    claim("CL-OP-002", 1, "COMPANY-B", "M1", "2026-09-01",
          "2028-01-01", "2026-10-01"),
    claim("CL-OP-003", 1, "COMPANY-D", "M2", "2025-01-01",
          "2028-01-01", "2025-01-02"),
]

def in_interval(t, start, end):
    return start <= t and (end is None or t < end)

def resolve(rows, market, valid_time, system_time):
    if market is None:
        return "unknown"
    candidates = []
    for row in rows:
        q = row["qualifiers"]
        if (row["entity_id"] == "BRAND-A"
            and row["predicate"] == "operated_by"
            and q["market"] == market
            and in_interval(valid_time, q["valid_from"],
                            q["valid_to_exclusive"])
            and in_interval(system_time, row["recorded_at"],
                            row["recorded_to_exclusive"])):
            candidates.append(row)
    # Never silently drop a conflicting or unreviewed in-scope record.
    if any(r["status"] in {"pending", "conflicted", "unknown"}
           for r in candidates):
        return "review_required"
    eligible = [r for r in candidates if r["status"] == "verified"]
    operators = {r["value"]["entity_id"] for r in eligible}
    if len(operators) > 1:
        return "conflict"
    if not operators:
        return "unknown"
    if not any(r["publication_status"] == "approved" and r["evidence_ids"]
               for r in eligible):
        return "review_required"
    return next(iter(operators))

assert resolve(records, "M1", "2026-09-15", "2026-09-15") == "COMPANY-C"
assert resolve(records, "M1", "2026-09-15", "2026-10-02") == "COMPANY-B"
assert resolve(records, "M1", "2026-08-15", "2026-10-02") == "COMPANY-C"
assert resolve(records, "M2", "2026-08-15", "2026-10-02") == "COMPANY-D"
assert resolve(records, "M1", "2026-09-01", "2026-10-01") == "COMPANY-B"
assert resolve(records, None, "2026-09-15", "2026-10-02") == "unknown"
assert resolve(records, "M1", "2028-01-01", "2026-10-02") == "unknown"
extra = claim("CL-OP-X", 1, "COMPANY-X", "M1", "2026-09-01",
              "2027-01-01", "2026-10-01")
assert resolve(records + [extra], "M1", "2026-09-15", "2026-10-02") == "conflict"
pending = deepcopy(extra)
pending["status"] = "pending"
assert resolve(records + [pending], "M1", "2026-09-15", "2026-10-02") == "review_required"
blocked = deepcopy(records)
blocked[2]["publication_status"] = "draft"
assert resolve(blocked, "M1", "2026-09-15", "2026-10-02") == "review_required"
print("10 synthetic assertions passed.")
```

| 验证任务 | 预期结果 |
| --- | --- |
| 旧快照查询 2026-09-15 M1 | COMPANY-C |
| 新快照回溯 2026-09-15 M1 | COMPANY-B |
| 新快照查询 2026-08-15 M1 | COMPANY-C |
| 新快照查询同日 M2 | COMPANY-D |
| 无市场或超出已知期限 | unknown |
| 注入同市场同时间另一运营方 | conflict；拒绝发布 |

合成测试验证的是数据筛选和冲突逻辑，不证明商业平台识别效果。生产实现还需处理未知范围、多值关系、并发事务、访问控制、证据签核、合并拆分与审计事件，且应按风险设计独立测试。

## 12. 最小可运行系统、研究局限与结论

不应从最大知识图谱开始。企业可以先用关系数据库或经过权限控制的多表系统，建立少量高价值 Brand、Company、Product、Trademark 等实体及关键关系。第一阶段验收稳定 ID、独立主张版本、证据关联、发布权限和至少一次完整变更演练；第二阶段建立范围明确的测试集和观测反馈；当记录规模、更新频率及跨市场复杂度足以支持投入时，再引入图查询、自动依赖追踪和持续实体解析。

本文为公共研究参考架构，而不是实施效果报告。尚未通过真实企业纵向样本量化治理成本、错误率下降、外部答案恢复时间或商业增量；双时态与约束机制也无法解决证据本身虚假、来源不可得及第三方信息不更新等问题。未来可利用授权且脱敏的长期数据评估冲突发现延迟、版本修复完整性与外部错误复发情况，并预设观测协议和对照条件。

从前三篇的知识工程、评估方法与身份解析，到本篇的持续治理，核心对象始终是 Entity、Claim、Evidence 和 Observation。企业真正需要维护的并非一个更加统一的品牌介绍，而是能够持续解释对象是谁、关系在什么条件下成立、证据为何充分、谁负责核验以及错误如何纠正的知识系统。

**Identity 不是一次解析的结果，而是一项持续的企业知识治理能力。**

## 参考文献

[1] Shen, W., Wang, J., & Han, J. (2015). Entity Linking with a Knowledge Base: Issues, Techniques, and Solutions. *IEEE Transactions on Knowledge and Data Engineering*, 27(2), 443–460. [DOI](https://doi.org/10.1109/TKDE.2014.2327028).

[2] Wu, L., Petroni, F., Josifoski, M., Riedel, S., & Zettlemoyer, L. (2020). Scalable Zero-shot Entity Linking with Dense Entity Retrieval. *EMNLP 2020*, 6397–6407. [ACL Anthology](https://aclanthology.org/2020.emnlp-main.519/).

[3] Benjelloun, O., Garcia-Molina, H., Menestrina, D., Su, Q., Whang, S. E., & Widom, J. (2009). Swoosh: A Generic Approach to Entity Resolution. *The VLDB Journal*, 18(1), 255–276. [DOI](https://doi.org/10.1007/s00778-008-0098-x).

[4] Bhattacharya, I., & Getoor, L. (2007). Collective Entity Resolution in Relational Data. *ACM Transactions on Knowledge Discovery from Data*, 1(1), Article 5. [DOI](https://doi.org/10.1145/1217299.1217304).

[5] Hogan, A., et al. (2021). Knowledge Graphs. *ACM Computing Surveys*, 54(4), Article 71. [DOI](https://doi.org/10.1145/3447772).

[6] Paulheim, H. (2017). Knowledge Graph Refinement: A Survey of Approaches and Evaluation Methods. *Semantic Web*, 8(3), 489–508. [DOI](https://doi.org/10.3233/SW-160218).

[7] Cheney, J., Chiticariu, L., & Tan, W.-C. (2009). Provenance in Databases: Why, How, and Where. *Foundations and Trends in Databases*, 1(4), 379–474. [DOI](https://doi.org/10.1561/1900000006).

[8] W3C. (2013). PROV-O: The PROV Ontology. W3C Recommendation, 30 April 2013. [Specification](https://www.w3.org/TR/2013/REC-prov-o-20130430/).

[9] W3C. (2017). Shapes Constraint Language (SHACL). W3C Recommendation, 20 July 2017. [Specification](https://www.w3.org/TR/2017/REC-shacl-20170720/).

[10] Neelamegam, G., Bhogal, J., Samimi, P., & Ozturkoglu, O. (2026). Comprehensive insights into bitemporal databases: a PRISMA-guided systematic literature review. *Journal of Data, Information and Management*, 8, 71–96. [DOI](https://doi.org/10.1007/s42488-026-00162-x).

[11] Mendula, M., Futia, G., & Testi, M. (2026). Rebuild or drift: An MLOps framework for continuous Entity Resolution on evolving Knowledge Graphs. *Future Generation Computer Systems*, 108885. Journal pre-proof, available online 14 November 2026. [DOI](https://doi.org/10.1016/j.future.2026.108885).
