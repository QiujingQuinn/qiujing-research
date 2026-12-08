# 2026 年双十一千问 GEO：从商品语义召回与事实治理到 AI 购物、交易承接及增量 ROI

**作者：秋鲸 Quinn**

[English](./qwen-commerce-geo.en.md)

## 摘要

千问 App 与淘宝天猫的商品及交易体系连接，为生成式引擎优化（Generative Engine Optimization，GEO）提供了不同于网页引用的研究场景。2026 年双十一是观察商品发现、自然语言约束、商品比较、交易服务及商家经营 Agent 的一个时间窗口。本文结合平台公开资料、淘宝搜索与推荐技术研究、生成式搜索引用研究，沿用企业 GEO 工程化实践及生成式 AI 检索与推荐机制研究中的 Claim–Evidence、实体治理、CAMR 与多模态事实一致性（MFC）研究基础，将豆包双十一 GEO 研究的商品治理及增量测量框架适配至千问×淘宝场景。

本文重点研究三个问题：如何管理商品实体与动态交易 Offer，使复杂购买需求得到准确表达和匹配；如何在无法观察完整内部候选集的条件下评价 AI 推荐；如何区分渠道归因、广告效果、经营 Agent 效率与自然推荐带来的因果增量。研究提供八阶段诊断框架、SKU 事实档案、分层 Query 基准、对照实验设计、指标及可执行 Python 示例。本文属于公开资料分析与工程方法研究，未采集新的千问原生对照实验或真实商家订单数据；模拟结果仅验证计算逻辑，不证明实际收益。

**关键词：** GEO；千问；淘宝天猫；双十一；AI 购物；语义检索；生成式重排；商品实体；Offer；CAMR；Query Benchmark；增量 ROI；Agentic Commerce

## 1、研究问题与研究体系

传统电商搜索已经使用语义检索和推荐技术；生成式 AI 的增量能力在于将自然语言交互、需求澄清、商品比较解释和交易服务组织在一起，而非简单替代货架搜索。假设用户询问：“双十一预算 3500 元左右，家里养猫，希望扫地机器人防缠绕能力好，最好支持自动集尘和拖布自清洁，后期维护方便。应该怎么选？”

| 维度 | 示例需求 |
| :--- | :--- |
| 品类与任务 | 扫地机器人；比较并选择 |
| 预算与时间 | 3500 元左右；双十一 |
| 场景 | 宠物毛发；养猫家庭 |
| 主要需求 | 防缠绕能力 |
| 功能偏好 | 自动集尘、拖布自清洁 |
| 服务与体验 | 维护便利性 |

“左右”不是严格上限，“最好支持”也不是必选项。应记录原始措辞，将硬约束、软偏好与交易约束分开，并在需要时由用户澄清。该 Query 是假设示例，不是平台实测。

本文延续[第一篇 Claim–Evidence 与 RAG](../../GEO/engineering-practice/01/enterprise-geo-engineering.md)、[第二篇可计算评估](../../GEO/engineering-practice/02/geo-evaluation-framework.md)、[第三篇 GEO Identity Layer](../../GEO/engineering-practice/03/geo-identity-layer.md)、[第四篇 Entity Governance](../../GEO/engineering-practice/04/entity-governance-system.md)、[CAMR 引用与推荐机制研究](../../GEO/retrieval-and-recommendation/01/ai-citations-and-recommendations.md)、[多模态 GEO 与 MFC 研究](../../GEO/retrieval-and-recommendation/02/doubao-multimodal-geo.md)与[豆包双十一 GEO 研究](../01/doubao-commerce-geo.md)。本文的增量是千问与货架电商生态下的技术证据、SKU/Offer 约束、屏幕上下文与经营归因研究，而不是另造一套互不兼容的通用指标。

## 2、2026 双十一：平台能力与统计口径

### 2.1 时间线

| 时间 | 可追溯的公开信息 | 来源与证据边界 |
| :--- | :--- | :--- |
| 2025-10-16 | 淘宝天猫 AI 搜推及导购升级 | 发布会媒体报道 [1] |
| 2026-05-11 | 千问 App 全面连接淘宝天猫商品目录；淘宝推出千问购物助手 | 集团公告 [2] |
| 2026-10-13 | 千问 Go 体验申请上线，报道包含价保测试案例 | 媒体转述 [3] |
| 2026-10-14 | 千问办公电商版开启邀测 | 新华网报道 [4] |
| 2026-10-15 | 双十一预售启动 | 集团公告 [5] |
| 2026-10-20 | 正式开卖；千问官方介绍逐步开放的共享屏幕陪逛 | 集团公告及官方社交账号 [5][6] |
| 2026-11-11 | 本届双十一收官 | 11 月 17 日媒体回顾 [7] |

报道、公告与实际功能首次开放的日期并不必然一致；邀测或灰度开放不能代表全部账号可用。集团公告描述的购物、订单、物流及售后能力也不意味着所有交易均无需用户确认。

### 2.2 三组规模数据不可混用

| 指标 | 公开数值 | 统计对象 |
| :--- | ---: | :--- |
| 2025 年 AI 商品理解与组织 | 约 20 亿 | 淘宝天猫搜推升级 [1] |
| 2026 年 5 月接入商品 | 超 40 亿 | 千问可连接的淘宝天猫目录 [2] |
| 2026 年双十一参与商品 | 7200 万 | 大促参与商品 [5] |

2025 年发布会同时报告复杂语义搜索相关性提高 20 个百分点、推荐信息流点击量提高 10%、商家广告 ROI 提高 12% [1]。这些是平台披露的既有搜推与广告指标，未经本文独立审计，不能移用为千问自然推荐的效果。2026 年活动公告称参与品牌超过百万 [5]；参与规模不是实际 AI 曝光，也不是去重 SKU 数或 AI 成交。收官报道同样主要描述全平台经营表现 [7]。本次检索未找到足以计算千问双十一独立自然推荐 GMV 或因果增量的公开数据。

## 3、技术基础：检索、重排与引用

### 3.1 淘宝公开机制与语义检索

淘宝算法说明披露了搜索意图识别、候选召回、排序，以及推荐场景中的个性化和多样性处理 [8]。其适用范围和任务不是千问购物助手完整技术实现的公开证明。对于向量语义检索，可用余弦相似度解释一种常见方法：

```math
\cos(q,p)=\frac{q\cdot p}{\lVert q\rVert_2\,\lVert p\rVert_2}
```

$q$ 与 $p$ 分别为非零查询和商品向量。这是一般数学定义，不是千问排序函数。语义相似不能替代硬约束核验，例如预算上限或某 SKU 必须具备自动集尘功能。

### 3.2 列表级生成式重排

Meng 等提出 SORT-Gen，通过有序回归与生成式列表选择处理多目标及多样性；论文摘要报告淘宝百亿补贴场景的线上实验 CLCK +4.13%、GMV +8.10% [9]。这支持列表级优化在淘宝部分业务中的应用，不证明千问采用该模型，更不能当成千问双十一的增长率。商家可以据此提出差异化选择价值的研究假设：满足相似约束的商品仍可能因为候选互补性、价格及偏好不同而产生不同展示结果。

### 3.3 GEO 研究及外推边界

| 研究 | 可采用的研究启示 | 不支持的结论 |
| :--- | :--- | :--- |
| Aggarwal 等，GEO [10] | 以黑盒方式测试生成答案可见性 | 可见性等于成交 |
| Chen 与 Koudas，2026 预印本 [11] | 关注语义匹配、检索及模型知识 | 解释比例等于千问权重 |
| Ahrefs，2026 行业研究 [12] | 区分结构化管理价值和引用因果效果 | 添加 Schema 必然获推荐 |

Chen 与 Koudas 分析两个 90 天窗口中的 158,099 条回答、468,037 条引用；在其 ChatGPT 检索研究中，检索因素与页面属性分别解释约 32% 和 2.8% 的站内引用差异 [11]。该预印本研究的是网页引用，非淘宝商品召回。Ahrefs 在约 600 万 URL 的观察之后，比较 1,885 个新增 JSON-LD 页面与约 4,000 个匹配对照页面；匹配 DiD 报告 Google AI Overviews -4.6%、AI Mode +2.4%、ChatGPT +2.2%，后两项与零差异无法统计区分 [12]。这不是电商 SKU 属性实验。

Bagga 等的 E-GEO 研究提供长文本购买 Query 与相关商品的公开测试集，并比较商品描述改写与生成式排序 [16]。该研究采用受控候选商品的排序任务，不是千问原生候选召回实验，也不直接提供真实订单增量。它为本篇的分层 Query 基准提供更直接的电商研究参照；本篇不复现其结果或声称发现新的通用排名规则。

依照 CAMR，将引用、事实吸收、品牌或商品提及、明确推荐独立记录；可观察事实支持关系不证明模型内部因果依赖。原生商品卡没有公开引文时，引用与吸收应标记不可观察，而非零。品牌长期认知与动态商品事实也需分别管理。

## 4、八阶段商家侧诊断模型

沿用豆包双十一 GEO 研究的分析思路，以下是商家侧的诊断层，而非平台内部流水线。阶段可能并行、回溯或不可观察，交易卡也可独立于文本推荐出现。

```mermaid
flowchart TD
    Q["用户 Query"]
    I["意图与约束"]
    E["商品实体与 SKU"]
    C["候选召回"]
    V["事实与证据"]
    R["比较与推荐"]
    T["交易入口与 Offer"]
    M["效果评估"]
    Q --> I
    I --> E
    E --> C
    C --> V
    V --> R
    R --> T
    T --> M
    M -.-> Q
```

图 1：概念诊断链路；箭头表示分析关系，不表示实际内部执行顺序。

| 层 | 研究问题 | 可检查对象 |
| :--- | :--- | :--- |
| Query | 用户提出什么任务 | 原始问题、上下文 |
| Intent | 哪些约束与偏好 | 人群、场景、预算 |
| Entity | 对应哪个商品 | 品牌、型号、SKU |
| Candidate Retrieval | 哪些候选可能匹配 | 信息可获得性；内部全集通常不可见 |
| Evidence | 关键事实有无依据 | 参数、说明书、测评及时间 |
| Recommendation | 是否明确推荐 | 文本、推荐理由、比较结果 |
| Commerce | 是否可完成后续操作 | 商品卡、Offer、价格、库存、售后 |
| Measurement | 如何评价和反馈 | 采样、事实错误、订单与增量 |

可将需求匹配、事实可靠性、价格、偏好、供给、多样性作为商家侧诊断维度，但不赋予未经验证的固定算法权重。没有推荐不能直接推断未召回、降权或处罚。

## 5、假设案例：3500 元扫地机器人

下表所有商品与数值均为模拟，非真实商品或平台测试。

| 维度 | A | B | C |
| :--- | :--- | :--- | :--- |
| 活动价（元） | 3499 | 2999 | 3699 |
| 防缠绕 | 支持 | 支持 | 支持 |
| 自动集尘 | 支持 | 不支持 | 支持 |
| 拖布自清洁 | 支持 | 支持 | 支持 |
| 宠物场景资料 | 完整 | 较少 | 完整 |
| 维护说明 | 详细 | 一般 | 详细 |

若预算是严格 3500 元上限，C 不符合；若只是参考预算，则可在解释价差后考虑 C。若自动集尘为硬约束，B 不符合。A 在此表中符合更多明示条件，但不能从这些字段推出平台必定首推 A。

| 未获推荐的假设 | 检查与验证 |
| :--- | :--- |
| 需求表达或匹配不足 | 核验功能及场景，改变单一约束重复测试 |
| 型号或 SKU 混淆 | 核对版本、基站和真实在售链接 |
| 动态 Offer 不一致 | 检查券资格、库存、时间与地区 |
| 竞品差异与证据 | 比较真实参数、体验和独立依据 |
| 品牌认知差异 | 在控制商品事实后进行品牌条件对照 |
| 结果波动 | 固定入口与账号状态，跨时间复测 |

这些是可证伪的诊断假设；不应把任何一项当作已经确定的失去推荐原因。

## 6、商品知识工程与动态 Offer

应区分 Product（产品实体）、Variant/SKU（销售版本）和 Offer（卖家、价格、库存及履约条件）。同一型号可能对应不同销售组合或卖家；商品参数与促销事实的生命周期也不同。以下 JSON 是内部事实治理样例，不是淘宝官方接口协议。所有标识、价格和证据定位均为虚构演示。

```mermaid
flowchart TD
    P["产品实体 Product"]
    S["销售版本 SKU"]
    F["稳定事实"]
    O["动态 Offer"]
    E["声明证据"]
    G["责任人与变更记录"]
    P --> S
    S --> F
    S --> O
    E --> F
    G --> F
    G --> O
```

图 2：商品知识治理关系。证据支持稳定声明，动态 Offer 需进行带时间戳的核验；该结构不是平台官方 Schema。

```json
{
  "synthetic": true,
  "product": {
    "brand": "Example Brand",
    "model": "M3500",
    "category": "Robot vacuum"
  },
  "sku": {
    "id": "M3500-A",
    "variant": "Standard dock",
    "stable_facts": {
      "anti_tangle": true,
      "auto_dust_collection": true,
      "mop_self_cleaning": true
    }
  },
  "offer": {
    "id": "OFFER-DEMO-01",
    "seller_id": "SELLER-DEMO",
    "currency": "CNY",
    "list_price": 3999,
    "promotion_price": 3499,
    "promotion_condition": "Illustrative only",
    "stock": 120,
    "observed_at": "2026-10-23T10:00:00+08:00",
    "valid_until": null
  },
  "evidence": [
    {
      "claim": "anti_tangle",
      "source": "Illustrative manual",
      "locator": "p. 12"
    },
    {
      "claim": "mop_self_cleaning",
      "source": "Illustrative technical guide",
      "locator": "Feature section"
    }
  ],
  "scenarios": [
    "Pet household",
    "Daily floor cleaning"
  ],
  "owner": "Product operations"
}
```

稳定事实应关联型号及证据，动态 Offer 应包含卖家、币种、适用条件和时间戳。实际部署须增加权威来源、更新责任人、有效期、冲突处理与变更历史。不得把不同版本的功能合并成一个不加限定的商品声明。

内容组织建议采用“问题—直接回答—参数与证据—适用场景—购买条件”。FAQ 优先覆盖身份、场景、版本差异、使用维护和交易服务；每个主力 SKU 可先整理 20–30 条真实高频问题，这只是运营起点，不是排名门槛。交易页面、品牌产品资料、独立测评及真实反馈承担不同证据职能，不是平台官方信源权重等级。出现参数冲突时应修订事实源，而非增加同质化文章。

## 7、Query 基准与商家执行

| Query 类别 | 示例 | 试点数量 |
| :--- | :--- | ---: |
| 品类认知 | 扫地机器人怎么选 | 5 |
| 场景需求 | 养猫家庭适合什么扫地机器人 | 10 |
| 属性约束 | 3500 元左右带自动集尘的型号 | 5 |
| 竞品比较 | A 型号和 B 型号有何区别 | 5 |
| 交易导向 | 双十一怎么买更划算 | 5 |
| 合计 | | 30 |

以人群、场景、约束构建真实问题；避免诱导模型输出指定品牌。样本来源应注明客服、搜索记录或研究者构造，不能将研究者构造的问题视为用户搜索量。对中文消费者入口，英文研究文章也应保留相同中文 Query 作为实验输入，不将翻译直接混入基准。

| 商家类型 | 优先策略 |
| :--- | :--- |
| 中小商家 | 1–3 个主力 SKU；20–30 个真实问题；先修复事实，再复测 |
| 头部品牌 | 产品实体总库、跨渠道一致性、竞品对照和推荐份额 |
| 白牌及产业带 | 明确销售主体、稳定型号、材料工艺、质量证据和服务 |
| 高客单价商品 | 比较指南、安装及维护、耗材成本和售后证据 |

推荐的七天试点可依次安排：D1 核对商品及活动资格；D2 完善 SKU/Offer；D3 建立 30 条 Query 与对照；D4 采集基线；D5 修复商品事实；D6 核对直播和交易入口；D7 首轮复测。七天只能建立试点，不保证统计显著或销量增长。大促期间每天核验价格库存、定时复测并复盘订单退款，正式效果评价应跨足够的观察窗口。

## 8、AI 陪逛、千问 Go、直播与经营 Agent

2026 年 10 月 20 日千问官方社交账号介绍共享屏幕陪逛，可在购物 App 页面上围绕评价、规格和参数发起语音咨询，并说明功能逐步开放 [6]。这一场景将页面上下文带入辅助购物，但不能证明页面被长期索引或获得自然推荐权重。测试应分别记录无屏幕上下文的独立购物 Query 与屏幕辅助比较。

千问 Go 体验申请及价保任务案例由媒体报道 [3]，体现了从回答到多步骤服务执行的研究方向。应记录授权、操作结果、失败及人工确认；不能将体验案例外推为普遍自主支付或普遍服务可用性。千问办公电商版的跨平台经营、素材及 ROI 分析能力是商家侧生产力工具 [4]，不等于千问购物自然流量具备独立归因字段。

直播间亦应区分传统经营指标与 AI 观察事件。公开资料不足以确定千问按照停留率、GPM 或开播时长执行固定推荐加权。

| 直播模块 | 验收标准 |
| :--- | :--- |
| 标题与主推商品 | 明确品类、真实卖点和对应 SKU |
| 功能演示与比较 | 可核实且不混用版本 |
| 优惠与交易 | 券条件、库存及结算一致 |
| 服务 | 配送、退换与真实政策一致 |
| AI 观察 | 记录是否提及直播、卡片可用性和解释准确性 |

假设一场 60 分钟直播可按 0–5 分钟主题介绍、5–15 分钟选购、15–30 分钟演示、30–40 分钟版本比较、40–50 分钟答疑、50–60 分钟优惠及服务说明组织。这是商家运营模板，而非平台推荐规则。

## 9、可计算、可复现的推荐评估

### 9.1 实验设计与记录

建议分别在千问 App、淘宝千问购物助手的同一模式下测试 30 条固定 Query，每条预定 5 个有效独立会话采样，共 150 个有效回答/入口、两个入口共 300 个。记录所有尝试（包括失败），预先设定补采规则和最大重试次数；成功采样不得通过挑选推荐结果获得。两个入口不可直接合并为单一推荐率。

至少保存入口、版本（未知则标记）、query_id、原始 Query、run_id、时间及地区、账号及个性化状态（脱敏）、新会话/前置对话、目标 SKU、Offer 快照、原始回答、证据定位、是否有效、推荐/首选/卡片判定及错误事实。截图及日志在授权后保存，公开数据需脱敏。不具备平台观察数据时，不应声称完成实测。

预设编码规则：有效的非推荐回答仍进入分母；技术失败或未完成回答应记录而非当作未推荐；明确首选必须属于明确推荐。两位标注者独立评价一部分样本，记录分歧与一致性；不把列表首位自动认定为首选。对不可观察指标使用缺失值；同时报告有效采样率、未完成 Query 数、入口状态可观察率及事实可核验覆盖情况。

```mermaid
flowchart TD
    A["预设 Query 与对照"]
    B["记录基线"]
    C["实施并记录优化"]
    D["同条件重复采样"]
    E["标注有效回答及事实"]
    F["比较组间变化"]
    G["复盘限制并修订"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G -.-> A
```

图 3：预先设定的实验评估闭环。复盘修订用于下一轮测试，不得事后改变本轮基准。

### 9.2 指标与数学口径

| 指标 | 定义 |
| :--- | :--- |
| RR | 明确推荐目标 SKU 的有效回答比例 |
| QC | 完成预定 5 次有效采样且至少 3 次明确推荐的 Query 比例，以完成采样的 Query 为分母 |
| FR | 明确列为首选的有效回答比例 |
| FA | 已核验正确的关键事实占已核验事实的比例 |
| CE | 可观察交易入口状态的有效回答中，展示目标 SKU 有效交易入口的比例 |
| DiD | 实验组前后变化减去对照组前后变化 |

**明确推荐率 (RR)**

```math
\mathrm{RR}=\frac{N_{\mathrm{rec}}}{N_{\mathrm{valid}}}
```

**Query 覆盖率 (QC)**

```math
\mathrm{QC}=\frac{Q_{\mathrm{covered}}}{Q_{\mathrm{complete}}}
```

**首选率 (FR)**

```math
\mathrm{FR}=\frac{N_{\mathrm{first}}}{N_{\mathrm{valid}}}
```

**事实准确率 (FA)**

```math
\mathrm{FA}=\frac{F_{\mathrm{correct}}}{F_{\mathrm{verified}}}
```

**交易入口率 (CE)**

```math
\mathrm{CE}=\frac{N_{\mathrm{usable}}}{N_{\mathrm{observable}}}
```

**双重差分 (DiD)**

```math
\mathrm{DiD}=(\mathrm{RR}_{T,1}-\mathrm{RR}_{T,0})-(\mathrm{RR}_{C,1}-\mathrm{RR}_{C,0})
```

**变量定义**

| 变量 | 定义 |
| --- | --- |
| $N_{\mathrm{valid}}$ | 有效回答数 |
| $N_{\mathrm{rec}}$ | 明确推荐目标商品的回答数 |
| $N_{\mathrm{first}}$ | 明确将目标商品列为首选的回答数 |
| $Q_{\mathrm{complete}}$ | 完成预定五次有效采样的 Query 数 |
| $Q_{\mathrm{covered}}$ | 上述 Query 中至少三次获得明确推荐的 Query 数 |
| $F_{\mathrm{verified}}$ | 已核验的关键事实项总数 |
| $F_{\mathrm{correct}}$ | 已核验且正确的关键事实项数 |
| $N_{\mathrm{observable}}$ | 交易入口状态可观察的有效回答数 |
| $N_{\mathrm{usable}}$ | 上述回答中展示目标 SKU 有效交易入口的回答数 |
| $T$ | 实验组（Treatment Group） |
| $C$ | 对照组（Control Group） |
| $0,1$ | 干预前、干预后 |
| $\mathrm{RR}$ | 明确推荐率，按比例计算 |

分母为零时结果为 N/A，而不是 0。QC 必须同时报告完成 Query 数/计划 Query 数，避免漏采抬高覆盖率；超出预定 5 次的结果不得事后挑选，分析只使用预先指定采样轮次。FA 对无法核验的声明单独统计，严重安全/合规错误须单列。CE 是入口可用性，不是点击或订单。上述 3/5 及 30×5 仅为试点参数，不保证统计效力。

### 9.3 对照与推断

可选择可比 SKU 或分批实施，设定优化前后固定时间窗，记录同时发生的广告、折扣、库存和竞争变化。示例：实验组 RR 20%→35%，对照组 20%→25%，DiD 为 10 个百分点。若需因果解释，须论证平行趋势、无明显差异性冲击、稳定测量及有限干扰；平台可能在相近 SKU 间产生溢出。重复回答并非必然独立，应在 Query/日期/账号等合适层级处理聚类与不确定性；30×5 不等于 150 个独立消费者。没有真实样本时不报告置信区间或显著性。

```math
\mathrm{DiD}=(0.35-0.20)-(0.25-0.20)=0.10
```

以下 Python 3 示例仅使用标准库，全部数据为模拟。每次只传入同一入口、SKU 与时间窗的数据；`round` 表示预设有效采样槽位，失败尝试可保留并按规则补采。`entry=None` 和 `facts=[]` 表示缺少可用证据；可观察的未出现用 `False`。

```python
from collections import defaultdict
from math import isclose


def ratio(n, d):
    return n / d if d else None


def metrics(records, planned_ids, rounds=5, min_hits=3):
    planned = set(planned_ids)
    if not 1 <= min_hits <= rounds:
        raise ValueError("Invalid threshold")
    grouped = defaultdict(dict)
    for r in records:
        q, k = r["query_id"], r["round"]
        if q not in planned or not 1 <= k <= rounds:
            raise ValueError("Outside prespecified design")
        if not r["valid"]:
            continue  # retain failures in the raw attempt log
        if k in grouped[q]:
            raise ValueError("Duplicate valid query-round")
        if r["first_choice"] and not r["recommended"]:
            raise ValueError("First choice requires recommendation")
        grouped[q][k] = r
    valid = [r for runs in grouped.values() for r in runs.values()]
    complete = [runs for runs in grouped.values() if len(runs) == rounds]
    covered = sum(sum(r["recommended"] for r in runs.values()) >= min_hits
                  for runs in complete)
    entries = [r["entry"] for r in valid if r["entry"] is not None]
    facts = [f for r in valid for f in r["facts"] if f is not None]
    all_facts = [f for r in valid for f in r["facts"]]
    return {
        "RR": ratio(sum(r["recommended"] for r in valid), len(valid)),
        "QC": ratio(covered, len(complete)),
        "FR": ratio(sum(r["first_choice"] for r in valid), len(valid)),
        "FA": ratio(sum(facts), len(facts)),
        "CE": ratio(sum(entries), len(entries)),
        "completed_queries": len(complete),
        "planned_queries": len(planned),
        "valid_answers": len(valid),
        "attempts": len(records),
        "observable_entries": len(entries),
        "verified_facts": len(facts),
        "all_claims": len(all_facts),
    }


def did(t_pre, t_post, c_pre, c_post):
    return (t_post - t_pre) - (c_post - c_pre)


def incremental_roi(delta_c, project_cost):
    if project_cost <= 0:
        raise ValueError("Project cost must be positive")
    return (delta_c - project_cost) / project_cost


if __name__ == "__main__":
    # Synthetic records only; no Qwen observations.
    ids = [f"Q{q+1:03d}" for q in range(30)]
    records = []
    for q, qid in enumerate(ids):
        hits = 3 if q < 12 else 1 if q < 21 else 0
        for k in range(1, 6):
            records.append(dict(query_id=qid, round=k, valid=True,
                                recommended=k <= hits,
                                first_choice=k == 1 and q < 12,
                                entry=None, facts=[]))
    m = metrics(records, ids)
    assert isclose(m["RR"], .30) and isclose(m["QC"], .40)
    assert isclose(m["FR"], .08) and m["FA"] is None
    assert m["CE"] is None and m["completed_queries"] == 30
    assert metrics([], ids)["RR"] is None
    incomplete = metrics(records[1:], ids)
    assert incomplete["completed_queries"] == 29
    for invalid in [records + [records[0]],
                    records + [dict(records[0], round=6)]]:
        try:
            metrics(invalid, ids)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid sample accepted")
    assert isclose(did(.20, .35, .20, .25), .10)
    assert isclose(incremental_roi(-5000, 15000), -4/3)
    try:
        incremental_roi(1000, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Zero cost accepted")
    print(f"RR={m['RR']:.0%}; QC={m['QC']:.0%}; FR={m['FR']:.0%}")
    print("FA=N/A; CE=N/A; completed=30/30")
    print(f"DiD={did(.20, .35, .20, .25)*100:.1f} pp")
    contribution = 100000 - sum([55000, 8000, 3000, 2000, 2000])
    for share in [.4, .7, 1.0]:
        print(f"share={share:.0%}; ROI={incremental_roi(contribution*share,15000):.0%}")
    print("Boundary tests passed")
```

本地实际运行输出（模拟数据）：

```text
RR=30%; QC=40%; FR=8%
FA=N/A; CE=N/A; completed=30/30
DiD=10.0 pp
share=40%; ROI=-20%
share=70%; ROI=40%
share=100%; ROI=100%
Boundary tests passed
```

### 9.4 从指标到动作

| 现象 | 优先检查 |
| :--- | :--- |
| 品牌提及但未推荐 SKU | 型号映射、功能约束、证据 |
| SKU 被错误推荐 | 事实冲突、版本识别、Offer 状态 |
| 推荐但无有效购买入口 | 商品可售状态、账号功能范围 |
| 推荐改善但订单未变 | 点击、价格、转化、渠道归因 |
| 波动较大 | 时间、会话状态、抽样及平台变化 |

## 10、商业归因及增量 ROI

### 10.1 三类经营价值必须分开

自然 AI 推荐、付费广告和经营 Agent 效率分别核算。首先检查商家后台是否有明确来源字段、订单映射、归因窗口及退款结算信息；没有独立来源时不得把“其他流量”视为千问订单，无法控制平台生成链接时也不能假定可添加 UTM。即使有渠道归因，也不等于用户原本不会购买。

```mermaid
flowchart TD
    A["AI 自然推荐"]
    B["付费广告"]
    C["经营 Agent 效率"]
    D["观察到的经营结果"]
    E["可信反事实估计"]
    F["增量经营贡献"]
    G["项目增量成本"]
    J["单独核算效率收益"]
    H["增量 ROI"]
    C --> J
    A --> D
    B --> D
    D --> F
    E --> F
    F --> H
    G --> H
```

图 4：商业归因与增量贡献。付费广告会影响观察结果，估计自然 GEO 效果时须控制其变化；经营 Agent 效率单独核算。

### 10.2 贡献与增量模型

```math
C=R_{\mathrm{net}}-\sum_{i=1}^{m} V_i
```

```math
\Delta C=C_{\mathrm{obs}}-C_{\mathrm{cf}}
```

```math
\mathrm{ROI}_{\mathrm{GEO}}=\frac{\Delta C-K}{K},\quad K>0
```

**变量定义**

| 变量 | 定义 |
| --- | --- |
| $C$ | 项目成本前的经营贡献（此处不同于 DiD 中的对照组标记） |
| $R_{\mathrm{net}}$ | 净销售收入 |
| $m$ | 变动成本类别数 |
| $i$ | 变动成本类别索引 |
| $V_i$ | 第 $i$ 类变动成本 |
| $C_{\mathrm{obs}}$ | 观察到的经营贡献 |
| $C_{\mathrm{cf}}$ | 反事实经营贡献 |
| $\Delta C$ | 增量经营贡献，可为负 |
| $K$ | 项目增量投入，计算 ROI 时须大于零 |
| $\mathrm{ROI}_{\mathrm{GEO}}$ | GEO 增量投资回报率 |

$C$ 是项目成本前的经营贡献；净销售收入应扣除退款、折让等，并使用一致的会计口径。变动成本包括商品、履约、平台支付及售后等，不得将已经扣除的项目成本再次计入。增量贡献是观察组与合理反事实之间的贡献差，允许为负。项目投入大于零才计算 ROI。

| 模拟项目 | 金额（元） |
| :--- | ---: |
| 净销售收入 | 100000 |
| 商品成本 | 55000 |
| 履约成本 | 8000 |
| 平台及支付费用 | 3000 |
| 售后变动成本 | 2000 |
| 其他变动成本 | 2000 |
| GEO 项目投入 | 15000 |

项目投入前贡献为 30000 元。以下假设不同增量贡献比例，并假定增量订单的单位贡献与整体一致，属于敏感性分析，不是实际归因估计。

仅在此敏感性分析中，令 $s$ 为假设的增量贡献比例。

```math
\Delta C=sC,\qquad \mathrm{ROI}_{\mathrm{GEO}}=\frac{sC-K}{K}
```

| 假设比例 | 增量贡献（元） | 扣除项目投入后（元） | ROI |
| ---: | ---: | ---: | ---: |
| 40% | 12000 | -3000 | -20% |
| 70% | 21000 | 6000 | 40% |
| 100% | 30000 | 15000 | 100% |

盈亏平衡的增量贡献为 15000 元，在该情景下对应 50% 的贡献比例。真实实验可能出现负增量或更复杂的成本结构，因此不能用该比例模型替代反事实估计。代码中的 ROI 函数接受有符号增量贡献，而非限制为正向提升。需在退款成熟后核算，并考虑促销补贴、广告挤出及库存变化。

盈亏平衡条件如下（比例公式只适用于敏感性分析中经营贡献 $C$ 为正的情形）。下标 $\mathrm{BE}$ 表示盈亏平衡点（Break-even）。

```math
\Delta C_{\mathrm{BE}}=K,\qquad s_{\mathrm{BE}}=\frac{K}{C}=\frac{15000}{30000}=0.50
```

## 11、千问×淘宝与豆包×抖音：共享框架，分开验证

| 维度 | 千问×淘宝 | 豆包×抖音 |
| :--- | :--- | :--- |
| 典型生态基础 | 商品货架、搜索、交易与售后 | 内容、直播、商品与交易 |
| 本文关注入口 | 千问 App、淘宝助手、屏幕辅助 | 对话、商品卡、内容及直播 |
| 治理重点 | SKU、Offer、参数、比较 | SKU、Offer、视频事实、直播 |
| 公共方法 | 商品事实、需求匹配、明确推荐与交易承接 | 商品事实、需求匹配、明确推荐与交易承接 |
| 商业归因 | 核实实际后台来源及订单数据 | 豆包双十一 GEO 研究所述公开报道；核实实际后台字段 |

上述是研究侧的重点区别，不是两个平台能力的穷尽列表或算法对照表。不能迁移直播阈值、广告费率、数据字段或推荐权重。两篇文章共享治理与测量口径，平台差异应由同条件实验识别，而非生态叙事决定。

## 12、合规边界与后续研究

商家必须避免虚构评测、伪造权威数据、刷评、混淆型号或长期展示失效优惠。中央网信办 2026 年专项行动将恶意营销中的 AI 数据投毒列入治理重点 [13]；互联网广告可识别性执法指南与生成合成内容标识办法也可能适用 [14][15]。是否构成广告及标识义务须结合实际行为和适用规则判断。本文不提供规避平台机制的操作方法。

后续研究应优先取得获授权的千问原始回答与卡片记录、商品/Offer 历史快照、商家可识别渠道数据以及带对照的经营贡献数据。还应测试多轮偏好、屏幕辅助与独立检索之间的差异；商品 API 的可调用性需由平台接口和用户授权验证。内部拥有 API 不等于千问可以调用，用户曾购买某商品也不证明 Agent 永久默认该品牌。

## 13、结论

千问与淘宝的连接展示了生成式 AI 参与货架电商决策与服务的路径。本文将商品身份、事实证据、动态 Offer、Query 实验和增量财务评价放在同一商家诊断体系内；其价值在于区分可观察现象与机制假设，并将“是否推荐”转化成可以治理、重复采样与验证的具体问题。

GEO 的目标不应是让 AI 机械重复品牌名称，而是改善商品在真实需求下被发现、理解、比较与合理选择的条件。推荐、入口、成交和增量经营贡献必须独立测量。本研究尚未证明具体商家优化效果或千问内部算法结构，后续结论须以实际对照和可核验证据为基础。

## 参考文献与资料

[1] 第一财经 / Yicai. 淘宝天猫搜推智能总裁凯夫：做好用的AI，解决消费痛点，让商家增长. 2025-10-16. [Source](https://www.yicai.com/news/102866818.html)

[2] Alibaba Group. Alibaba Opens All of Taobao to Qwen AI, Ushering in a New Agentic Shopping Experience. 2026-05-11. [Source](https://www.alibabagroup.com/en-US/document-1991231293551017984)

[3] 观点网 / Guandian. 千问Go体验申请页上线千问APP 用户测试获70元航班延误理赔款. 2026-10-13. [Source](https://www.guandian.cn/m/show/612477)

[4] 新华网 / Xinhua. 千问办公电商版开启邀测 推动电商运营方式变革. 2026-10-14. [Source](https://www1.xinhuanet.com/tech/20261014/fc39a7dd2ad544afac093315a45306d3/c.html)

[5] Alibaba Group. 天猫以AI助力品牌把握增长机遇 双11参与规模创新高. 2026-10-15. [Source](https://www.alibabagroup.com/zh-CN/document-2047546975867371520)

[6] 千问官方微博 / Qwen official Weibo. 双11购物怕踩雷？千问共享屏幕陪你边逛边聊. 2026-10-20. [Source](https://sina.cn/news/detail/5356087383164897.html)

[7] 千龙网 / Qianlong, via 新京报 / The Beijing News. 第18个“双11”收官 AI与服务撑起新增长. 2026-11-17. [Source](https://www.bjnews.com.cn/detail/1794877923189054.html)

[8] Taobao. 淘宝网算法原理及信息处理情况说明. [Source](https://terms.alicdn.com/legal-agreement/terms/privacy_other/20220822071248467/20220822071248467.html)

[9] Meng, Y., Guo, C., Cao, Y., Liu, T., & Zheng, B. A Generative Re-ranking Model for List-level Multi-objective Optimization at Taobao. SIGIR 2025, pp. 4213–4218. DOI: 10.1145/3726302.3731935. arXiv:2505.07197. [Source](https://arxiv.org/abs/2505.07197)

[10] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. GEO: Generative Engine Optimization. KDD 2024, pp. 5–16. DOI: 10.1145/3637528.3671900. arXiv:2311.09735. [Source](https://arxiv.org/abs/2311.09735)

[11] Chen, M., & Koudas, N. What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO). 2026. Preprint, arXiv:2610.15033. [Source](https://arxiv.org/abs/2610.15033)

[12] Linehan, L. We Tracked 1,885 Pages Adding Schema. AI Citations Barely Moved. Ahrefs, 2026-05-11. [Source](https://ahrefs.com/blog/schema-ai-citations/)

[13] Cyberspace Administration of China. 中央网信办部署开展“清朗·整治AI应用乱象”专项行动. 2026-04-30. [Source](https://www.cac.gov.cn/2026-04/30/c_1779289298718765.htm)

[14] State Administration for Market Regulation. 互联网广告可识别性执法指南. 2024-08-23. [Source](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/ggjgs/art/2024/art_89824524f2804c5594e95408fbdf8602.html)

[15] Cyberspace Administration of China et al. 人工智能生成合成内容标识办法. 2025-03-14. [Source](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)

[16] Bagga, P. S., Farias, V. F., Korkotashvili, T., Peng, T., & Wu, Y. E-GEO: A Testbed for Generative Engine Optimization in E-Commerce. arXiv preprint, first submitted 2025. [Source](https://arxiv.org/abs/2511.20867)

## 研究声明

本文为秋鲸 Quinn 的独立研究成果。文中提出的分析框架、实验设计及评估方法均用于研究与工程实践，不代表相关平台官方算法、技术架构或商业效果承诺。模拟数据仅用于方法验证，不构成实际经营结果。

本文原创内容保留全部权利（All Rights Reserved）。引用的论文、平台资料及第三方研究成果，其相关权利归各自权利人所有。

[返回系列索引](../README.md) · [作者主页](https://github.com/QiujingQuinn)

Copyright © 2026 秋鲸 Quinn. All Rights Reserved.
