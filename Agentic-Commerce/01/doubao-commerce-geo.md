# 2026 年双十一豆包 GEO：从商品事实治理到 AI 推荐、交易承接与增量增长评估

**作者：秋鲸 Quinn**

[English](./doubao-commerce-geo.en.md)

## 摘要

2026 年双十一，豆包与抖音电商的联动使商品卡、在播直播间、跨端消费券与交易承接进入对话式购物场景。生成式引擎优化（Generative Engine Optimization，GEO）的企业研究对象由信息可见性扩展至商品发现、需求匹配、明确推荐与商业结果。但平台整体成交增长、AI 渠道归因订单与 GEO 的因果增量是三个不同概念，不能相互替代。

本文以 2026 年抖音双十一活动及豆包购物公开报道为案例，结合 GEO 基础研究、检索与引用研究，以及既有 Claim–Evidence、实体治理、CAMR 和多模态事实一致性（MFC）框架，提出面向商家的八阶段工程化诊断模型。研究进一步构建 SKU 与交易 Offer 的事实治理结构、Query 测试方案、直播内容与商业入口的协同规范、推荐率与 Query 覆盖率指标、对照组调整方法及增量 ROI 敏感性分析，并提供标准库 Python 示例及边界测试。

本文的原创贡献是将知识工程、外部可观测的推荐评估与商业增量归因连接起来，而非还原豆包内部排序或宣称优化收益。公开事实、第三方观察、作者提出的框架、假设案例与待验证假设分别说明；本文未新增真实平台对照实验或商家经营数据。

**关键词：** GEO；豆包；抖音电商；双十一；AI 购物；商品实体；Offer；CAMR；直播电商；Query；增量 ROI；Agentic Commerce

---

## 1、研究问题：从信息发现到消费决策

货架搜索、兴趣推荐与对话式购物并非互相替代的渠道。消费者可能通过短视频形成兴趣，在商城比价，再使用 AI 整理条件并回到原有渠道购买。对商家而言，研究重点应从单一渠道排名，扩展到产品能否在具体需求下进入候选比较，并通过有效交易入口支持用户决策。

例如，用户提出：“双十一预算 3500 元左右，家里养两只猫，希望扫地机器人防缠绕效果好，最好有自动集尘和拖布自清洁功能。”这是一个多约束的假设 Query，不是已采集的豆包测试记录。

| 需求维度 | 示例约束 |
| :--- | :--- |
| 品类与目标 | 扫地机器人；比较具体型号 |
| 预算与时点 | 3500 元左右；双十一 |
| 使用环境 | 两只猫、宠物毛发 |
| 核心需求 | 防缠绕 |
| 功能偏好 | 自动集尘、拖布自清洁 |
| 维护偏好 | 减少人工维护 |

预算是否为硬上限、自动集尘是否必需，取决于原始措辞及用户追问，不能由商家自行假定。本文研究三个问题：商品事实与场景如何形成可验证的需求匹配？如何区分推荐、卡片、订单及真实增量？商家如何建立可长期维护和重复检验的流程？

全球数据提供趋势背景，而不是中国平台份额估计。Adobe 报告显示，2025 年 11—12 月美国零售网站来自生成式 AI 的引荐流量同比增长 693.4% [1]。Gartner 2025 年 6—7 月对 377 名美国消费者的调查（2026 年公布）中，31% 表示 AI 摘要增加了研究时间，16% 表示减少 [2]；2026 年 8 月对 1,004 人的调查中，34% 表示非常或极其愿意使用 AI 获取节日礼品建议 [3]。引荐流量、主观意愿及交易增量不能换算为彼此。

本文延续[第一篇的 Claim–Evidence 知识工程](../../GEO/engineering-practice/01/enterprise-geo-engineering.md)、[第二篇的可计算评估](../../GEO/engineering-practice/02/geo-evaluation-framework.md)、[第三篇的 GEO Identity Layer](../../GEO/engineering-practice/03/geo-identity-layer.md)、[第四篇的实体治理](../../GEO/engineering-practice/04/entity-governance-system.md)、[CAMR 引用与推荐机制研究](../../GEO/retrieval-and-recommendation/01/ai-citations-and-recommendations.md)及[多模态 GEO 与 MFC 研究](../../GEO/retrieval-and-recommendation/02/doubao-multimodal-geo.md)。本文新增的是 Offer 时效、购买承接和商业增量的测量接口，不重新定义既有模型。

## 2、2026 双十一：平台事实、产品观察与经营数据

### 2.1 事件时间线与证据等级

以下为公开报道中可追溯的节点，不将报道日期等同于首次上线日期，不将局部观察等同于全量开放。

| 事件时间 | 公开信息 | 证据类型 |
| :--- | :--- | :--- |
| 2025-10 | 商品建议及购物链接开始接入 | 2026 年媒体回顾 [4] |
| 2026-03 下旬、04-24 | 一句话购物内测及“帮你选”入口演进 | 媒体回顾 [4] |
| 2026-07-15 | 媒体称豆包成为可独立识别的成交来源 | 媒体报道 [4] |
| 2026-10-15 | 双十一启动，跨端发券覆盖豆包 | 新华网报道 [5] |
| 2026-10-21 | 购物回答出现直播入口及端内购买 | 媒体实测 [6] |
| 2026-11-11 | 本轮活动结束 | 平台数据的公开报道 [7] |

### 2.2 活动机制与收官数据

新华网 10 月 16 日报道，活动自 10 月 15 日至 11 月 11 日，以现货为主，商品参与立减折扣（报名价基础上立减 15%）或一件直降，平台券在多个应用发放 [5]。这些是活动期规则的公开报道，不代表长期交易条件或 AI 推荐权重。

| 阶段 | 平台整体经营指标 | 报告变化 |
| :--- | :--- | ---: |
| 首日 | 新突破百万元成交额的商家数 | 同比 +74% [8] |
| 首日 | 店播成交额突破千万元的商家数 | 同比 +96% [8] |
| 开门红 | 成交额破千万元的店播直播间数 | 同比 +98% [9] |
| 全周期 | 平台券带动成交额突破百万元的中小商家 | 超 2 万 [7] |
| 全周期 | 商品卡带动成交额破千万元的商家数 | 同比 +29% [7] |
| 全周期 | 搜索带动成交额破千万元的商家数 | 同比 +31% [7] |

上述指标的统计对象、分母、时间窗口不同，不能相加或视为豆包独立 GMV。9 月媒体报道中提到豆包上半年日均电商 GMV 超 1000 万元、618 期间约 1 亿元 [4]；这是第三方转述，并非本文审计的财务结果，也不是双十一数据。

### 2.3 价格、直播与交易状态

10 月 21 日媒体的账户实测记录了两件商品的优惠差异（牛奶 113 元与 102 元；羽绒服展示 999 元、豆包优惠后 894 元、另一入口 919 元）[6]。优惠资格、入口、地区、库存和时间都可能改变购买条件。直播卡的出现则说明部分场景存在从 AI 建议进入直播和交易的路径；不能据此证明直播具有全局排序优势、平台支持所有商家或具备无人干预支付能力。

| 场景 | 典型入口 | 主要观察量 |
| :--- | :--- | :--- |
| 抖音信息流 | 兴趣内容、短视频、直播 | 曝光、互动、成交 |
| 抖音搜索与商城 | 搜索、筛选、商品页 | 搜索曝光、点击、订单 |
| 豆包购物 | 对话或购物功能 | 推荐、商品卡、直播卡、归因订单 |

应分别测量上述入口，而非假定投放、搜索排名或直播成交会自动提高豆包自然推荐率。

## 3、研究基础：检索、引用与推荐之间的边界

GEO 原始研究将生成式回答中的内容可见性作为优化对象 [10]，并非商业平台商品排序的逆向工程。2026 年 Chen 与 Koudas 的预印本分析 158,099 条商业问题回答与 468,037 条引用；在其 ChatGPT 检索分析中，检索因素与页面属性分别解释约 32% 和 2.8% 的站内引用差异 [11]。该研究亦讨论模型已有品牌知识对检索与品牌呈现的影响。Jiang 等人的预印本研究 ChatGPT Web 的查询改写及重复检索；Google Search 与 Responses API 合并也只能恢复约四分之一的被引用 URL [12]。两篇论文尚不能作为豆包算法参数的依据。

Ahrefs 2026 年 5 月研究在约 600 万 URL 中发现 JSON-LD 与引用有关联，随后比较 1,885 个新增标记页面和约 4,000 个对照页面 [13]。报告的相对变化为 AI Overviews -4.6%、AI Mode +2.4%、ChatGPT +2.2%；后两者无法明确与零差异区分。由于样本原本具有 AI Overview 可见性，该结果不能外推到所有页面或抖音 SKU。Google 的 Product/Offer 文档 [14] 支持网站商品数据的结构化管理，但也不是豆包推荐保证。

| 研究证据 | 可支持的工程判断 | 不支持的推论 |
| :--- | :--- | :--- |
| GEO 基础研究 [10] | 生成式可见性可被测试 | 固定商品排名权重 |
| 检索与模型知识 [11] | 语义、实体与检索均应观察 | 32% 是豆包算法权重 |
| ChatGPT Web 引用研究 [12] | 外部代理不能完整还原内部候选 | 未引用就一定未检索 |
| Schema 研究 [13] 与文档 [14] | 准确结构化信息具有管理价值 | 添加标记必然提高 AI 推荐 |

结合 CAMR，本文区分 Citation（引用）、Absorption（可观察事实支持关系）、Mention（提及）和 Recommendation（明确推荐）。Absorption 的外部证据关系不证明模型真实因果依赖；在原生电商入口无公开引文时，引用与吸收可能无法评价，应记为不可观察，而不是零。

## 4、八阶段商家侧 GEO 工程化诊断框架

八阶段框架是作者提出的分析工具，不是平台内部流水线。Candidate Retrieval 与 Evidence 等阶段可能并行、回溯或不可见；Recommendation 与 Commerce 也不一定严格串行（商品卡可以独立出现）。Measurement 是反馈层。

```mermaid
graph TD
    A["用户问题"]
    B["意图与约束"]
    C["商品实体解析"]
    D["候选信息检索"]
    E["事实与证据"]
    F["推荐与比较"]
    G["交易承接"]
    H["监测与反馈"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    B -.-> G
    F --> H
    G --> H
    H -.-> C
```

图 1：八阶段诊断链路；虚线表示可能的非串行关系及治理反馈。

| 阶段 | 商家侧任务 | 可核验记录 |
| :--- | :--- | :--- |
| Query | 固定真实消费问题 | Query ID、文本 |
| Intent | 区分硬约束与偏好 | 预算、场景、功能 |
| Entity | 识别品牌、型号、SKU | 唯一标识、别名 |
| Candidate Retrieval | 提升真实商品事实可用性 | 外部可见候选或未知 |
| Evidence | 验证主张与适用条件 | Claim–Evidence 映射 |
| Recommendation | 识别明确购买建议 | 回答、推荐型号 |
| Commerce | 检查购买入口和 Offer | 卡片、链接、价格状态 |
| Measurement | 分层评估与复测 | 样本、订单、成本、对照 |

品牌提及、商品推荐、商品卡、直播卡及有效成交分别编码。无公开候选日志时，不得从最终推荐倒推出内部召回率。仅观察到品牌没有出现时，可以检查实体与事实，但不能直接诊断为“被降权”。

## 5、商品比较案例：为什么有优势也可能未被推荐

以下三个商品是完全虚构的示例，价格仅用于说明需求比较。

| 商品属性 | A | B | C |
| :--- | :--- | :--- | :--- |
| 到手价（CNY） | 3499 | 2999 | 3699 |
| 防缠绕 | 支持 | 支持 | 支持 |
| 自动集尘 | 支持 | 不支持 | 支持 |
| 拖布自清洁 | 支持 | 支持 | 支持 |
| 宠物场景证据 | 完整 | 较少 | 完整 |

若预算是硬上限 3500 元，C 不满足预算；若只是目标预算，C 可在解释差价后作为备选。若 A 仅发布泛化的旗舰宣传，C 提供具体功能说明，后者的信息更容易直接回应问题，但这不意味着实际系统必然推荐 C。缺少证据也不等于商品没有该功能。

| 竞品出现的诊断假设 | 验证与行动 |
| :--- | :--- |
| 需求匹配不同 | 核对实际功能、场景和限制 |
| 品牌认知差异 | 分离品牌提示与匿名配置测试 |
| SKU 混淆 | 核对型号、配置与证据绑定 |
| 到手价不匹配 | 核验入口、时点、优惠资格 |
| 比较资料不足 | 提供真实参数、测试条件和使用说明 |
| 交易条件不足 | 核对库存、链接、配送与售后 |

没有公开平台内部日志时，这六项是可检验假设，不是对某一次推荐原因的确定解释。

## 6、商品事实治理：实体、SKU、Offer 与证据

品牌、产品系列、型号、销售 SKU 与交易 Offer 必须分离。同一型号可能有多个 SKU，同一 SKU 也可能有多个入口的 Offer。稳定事实并非永久不变，型号修订时仍需重新核验；动态事实必须包含观测时间、有效时间及适用条件。此设计与第四篇的双时态治理和多模态 GEO 研究中的 MFC 一致。

| 对象 | 关键字段 | 维护责任 |
| :--- | :--- | :--- |
| Brand / Product / Model | 唯一 ID、标准名、别名、版本 | 品牌与产品负责人 |
| SKU | SKU ID、型号关系、配置、销售规格 | 商品运营 |
| Claim | 主张 ID、事实值、适用范围、状态 | Fact Owner |
| Evidence | 来源 ID、位置、核验时间、权限 | 产品及合规负责人 |
| Offer | Offer ID、渠道、价格币种、资格、有效期 | 交易运营 |
| Availability | 库存状态、区域、配送、直播状态 | 供应与直播运营 |
| Governance | 记录时间、事实生效时间、变更与纠错 | 对应事实负责人 |

下面的 JSON 是内部数据模型的示例，不是豆包 API、Schema.org JSON-LD 或实际可售商品。`null` 表示尚未核验或尚无数据，不代表功能不存在。

```json
{
  "brand_id": "BR-DEMO",
  "product_id": "PR-DEMO",
  "model_id": "MD-DEMO",
  "sku_id": "SKU-001",
  "variant": "plumbed_base",
  "claims": [
    {"claim_id": "C-01", "attribute": "anti_tangle", "value": true, "evidence_ids": ["E-01"]},
    {"claim_id": "C-02", "attribute": "auto_dust_collection", "value": true, "evidence_ids": ["E-01"]},
    {"claim_id": "C-03", "attribute": "mop_self_cleaning", "value": true, "evidence_ids": ["E-01"]},
    {"claim_id": "C-04", "attribute": "needs_water_pipe", "value": true, "evidence_ids": ["E-01"]}
  ],
  "evidence": [
    {"evidence_id": "E-01", "type": "product_manual", "locator": null, "verified_at": null, "status": "illustrative"}
  ],
  "offer": {
    "offer_id": "OF-DEMO",
    "channel": "demo_channel",
    "sku_id": "SKU-001",
    "price_minor": 349900,
    "currency": "CNY",
    "eligibility": null,
    "valid_from": "2026-10-23T10:00:00+08:00",
    "valid_until": "2026-10-23T11:00:00+08:00",
    "stock": 120,
    "region": null,
    "live_status": "off",
    "purchase_url": null
  },
  "recorded_at": "2026-10-23T10:00:00+08:00",
  "fact_owner_id": "OWNER-DEMO",
  "status": "illustrative"
}
```

`price_minor` 使用分（349900 分 = 3499 元）；金额、库存与标识均为模拟值。真实 Offer 应核验资格、地区、链接及有效期，过期或未确认的数据不可作为确定购买条件。不能因为商品知识库存在就认为平台能够访问；只有实际支持的接入、商品后台或公开页面才可能成为信息供给渠道。

商品页可用“用户问题 → 直接答案 → 对应型号与参数 → 场景和限制 → 当前购买说明”组织。防缠绕结构、滚刷维护、尘袋、上下水安装等应绑定到实际型号及说明书。视频口播、字幕、演示、商品详情页和直播承诺均应使用同一组已验证事实。

```mermaid
graph TD
    A["商品与型号"]
    B["销售 SKU"]
    C["稳定事实与证据"]
    D["动态交易 Offer"]
    E["内容与多模态表达"]
    F["实际购买入口"]
    G["核验与纠错"]
    A --> B
    B --> C
    B --> D
    C --> E
    D --> F
    E --> G
    F --> G
    G -.-> C
    G -.-> D
```

图 2：商品事实与交易 Offer 的分离治理。

## 7、Query 与内容信源：从覆盖词到需求证据

| Query 类型 | 示例 | 初始测试数 |
| :--- | :--- | ---: |
| 品类认知 | 扫地机器人怎么选 | 5 |
| 场景需求 | 养猫家庭扫地机器人推荐 | 10 |
| 属性约束 | 3500 元自动集尘型号 | 5 |
| 决策比较 | A 型号和 B 型号怎么选 | 5 |
| 交易导向 | 双十一哪款更划算 | 5 |
| 合计 | 固定测试面板 | 30 |

这 30 条是建议起点而非统计充分性的证明。可按品类、场景、地区、价格约束建立分层，保留品牌词与非品牌词子集，避免将已指定目标品牌的查询与无品牌推荐查询混合解释。

以家具为例，小户型沙发对应真实尺寸与结构，实木辨别对应材料与工艺证据，养猫家庭对应面料、清洁与限制，活动比较对应 Offer 与售后条件。每条 Query 建立与实体、SKU、约束、Claim ID、证据、内容资产和历史观测的映射。

| 信源层 | 内容 | 验收 |
| :--- | :--- | :--- |
| 官方事实 | 商品页、说明书、资质 | 型号准确、来源可追溯 |
| 专业解释 | 选购指南、真实测试、比较 | 测试条件与限制完整 |
| 真实反馈 | 用户评价、问答、售后 | 真实且有权限，不选择性伪造 |

分层是内容治理策略，不是对不同信源设置固定算法权重。禁止刷评、虚构测评、伪造媒体信源或以“永久霸屏”等未经证实的承诺获取业务。

## 8、直播间 GEO：内容识别与交易承接

直播的价值首先是帮助消费者理解产品并完成购买。可验证的商品演示能形成多模态知识资产；是否被豆包发现以及能否触发直播卡，则需要独立观察。开播前核对标题、SKU、价格、库存、主播知识、配送及退换政策；标题可以采用“品类 + 真实场景 + 演示主题”，例如“扫地机器人专场：宠物家庭选购与功能演示”。

| 60 分钟示例 SOP | 内容 | 验收 |
| :--- | :--- | :--- |
| 0–5 分钟 | 商品与主题 | 主题、SKU 明确 |
| 5–15 分钟 | 选购知识 | 解释适用条件 |
| 15–30 分钟 | 真实演示 | 功能与证据一致 |
| 30–40 分钟 | 配置、价格及服务比较 | 对应型号、当前价格 |
| 40–50 分钟 | 互动答疑 | 如实回答并记录问题 |
| 50–60 分钟 | 购买说明 | 链接、库存与服务有效 |

该安排是运营模板，不是平台要求或算法最佳时长。也可将知识、演示、优惠服务、互动分别作为 20%、35%、25%、20% 的初始测试配置，但这是一种独立的内容配比假设，不应视为上表的精确比例。

开播后分别记录进房、停留、点击、成交、退款等经营指标，以及固定 Query 下的品牌提及、推荐、直播卡与竞品。直播卡应与实际在播状态和 SKU 核对。无独立来源日志时，直播 GMV 的变化不可计为豆包 GEO 增量。

## 9、不同商家的工程优先级与公开案例

| 商家类型 | 优先建设能力 |
| :--- | :--- |
| 中小商家 | 少量核心 SKU；20–30 个重点 Query；一轮基线测试 |
| 大型品牌 | 跨部门实体治理、版本管理、证据与 Offer 更新 |
| 产业带商家 | 真实产地、工艺、材料、实景演示 |
| 高客单商品 | 约束比较、专业解释、安装与售后 |
| 标准化商品 | 参数、库存、价格、销售规格 |
| 非标准化商品 | 场景、体验、实际展示与限制 |

例如，临安山核桃商家可以从产地、储存、礼盒规格、预算等真实消费问题出发，不必从大量账号和重复营销内容开始。大型品牌应解决官网、商品页、视频和直播中的版本或功能冲突，再扩大分发。

新眸 2026 年 9 月报道福建德化月记窑的豆包渠道订单在 7 月至 8 月中旬出现增长，报道所述订单量约增至 10 倍、成交额同比约 +677% [4]。送礼茶具是报道提到的对话场景。这是个案经营观察，缺少对照组、完整基线、费用及平台曝光记录，不可计算 GEO 的因果收益或推广为普遍增幅。

## 10、可复现评估：采样、编码与指标

### 10.1 固定测试面板与观测协议

先登记 30 条 Query、每条 5 个计划有效测试槽位（150 次计划有效回答），覆盖阈值预设为至少 3 次明确推荐。测试账号条件、产品版本、入口、地区、语言、个性化状态、时间、活动价格及干预内容一并登记；尽量随机或交错分配测试顺序，记录每次新会话或连续会话状态。不以重复追问代替独立测试。失败请求保留日志，按预设规则补测，不能事后选择有利回答。

| 事件 | 编码规则 |
| :--- | :--- |
| 有效回答 | 请求成功且可评价，包括有效但未推荐的回答 |
| 品牌提及 | 目标品牌出现，包含中性或否定提及 |
| 明确推荐 | 目标 SKU 或可唯一映射的型号作为正向购买选项 |
| 不确定 | 型号不明、证据不足或仅品牌推荐，单列待复核 |
| 商品卡 / 直播卡 | 分别记录展示及目标映射 |
| 事实准确 | 对可核验主张逐条判定正确、错误或未知 |
| 成交 | 独立记录渠道归因订单与退款，不从回答推断 |

对明确推荐采用双人编码及分歧仲裁；同名、变体不清、否定性推荐不算命中。无法唯一解析的推荐在有效回答中不计为目标 SKU 命中，同时报告不确定比例。预设剔除规则、盲化编码及记录原始响应证据，避免选择偏差。只保存获授权的最少账号信息并去除个人标识。

### 10.2 AI 商品推荐率（ARR）

设有效测试集合为 V，`r_i` 为目标 SKU 明确推荐指示值（0 或 1）。推荐率与覆盖率均以百分数表示，净变化的单位为百分点。

```math
\mathrm{ARR}=100\,\frac{\sum_{i\in V}r_i}{|V|}
```

150 次有效回答中 45 次命中，ARR = 30%。没有有效回答时返回 NA，而非 0%。这是测试面板频率，不代表平台总体曝光或市场份额。

### 10.3 Query 覆盖率（QCR）

设 Q 为完成全部预设有效槽位的 Query 集合，`h_q` 为该 Query 的命中数，`k` 为预设阈值。

```math
\mathrm{QCR}=100\,\frac{\sum_{q\in Q}\mathbf{1}(h_q\geq k)}{|Q|}
```

30 条全部完成，其中 12 条达到 3/5 阈值，QCR = 40%。同时报告完成率（完成 Query 数 / 计划 Query 数）、无效请求和不确定记录；不完整 Query 不进入 QCR 分母。若无完成 Query，QCR 为 NA。超出预设槽位的额外测试须单独管理，不能挑选其中最好的 5 次。

### 10.4 对照组调整后的推荐率变化

设 T、C 分别为实验组与对照组，0、1 为干预前后。固定 Query、槽位、目标和权重，主分析使用四个单元共同完成的平衡面板。

```math
\Delta_{\mathrm{DID}}=(\mathrm{ARR}_{T,1}-\mathrm{ARR}_{T,0})-(\mathrm{ARR}_{C,1}-\mathrm{ARR}_{C,0})
```

| 分组 | 前 | 后 | 变化 |
| :--- | ---: | ---: | ---: |
| 实验组 | 20% | 35% | +15 个百分点 |
| 对照组 | 20% | 25% | +5 个百分点 |

净变化为 10 个百分点。该数值仅为算例；作为因果估计还需合理的平行趋势、组间可比性、无干预外溢、相近测量环境及对同期价格和营销变化的控制。若不满足，称为描述性对照差分，不称为已证明的 GEO 效果。

### 10.5 辅助指标与统计限制

在 CAMR 框架下，提及率、引用率、可核验事实支持率及推荐率独立统计；交易层另记录商品卡和直播卡展示率、归因有效订单及增量贡献。有实际曝光和点击的同一口径数据才能计算相应转化率；未知的分母不能用 150 次测试替代。事实准确率分母为可核验事实，并报告未知事实占比。重复回答可能存在 Query、账号和时间相关性，应按 Query 或更高层级聚类分析置信区间；5 次重复不能保证统计功效。

## 11、增量 ROI：从渠道记账到经营贡献

渠道归因订单可能来自原本会通过抖音或其他入口购买的用户。GMV / 投入是收入规模与成本之比，不是利润 ROI。应以结算口径区分净销售收入、变动成本、营销前贡献、可归因增量贡献及新增 GEO 成本。

设 P 为结算后的净销售收入，V 为相关变动成本合计（不含本次 GEO 投入），G 为本次增量 GEO 成本（必须大于 0），`C_inc` 为相对反事实基准的增量经营贡献（营销投入前）。

```math
C=P-V
```

```math
\mathrm{ROI}_{\mathrm{inc}}=100\,\frac{C_{\mathrm{inc}}-G}{G}
```

无法观察反事实时，可用贡献增量比例 `s` 做敏感性分析（0 至 1），而不是假装已知真实增量。下式仅在该渠道贡献可作为估计基准、增量与非增量交易具有相近贡献结构且未发生额外渠道蚕食等影响时作为简化场景使用；真实增量贡献也可能为负或超过渠道贡献，应另行通过实验估计。

```math
C_{\mathrm{inc}}^{\mathrm{scenario}}=sC,\qquad 0\leq s\leq 1
```

| 假设成本项目 | 金额（CNY） |
| :--- | ---: |
| 净销售收入 | 100000 |
| 商品成本 | 55000 |
| 履约成本 | 8000 |
| 平台费用 | 3000 |
| 售后变动成本 | 2000 |
| 其他变动成本 | 2000 |
| GEO 投入 | 15000 |

营销前贡献为 30000 元。以下为模拟敏感性分析，不是商家收益预测。

| 增量贡献占比假设 | 增量贡献（CNY） | 扣除投入后（CNY） | ROI |
| ---: | ---: | ---: | ---: |
| 40% | 12000 | -3000 | -20% |
| 70% | 21000 | 6000 | 40% |
| 100% | 30000 | 15000 | 100% |

在此假设下盈亏平衡占比为 50%；它不是行业标准。已扣除的退款不得重复扣除，渠道广告及补贴的成本归属须保持一致。若只能获取豆包订单来源、不能获取完整曝光和反事实数据，报告渠道贡献和敏感性范围，避免声称已完成因果归因。腾讯云开发者社区的第三方作者曾介绍相关运营模块 [15]，不能据此认定所有商家拥有相同后台权限。

```mermaid
graph TD
    A["渠道归因订单"]
    B["结算净收入"]
    C["扣除相关变动成本"]
    D["营销前经营贡献"]
    E["反事实或增量场景"]
    F["增量经营贡献"]
    G["扣除 GEO 成本并计算 ROI"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

图 3：归因数据到增量经营贡献的核算边界。

## 12、可运行 Python：测量、校验与敏感性分析

示例使用 Python 3.10+ 标准库，输入是人工编码后的单一目标 SKU、同一测试批次。每个 `(query_id, slot)` 最多一条最终记录，失败尝试保留在独立日志；`recommended` 必须是布尔值，无效记录必须为 `False`。代码拒绝未知 Query、越界槽位、重复槽位与不合法参数，避免无样本时返回零。ARR 使用全部有效槽位，QCR 使用完整 Query；正式前后对照需先构造四组共同完成的平衡面板。这里的差分函数只计算四个已汇总百分数，不进行因果推断或置信区间估计。

```python
from collections import defaultdict
from math import isfinite, isclose


def measure(runs, query_ids, repeats=5, min_hits=3):
    ids = list(query_ids)
    if (not ids or len(set(ids)) != len(ids)
            or type(repeats) is not int or type(min_hits) is not int
            or not 1 <= min_hits <= repeats):
        raise ValueError("Invalid panel or threshold")
    groups = defaultdict(list)
    seen = set()
    for row in runs:
        q, slot = row["query_id"], row["slot"]
        valid, hit = row["valid"], row["recommended"]
        if (q not in ids or type(slot) is not int
                or not 1 <= slot <= repeats or (q, slot) in seen
                or type(valid) is not bool or type(hit) is not bool
                or (not valid and hit)):
            raise ValueError("Invalid or duplicate test record")
        seen.add((q, slot))
        if valid:
            groups[q].append(hit)
    valid_n = sum(len(groups[q]) for q in ids)
    hits = sum(sum(groups[q]) for q in ids)
    complete = [q for q in ids if len(groups[q]) == repeats]
    covered = sum(sum(groups[q]) >= min_hits for q in complete)
    return {
        "arr": 100 * hits / valid_n if valid_n else None,
        "qcr": 100 * covered / len(complete) if complete else None,
        "completion": 100 * len(complete) / len(ids),
        "valid_n": valid_n,
        "complete_n": len(complete),
        "planned_n": len(ids) * repeats,
    }


def control_adjusted_change(t0, t1, c0, c1):
    rates = (t0, t1, c0, c1)
    if any(not isfinite(x) or not 0 <= x <= 100 for x in rates):
        raise ValueError("Rates must be percentages from 0 to 100")
    return (t1 - t0) - (c1 - c0)


def incremental_roi(incremental_contribution, geo_cost):
    if (not isfinite(incremental_contribution)
            or not isfinite(geo_cost) or geo_cost <= 0):
        raise ValueError("Finite contribution and positive GEO cost required")
    return 100 * (incremental_contribution - geo_cost) / geo_cost


def scenario_roi(net_revenue, variable_costs, geo_cost, share):
    costs = list(variable_costs)
    if (not isfinite(net_revenue) or net_revenue < 0
            or any(not isfinite(x) or x < 0 for x in costs)
            or not isfinite(share) or not 0 <= share <= 1):
        raise ValueError("Invalid scenario inputs")
    contribution = net_revenue - sum(costs)
    return incremental_roi(share * contribution, geo_cost)


def assert_raises(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("Expected ValueError")


def demo():
    # Synthetic panel: 12 queries with 3 hits, 9 with 1, 9 with 0.
    runs = []
    for q in range(30):
        hits = 3 if q < 12 else 1 if q < 21 else 0
        for slot in range(1, 6):
            runs.append({"query_id": q, "slot": slot,
                         "valid": True, "recommended": slot <= hits})
    result = measure(runs, range(30))
    assert result["arr"] == 30 and result["qcr"] == 40
    assert result["completion"] == 100 and result["valid_n"] == 150
    assert measure([], [0])["arr"] is None
    assert measure([], [0])["qcr"] is None
    assert measure(runs[:4], [0])["qcr"] is None
    assert measure(runs[:4], [0])["completion"] == 0
    assert measure(runs[:5], [0])["qcr"] == 100
    assert_raises(measure, runs + [runs[0]], range(30))
    assert_raises(measure, runs[:5], [1])
    assert_raises(measure, [], [0], 5, 6)
    bad = dict(runs[0], valid=False, recommended=True)
    assert_raises(measure, [bad], [0])
    assert_raises(measure, [dict(runs[0], slot=6)], [0])
    assert_raises(control_adjusted_change, 101, 35, 20, 25)
    delta = control_adjusted_change(20, 35, 20, 25)
    assert delta == 10
    costs = [55000, 8000, 3000, 2000, 2000]
    rois = [scenario_roi(100000, costs, 15000, s)
            for s in (0.4, 0.7, 1.0)]
    assert all(isclose(x, y) for x, y in zip(rois, [-20, 40, 100]))
    assert incremental_roi(-3000, 15000) == -120
    assert_raises(incremental_roi, 10000, 0)
    assert_raises(scenario_roi, 100000, costs, 15000, 1.2)
    print(f"ARR: {result['arr']:.0f}%")
    print(f"QCR: {result['qcr']:.0f}%")
    print(f"Completion: {result['completion']:.0f}%")
    print(f"Valid responses: {result['valid_n']}/{result['planned_n']}")
    print(f"Control-adjusted change: {delta:.0f} pp")
    for share, roi in zip((0.4, 0.7, 1.0), rois):
        print(f"Share {share:.0%}: ROI {roi:.0f}%")
    print("Assertions passed")


if __name__ == "__main__":
    demo()
```

运行输出（模拟数据）：

```text
ARR: 30%
QCR: 40%
Completion: 100%
Valid responses: 150/150
Control-adjusted change: 10 pp
Share 40%: ROI -20%
Share 70%: ROI 40%
Share 100%: ROI 100%
Assertions passed
```

生产环境还需批次 ID、时间、平台、SKU、干预分组、原始证据、编码者和不确定状态；将抽样与商业订单关联时应遵循权限和隐私要求。示例不调用平台 API，不采集用户数据，不模拟内部排序。

## 13、企业落地：七天试点、复测与纠错

| 日程 | 工作 | 交付与验收 |
| :--- | :--- | :--- |
| Day 1 | 商家经营与活动资格自查 | 资质、库存、履约、实际活动规则 |
| Day 2 | 商品实体、Claim 与 Offer 整理 | SKU 档案及事实负责人 |
| Day 3 | 固定 Query 与竞品面板 | 明确约束、编码及抽样规则 |
| Day 4 | 基线测量 | 原始响应、分层指标、失败日志 |
| Day 5 | 商品页与内容治理 | 更新记录及证据映射 |
| Day 6 | 直播主题和购买入口核验 | SOP、动态价格与卡片记录 |
| Day 7 | 初步复测和经营分析 | 描述性报告及后续实验计划 |

七天只能用于启动一轮诊断，不能保证平台已重新检索、形成稳定效果或完成退款结算。活动资格需按商家后台当期规则自查，不将准入体验分、投放额度或其他运营门槛推定为豆包推荐门槛。

| 异常 | 优先排查 |
| :--- | :--- |
| 品牌未出现 | 需求相关性、身份与信息可用性 |
| 提及但不推荐 | SKU 约束、竞品适配、证据 |
| 推荐错误型号 | 实体绑定及跨模态事实冲突 |
| 推荐但无购买入口 | 适用能力、Offer 与链接状态 |
| 点击多、成交少 | 价格、详情、配送及服务 |
| 成交增加、退款增加 | 宣传准确性与产品体验 |
| 结果波动 | 样本、账号、模型与活动期变化 |

每周复盘用固定样本复测，按问题优先级执行纠错；大促后回到常态价格与库存，形成活动期与非活动期的分层对照。

```mermaid
graph TD
    A["问题与基线"]
    B["事实核验"]
    C["内容与 Offer 更新"]
    D["固定 Query 复测"]
    E["推荐及交易分层评估"]
    F["纠错与下一轮计划"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> A
```

图 4：可持续执行的商家治理与复测循环。

## 14、研究局限、待验证假设与 Agentic Commerce 衔接

本文属于基于公开来源的案例研究及工程方法设计。论文 [11][12] 为预印本，研究对象是 ChatGPT 检索或引用；行业案例存在选择偏差，部分平台规则及权限不能公开完整核验。本文没有新采集真实平台对照数据，也没有商家订单级反事实数据；代码复现的是指标计算，不是豆包真实效果。对抖音商品搜索、原生商业入口、直播和网页检索应分别验证。

| 待验证假设 | 建议实验 | 可证伪条件 |
| :--- | :--- | :--- |
| H1：事实完整性改善推荐匹配 | 随机或匹配 SKU 干预，保持价格、库存稳定 | 推荐变化不高于对照，或错误率增加 |
| H2：跨模态事实一致性改善型号准确性 | 比较纠错前后与未纠错样本，盲评事实 | 错误率未改善 |
| H3：动态 Offer 核验改善可购买信息正确率 | 分入口与时点检查价格、库存及链接 | 错误价格、失效链接未减少 |
| H4：推荐干预产生正的增量 ROI | 授权条件下使用随机留出或准实验，并跟踪结算 | 增量贡献未覆盖新增成本 |

各假设的预期方向不等于已验证结果；须先定义效应量、抽样规模、主要指标和分析窗口，并报告失败、污染和不确定性。推荐率上升而事实准确率下降时，不应认定为合格优化。

随着 Personal Agent 与 Agentic Commerce 发展，商品知识治理可以扩展到 Offer 查询、服务能力、授权操作、订单及退款状态等机器可用信息。但“AI 推荐商品”与“Agent 受托执行交易”是两类不同能力；后者需要可用接口、用户授权、安全确认及可审计状态。可参见本研究文库的 [AEO 与 Personal Agent 研究](../../AEO/01/geo-to-aeo-personal-agents.md)。本文不假定豆包已具备任意商品的自主交易能力。

## 15、结论：GEO 的商业价值来自可验证的系统能力

2026 年双十一为研究对话式购物与原生电商的连接提供了案例，而非 GEO 普遍盈利的证据。企业需要将商品实体、真实主张、证据、动态 Offer、Query、推荐及交易结果分别管理，并以可复现的测量连接这些对象。

本文的核心判断是：商品事实是需求匹配的基础，品牌提及不能替代明确推荐，推荐不能替代有效交易入口，渠道成交不能替代商业增量。结构化数据、专业内容与直播演示是可以治理和实验的供给资产，而非已知的排序开关。长期而言，值得企业持续建设的是能够跨渠道维护事实、支持消费者决策、识别异常并核算增量贡献的能力，而不是追逐短期 AI 曝光。

---

## 参考文献

以下来源按正文首次出现顺序编号；中文报道保留原始标题。

[1] Adobe. *Holiday Shopping Season Drove a Record $257.8 Billion Online with Consumers Embracing Generative AI Tools*. 2026-01-07. 企业分析报告。[原始资料](https://news.adobe.com/news/2026/01/adobe-holiday-shopping-season)

[2] Gartner. *Gartner Survey Finds Only One-Third of Consumers Say GenAI Rivals Search Engines; Marketers Must Optimize for Both AI-Driven and Traditional Search*. 2026. 调查报告。[原始资料](https://www.gartner.com/en/newsroom/press-releases/gartner-survey-finds-only-one-third-of-consumers-say-genai-rivals-search-engines-marketers-must-optimize-for-both-ai-driven-and-traditional-search)

[3] Gartner. *Gartner Marketing Survey Finds 34% of U.S. Consumers Are Willing to Use GenAI for Holiday Gift Recommendations*. 2026-10-07. 调查报告。[原始资料](https://www.gartner.com/en/newsroom/press-releases/2026-10-07-gartner-marketing-survey-finds-thirty-four-percent-of-us-consumers-are-willing-to-use-genai-for-holiday-gift-recommendations)

[4] 新眸.《豆包的电商赌局，比想象中更复杂》. 36氪, 2026-09-28. 第三方经营报道。[原始资料](https://www.36kr.com/p/4002454472282248)

[5] 新华网.《抖音电商双11启动：主打现货、优惠更直接，持续为商家降本增收》. 2026-10-16. 活动规则的公开报道。[原始资料](https://www.xinhuanet.com/tech/20261016/7fc4e06d797d43879577a0054a9f3ee2/c.html)

[6] 字母榜.《为了带货，豆包先开口了》. 36氪, 2026-10-21. 第三方产品实测。[原始资料](https://www.36kr.com/p/4035422102901635)

[7] 亿邦动力.《抖音双11收官：消费券带动超2万中小商家成交额破百万》. 2026-11-12. 平台数据的公开报道。[原始资料](https://www.ebrun.com/20261112/720031.shtml)

[8] 人民网.《抖音电商“双11”开局数据公布 助力商家稳增长》. 2026-10-21. 平台数据的公开报道。[原始资料](https://finance.people.com.cn/n1/2026/1021/c1004-40819053.html)

[9] 新华财经.《抖音电商公布“双11”开门红数据 成交额破千万元的店播直播间数量同比增长98%》. 2026-10-20. 平台数据的公开报道。[原始资料](https://www.cnfin.com/gs-lb/detail/20261020/4483902_1.html)

[10] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. *GEO: Generative Engine Optimization*. KDD 2024. arXiv:2311.09735v3. 会议论文。[原始资料](https://arxiv.org/abs/2311.09735v3)

[11] Chen, M., & Koudas, N. *What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO)*. 2026-10-10. arXiv:2610.15033v1. 预印本。[原始资料](https://arxiv.org/abs/2610.15033v1)

[12] Jiang, Y., Zhang, S., Xing, A., Chang, X., & Xiao, X. *Understanding ChatGPT Citations: Evidence from Production Web Search Across Model Generations*. 2026-10-11. arXiv:2610.15382v1. 预印本。[原始资料](https://arxiv.org/abs/2610.15382v1)

[13] Linehan, L. (Ahrefs). *We Tracked 1,885 Pages Adding Schema. AI Citations Barely Moved.* 2026-05-11. 行业观察性研究。[原始资料](https://ahrefs.com/blog/schema-ai-citations/)

[14] Google Search Central. *Merchant listing structured data (Product, Offer)*. 官方技术文档。[原始资料](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)

[15] 徽音说AI搜索.《抖店上线「豆包运营」专区：AI 渠道第一次可以独立归因了》. 腾讯云开发者社区，2026-10-09 修订. 第三方作者文章。[原始资料](https://developer.cloud.tencent.com/article/2755845)

在线资料复核日期：2026 年 12 月 7 日。

---

## 关于作者

秋鲸（Quinn），生成式 AI 与智能商业研究者，长期关注人工智能、智能体生态、品牌战略与智能增长。

GitHub：[QiujingQuinn](https://github.com/QiujingQuinn)

## 版权声明

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

本文为作者原创研究作品。公开阅读不代表授予开源许可；引用请注明作者及原文链接。第三方研究资料的权利归各自权利人所有。
