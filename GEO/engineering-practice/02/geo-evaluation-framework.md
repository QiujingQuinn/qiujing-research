# 企业 GEO 工程化实践（二）：如何建立可计算、可复现的 GEO 评估体系

[English](geo-evaluation-framework.en.md) · **简体中文**

**作者：** 秋鲸 Quinn

## 摘要

生成式引擎的答案会随问题表达、产品模式、时间及上下文发生变化。单次品牌提及或引用截图可以记录一个观察事件，却不足以估计长期可见性、事实准确性或优化的因果效果。本文承接企业 GEO 的实体、事实主张和证据治理架构，提出由可见性、准确性、引用质量、知识覆盖、稳定性与时效性组成的六维评估框架，明确各项指标的观测单位、分母、缺失处理及解释边界，并给出分层采样、人工校准、风险门槛、基线与对照设计以及可运行的合成数据算例。本文主张将 GEO Monitoring 建设为面向异常定位和事实纠错的测量系统，而非单一品牌排名工具。所提出的指标及算例属于工程设计，不代表商业平台实测结果或公开排名算法。

**关键词：** GEO；评估体系；事实核验；引用支持；重复采样；因果推断；可信可见性

**Abstract:** This article proposes a six-dimensional evaluation framework for enterprise generative engine optimization (GEO), covering visibility, factual accuracy, citation quality, knowledge coverage, stability, and freshness. It specifies measurement units, denominators, missing-data policies, repeated sampling, human calibration, risk gates, and controlled comparisons. A runnable synthetic example illustrates the calculations. The central argument is that GEO monitoring should function as a diagnostic and correction system rather than a brand leaderboard. The framework is an engineering proposal, not empirical evidence of commercial ranking gains.

## 1. 研究问题：从截图观察到实验测量

一次自然语言查询产生的答案并不是品牌的固定排名。即使问题文本相同，模型版本、检索索引、搜索模式、会话历史、区域、个性化设置及生成随机性也可能影响输出。一次截图可以证明某种答案曾在特定条件下出现，却无法估计该事件的出现概率、变化趋势或干预效果。

Aggarwal 等在 KDD 2024 的 GEO 论文中研究生成式答案中内容的可见度，报告特定实验条件下最高约 40% 的相对可见度改善 [1]。这不是品牌提及率增长 40 个百分点，也不是面向所有企业的效果保证。企业还需要检验答案是否正确、证据是否支持事实以及关键限定条件是否被保留。2026 年关于重复测量的预印本进一步讨论了跨运行、表达及时间的可见性波动 [5]；同期批判性综述也强调可见性具有多阶段性与部分可观察性 [6]。

本文将研究问题限定为三项：如何定义可计算的答案层指标；如何在外部引擎不可完全控制的情况下开展可比较的观测；如何从异常指标追溯至企业能够核验和修订的信息资产。这里的可复现主要指**测量协议与计算可复现**，而非保证第三方系统再次生成完全相同的回答。

## 2. 评估对象与统一数据契约

[企业 GEO 工程化实践（一）](../01/enterprise-geo-engineering.md) 已提出 Entity Matrix、Claim Matrix、Evidence Matrix、Query Matrix、Channel Matrix 与 Knowledge Hub 的通用参考架构。本文不重新定义这些对象，而是在其上引入 Observation（观测记录）及标注关系。

```mermaid
flowchart TD
    A[Query Matrix] --> B[采样协议]
    B --> C[外部引擎观测]
    C --> D[Observation]
    E[Entity Matrix] --> F[实体与事实核验]
    G[Claim Matrix] --> F
    H[Evidence Matrix] --> I[引用支持核验]
    D --> F
    D --> I
    F --> J[分项指标与风险]
    I --> J
    J --> K[诊断与纠错]
    K --> L[Knowledge Hub]
    L --> M[Content 与 Channel Matrix]
    M --> C
```

*图 1. 观测、核验与纠错闭环。发布内容可能影响外部引擎，但不保证被索引、检索或采用。*

应将不同统计对象分开：

| 对象 | 统计单位 | 示例 |
| --- | --- | --- |
| Observation | 一次计划测试的结果 | 问题变体、引擎、模式、时间、回答 |
| Claim instance | 某次回答中的原子事实主张 | 产品型号与适用条件明确的续航陈述 |
| Citation link | 某引用与某主张之间的关联 | 引用页面是否支持该续航陈述 |
| Expected claim | 某问题应答的已核验事实 | 根据问题、版本、市场预先定义 |
| Source group | 可追溯的原始信息来源组 | 同一原稿及转载归为一组 |

同一次回答重复陈述同一事实时，在预定的去重规则下只记一个事实实例；不同回答中的同一事实仍分别统计。引用关联不是 URL 数量：一个页面可能支持多条主张，一条主张也可能需要多个来源联合支持。

有效回答包括正常回答、明确无结果和拒答；超时、系统故障、未执行分别记录。对不能观测引用的模式，不把不可测记成零引用。所有比率必须记录分子、分母、适用集合和缺失原因；分母为零时记为 N/A。还应报告计划运行数、完成数及故障率，防止选择性删除不利样本。

## 3. 六维评估框架

| 维度 | 核心问题 | 指标示例 |
| --- | --- | --- |
| Visibility | 目标实体是否出现、以何种角色出现？ | MR、加权可见性、明确推荐率 |
| Accuracy | 事实表述是否正确？ | FA、不可判定率、严重错误数 |
| Citation | 展示的引用是否支持对应事实？ | 引用展示率、CSR、ECC |
| Coverage | 用户需求及应答事实覆盖如何？ | CR、Query Coverage |
| Stability | 在相同或变化条件下表现如何？ | 重复运行分布、变体差异、时间漂移 |
| Freshness | 事实和回答是否符合当前有效版本？ | 逾期复核率、旧事实回答率 |

这些维度之间存在联系，但不能相互替代。业务访问、线索与转化应另列结果层，不作为答案质量的替代指标。

## 4. Visibility：区分提及、描述与推荐

设有效回答数为 $N$，$m_i$ 表示回答 $i$ 是否明确提及目标实体（是为 1，否则为 0）。

$$
MR=\frac{\sum_{i=1}^{N}m_i}{N}
$$

例如 200 次有效回答中有 126 次提及，MR 为 63%。实体识别应结合别名、归属、上下文及消歧规则，不能仅做字符串搜索。对品牌指名问题与非品牌发现问题，应分别报告 MR。

若需衡量出现方式，可预先建立有序编码：0 为未提及，1 为列表或顺带提及，2 为有实质描述。描述是否正确由 Accuracy 评价；推荐角色另设独立标签（明确推荐、附条件推荐、中性比较、不推荐、无法判断），仅在适合推荐的 Query 子集上测量明确推荐率。不得将负面曝光或指名问题中的机械复述解释成推荐。明确推荐率以适合推荐的有效回答中明确推荐目标实体的数量除以该子集的全部有效回答数；附条件推荐及无法判断应单独报告。

将等级映射为预先规定的 $w_i\in[0,1]$，可计算加权可见性：

$$
WV=\frac{1}{N}\sum_{i=1}^{N}w_i
$$

例如三级权重为 0、0.5、1。这是企业自定义观测编码，不是论文 [1] 的原始可见性函数，更不是引擎排名因子。权重应在采样前冻结，不能事后选择最有利的方案。

## 5. Accuracy：事实核验与不可判定性

事实核验需要把答案拆成可验证的原子主张，与观测时间对应的已核验 Claim 版本及 Evidence 进行比较。不得将企业自述直接视为独立事实，也不能把所有未收录于知识库的主张判为错误。

| 判定 | 含义 | 归类 |
| --- | --- | --- |
| Correct | 主体、属性、值和必要限定均正确 | T |
| Incorrect | 有充分证据反驳，含错误主体或关键条件 | F |
| Outdated | 旧事实被误作当前事实 | F（另加时效标签） |
| Unsupported | 当前核验资料不足以判定 | U |
| Ambiguous | 表述或实体无法可靠消歧 | U |

正确引用历史信息并注明时间不属于 Outdated。若资料本身冲突，应保留 U 并发起复核。无目标实体事实的回答不会自动获得 100% 准确率。

以 $T,F,U$ 分别表示正确、错误和不可判定的事实实例数，与第一篇保持一致：

$$
FA=\frac{T}{T+F},\qquad UR=\frac{U}{T+F+U}
$$

同时报告判定覆盖率 $(T+F)/(T+F+U)$。例如 7 条正确、1 条错误、2 条无法判断，FA 为 87.5%，UR 为 20%，而非声称 87.5% 的全部事实已获验证。若需保守地观察所有事实中的已核验正确比例，可另报 $T/(T+F+U)=70\%$。这些比率必须并列解释。

对于错误资质、重大安全错误等高影响主张，还应记录严重度和原始证据。严重错误不应被大量低风险正确事实稀释。

## 6. Citation：从来源展示到引用支持

Liu 等对四个生成式搜索系统的历史评估发现，51.5% 的生成句子获得完整引用支持，74.5% 的引用支持其对应句子 [2]。这是该研究样本中的引用可验证性结果，不是当前所有系统的事实准确率。ALCE 基准同样将正确性与引用质量分别评价 [3]。

### 6.1 引用展示与目标来源

设 $N_c$ 为引用功能可观测的有效回答数，$n_c$ 为其中显示至少一条引用的回答数，$n_d$ 为其中引用至少一个预定义目标来源的回答数：

$$
CIR=\frac{n_c}{N_c},\qquad TSR=\frac{n_d}{N_c}
$$

目标来源集合、域名规范化、重定向和转载处理应事先明确。CIR 反映引用展示；TSR 反映目标来源出现，不证明平台实际检索了全部页面，也不证明模型采用了企业指定的事实。

### 6.2 引用支持率与答案层证据覆盖率

按第一篇的定义，将可观察的引用—主张关联标记为充分支持 $S$、不充分支持 $B$（含部分支持、反驳或无关）及不可判定 $U_c$：

$$
CSR=\frac{S}{S+B},\qquad CUR=\frac{U_c}{S+B+U_c}
$$

CSR 是本文的 Citation Support Rate，与 citation precision 的研究思想相关，但统计单位和规则不必与论文完全相同。多条来源分别提供部分证据时，单条关联可能不充分，但联合证据可能支持完整主张。

令 $C_a$ 表示引用可观测回答中按规则应有证据支持的事实实例数，$C_s$ 表示其中得到展示引用充分支持（可联合支持）的数量：

$$
ECC=\frac{C_s}{C_a}
$$

无引用的应证事实计入分母；不可访问的引用不能视为已证实支持，仍应报告待核验数量。ECC 是已确认的展示证据覆盖率，而非对隐藏来源的判断。引用支持不保证客观真实性，应独立核验来源质量与时效。

当 CSR 与 ECC 均可测时，可选用调和平均作为内部摘要：

$$
CQ=\frac{2\,CSR\,ECC}{CSR+ECC}
$$

若两者均为零，约定 CQ 为零；任一不可测则 CQ 为 N/A。该分数不是分类任务的标准 F1，也不是文献规定的 GEO 指标。例如 CSR 为 100%、ECC 为 20% 时，CQ 约为 33.3%，低于算术平均 60%。

此外，来源权威性应按具体事实类型判断；来源多样性应按原始来源组计算，而非域名或转载数量。不能仅因来源较多而判断证据更可信。

## 7. Coverage：从事实召回到真实需求覆盖

### 7.1 答案层核心事实召回

设 $G_i$ 为观测 $i$ 的预定义应答事实集合，$H_i$ 为答案中准确表达的事实集合。沿用第一篇的微平均：

$$
CR=\frac{\sum_i|G_i\cap H_i|}{\sum_i|G_i|}
$$

例如五条应答事实中正确表达三条，CR 为 60%。错误表达和仅出现关键词不计为召回。集合必须与用户问题、产品版本及市场相符，不能要求每次回答都展示所有品牌卖点；对无预期事实的问题应记为不适用。CR 是答案层的事实覆盖，不是检索 Recall@k。

微平均偏重应答事实较多的问题；同时可报告按核心 Query 或 Intent 等权的宏平均，以避免少数复杂问题支配结果。

### 7.2 Query Coverage 与意图覆盖

Query 数量并不等于覆盖率。先根据真实用户需求确定核心问题集合 $Q$，并明确覆盖标准（例如可提供合规、完整、有效的事实与证据；确需澄清的问题有合理处理路径）。令 $a_q$ 表示是否达到该标准，$v_q$ 为预先定义的需求权重：

$$
QC=\frac{\sum_{q\in Q}v_q a_q}{\sum_{q\in Q}v_q}
$$

等权时，覆盖 10 个核心问题中的 8 个即为 80%。若统计 Intent Coverage，需另定义意图集合、聚合门槛及权重，不把意图数量与 Query 数量混用。

Query Set 可由搜索分析、站内搜索、客服、销售咨询、用户研究和公开问答共同构成；AI 辅助扩展应经人工验证。区分品牌指名、非品牌发现、比较、价格、风险、使用及售后等意图；变体应保持意图、主体范围和限制条件一致。“A 品牌靠谱吗”与“A、B 哪个靠谱”不是同一意图的简单改写，应按独立问题管理。

## 8. Stability：分布、重复测量与不确定性

对固定核心问题、变体、引擎、模式和时间窗口的组合，重复运行 $r$ 次，估计提及概率 $\hat p=\sum_j m_j/r$。二元变量的经验离散程度可表示为：

$$
\sigma_m=\sqrt{\hat p(1-\hat p)}
$$

当 10 次运行中有 7 次提及时，$\hat p=0.7$，$\sigma_m\approx0.458$。它描述单次观测的波动，而不是均值的标准误。始终不出现与始终出现的离散程度均为零；低波动不能被解释成高质量。对于固定组合的多次运行，报告提及率、事实准确率、样本数及不确定性，必要时另测重复回答间的实体或事实集合相似度。

例如相同 Query 的两次回答中，去重后的目标事实集合分别为 $A$ 和 $B$，可用 Jaccard 相似度描述一致性：

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

两者均为空时记为 N/A，并另记空答案比例。这里的一致性不保证事实正确。

对 $K$ 个固定时间窗口中的同口径指标 $p_t$，报告均值及样本标准差：

$$
\bar p=\frac{1}{K}\sum_{t=1}^{K}p_t,\qquad s_t=\sqrt{\frac{\sum_{t=1}^{K}(p_t-\bar p)^2}{K-1}}
$$

当 $K<2$ 时标准差不可测。窗口均值采用等权仅是示例，应预先规定按时间还是按有效样本加权。变异系数 $CV=s_t/\bar p$ 仅在均值明显大于零且比例尺度适用时辅助使用；有界比例更宜同时报告百分点标准差、极差及时间序列。窗口样本量不同会导致抽样噪声不同，不能将所有波动归因于平台更新。

### 8.1 区间估计与相关性

独立同分布的伯努利观测下，可使用 Wilson 置信区间 [9]。令 $z=1.96$ 对应近似 95% 置信水平，则：

$$
\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}
$$

例如 126/200 的独立观测下，区间约为 56.1%–69.4%。但实际 GEO 的问题变体、重复运行及同一引擎的时间窗口通常相关，不能直接把全部记录当作独立样本。若目标是推断核心 Query 总体，可按核心 Query 或干预分配单位进行聚类重采样，保留该聚类内各变体、引擎和配对时间记录；也可采用与设计匹配的分层模型。若样本不是概率抽样，区间仅反映所假定的采样过程，不代表整个真实用户群体。

## 9. Freshness：将数字事实债务转化为指标

必须区分事实的有效期与复核期限。复核逾期不一定证明事实已错误，历史事实在其适用时间范围内也并不失效。

设 $D$ 是纳入监控且设有复核期限的在用 Claim 版本数，$O$ 是其中已超过期限而尚未完成复核的数量；设 $N_f$ 为包含可判定时效性事实的回答数，$n_o$ 为其中至少出现一个被误作当前信息的旧事实的回答数：

$$
OR=\frac{O}{D},\qquad OAR=\frac{n_o}{N_f}
$$

例如 1000 条设有复核期限的在用记录中有 70 条逾期未复核，逾期复核率为 7%；200 条可判定时效性的回答中 18 条含旧事实，OAR 为 9%。另报未设置复核期限的在用事实数量，以及时效性无法判定的回答数量。不能将 93% 的按期复核率直接称为 93% 的事实真实性。

对于价格、库存、资质、产品版本等动态事实，应保存生效时间、适用市场、观测时间和证据时间；采用观测时有效的事实基准判断历史回答，并将受控内容修订时长与外部答案恢复时长分开记录。

## 10. 评估治理：Hard Gate 与可选综合评分

六维面板优先于单一 GEO Score。若管理需要综合评分，应在相同适用范围内定义归一化后的质量量 $x_k\in[0,1]$（越大越好）及非负权重 $\alpha_k$：

$$
CS=\sum_{k=1}^{K}\alpha_k x_k,\qquad \sum_{k=1}^{K}\alpha_k=1
$$

例如在风险门槛通过后，仅将 MR、CR、CQ 按 0.3、0.4、0.3 加权；取 0.6、0.8、0.5 得 0.65。这只是内部管理示例，不是通用 GEO 分数。稳定性不得以低方差直接换算为高质量；时效性负向指标若纳入评分须明确反向变换。缺失维度不能悄悄置零或重新分配权重，综合结果应记为 N/A 或采用预先公布、可比较的子面板。报告权重敏感性及各分项。

乘法也不是天然更合理：不同指标可能相关，且分母不同。相乘若要解释成联合成功概率，必须满足适当的条件概率定义；否则只能是人为规定的惩罚函数。更稳妥的是将重大风险设置为不可补偿的门槛。

```mermaid
flowchart TD
    A[有效观测与证据] --> B{关键风险是否完成核验}
    B -->|否| C[待复核]
    B -->|是| D{是否存在重大错误或违规}
    D -->|是| E[风险处置与纠错]
    D -->|否| F{是否达到预设最低质量要求}
    F -->|否| E
    F -->|是| G[报告六维指标及可选评分]
```

*图 2. 风险门槛优先的评价逻辑。*

门槛可包含重大错误、关键证据缺失、最低准确率、不可判定率上限及最低有效样本数。门槛应在观测前结合行业风险、法规、样本量与组织责任确定；例如 FA 不低于 95% 只是可配置示例，非标准要求。观察到零起重大错误不证明真实风险为零。中国团体标准 T/CAPT 026—2026 可作为可信传播和信息生态治理的背景参考 [8]，不作为上述公式或阈值的来源。

## 11. 可复现的观测协议与人工校准

### 11.1 采样设计

设 $Q,V,E,R,T$ 分别表示核心问题数、每题总表达数（含原问法）、引擎及模式组合数、每组合重复次数和时间窗口数。在平衡全交叉设计中：

$$
N_{plan}=Q\times V\times E\times R\times T
$$

100 个问题、每题 3 种表达、5 个引擎及模式组合、3 次重复、4 个窗口，计划运行数为 18,000。它不是有效样本数或统计独立样本量，也不是推荐的固定规模。非平衡设计需对各组合计划运行数求和。

| 协议字段 | 记录要求 |
| --- | --- |
| Query 与 variant | 稳定编号、文本、意图、需求来源、市场、语言 |
| Engine 与 mode | 产品/接口、公开可见模型版本、搜索开关；未知记未知 |
| Session | 新会话、账号环境、上下文、个性化设置、地区；不可控制项注明 |
| Run | observation_id、重复编号、时间戳、调度批次、执行状态 |
| Gold | 对应 Claim 与 Evidence 版本、适用条件、应答事实集合 |
| Annotation | 标注规则版本、评估器版本、审核状态、引用证据定位 |

固定测试集应在干预前建立，同时保留未参与优化的验证问题，防止对固定提示词过拟合。各引擎在尽可能接近的时间窗口内按随机或平衡顺序测试，按引擎及模式分层报告，避免把 API 与消费者界面默认视为同一能力。测试只在许可的访问条件、速率和授权范围内执行。

### 11.2 LLM-as-a-Judge 与人工验证

ARES 在 RAG 评估中考察上下文相关性、答案忠实度和答案相关性，并通过人工标注与 prediction-powered inference（PPI）结合控制自动评价误差 [4]。但外部 GEO 通常看不到完整检索上下文，不能直接计算真实的检索相关性或对隐藏上下文的忠实度；可以评估展示引用及答案事实，并明确其观察边界。

```mermaid
flowchart TD
    A[原始回答与引用] --> B[自动实体及主张抽取]
    B --> C[规则校验与证据匹配]
    C --> D[模型辅助语义判断]
    D --> E[分层人工抽检]
    D --> F[高风险主张逐条复核]
    E --> G[分歧仲裁与误差评估]
    F --> G
    G --> H[冻结标注与计算指标]
```

*图 3. 半自动评估流程。*

抽检应涵盖引擎、意图、风险等级与自动判定类别，而非只审查模型认为可疑的回答；如采用不等概率抽样，估计总体误差时需使用相应权重。对关键主张进行人工复核，预先制定抽检规模和仲裁规则，不将固定 10% 当作通用充分条件。可报告人工双标一致性、分类混淆矩阵、自动标注偏差，以及相对于人工基准的准确性。自动抽取也可能漏掉主张，需抽检原始回答而不是只核对已抽取条目。PPI 是专门的统计估计方法，不能因使用了人工抽检就宣称已经实现 PPI。

## 12. Baseline、对照与因果边界

对同口径指标 $p_0,p_1$，报告绝对差与相对变化：

$$
\Delta=p_1-p_0,\qquad R_{change}=\frac{p_1-p_0}{p_0}\quad(p_0>0)
$$

例如提及率从 40% 到 50%，增加 10 个百分点，相对变化为 25%。若指标是自定义评分，则只能报告评分变化，不能称作 AI 推荐率提升。基线为零时相对变化记为 N/A。

若希望估计内容优化的增量，优先考虑可行的随机分组干预；在不能随机化时，可在事前选择可比的对照组并进行多期观察。两组两期差分中的差分（DiD）为：

$$
\widehat{\tau}_{DID}=(p_{T,post}-p_{T,pre})-(p_{C,post}-p_{C,pre})
$$

| 合成示例 | 干预前 | 干预后 | 变化 |
| --- | ---: | ---: | ---: |
| 优化组 | 40% | 60% | +20 pp |
| 对照组 | 42% | 50% | +8 pp |

DiD 点估计为 +12 个百分点。这只是相对变化差；只有在无干预时两组具有平行趋势、不存在实质性溢出或预期效应、样本构成稳定、无差异性同期冲击等识别条件可信时，才可作因果解释 [7]。干预前趋势相似不是充分证明。网站整体更新、搜索索引变化和共享内容均可能造成对照污染；应按可能互相影响的页面、实体或意图组设计干预单位，记录新闻事件和模型变化，并以分配单位估计不确定性。若条件不能满足，应报告关联性改善而非因果增量。

## 13. 从指标引擎到诊断系统

建议将监测系统拆成任务调度、观测采集、标注验证、指标计算与诊断四层：

```mermaid
flowchart LR
    A[Query Repository] --> B[Scheduler]
    B --> C[Multi-engine Runner]
    C --> D[Raw Response Store]
    D --> E[Claim and Citation Annotation]
    E --> F[Fact Validation]
    F --> G[Metric Engine]
    G --> H[Dashboard and Risk Alerts]
    H --> I[Human Review]
    I --> J[Correction Queue]
```

*图 4. 监测系统参考流水线。*

数据层建议独立保存 Observation、Claim Annotation、Citation Link 与 Gold Snapshot，以避免将一对多记录拼接后重复计算分母。以下为虚构的观测元数据；模型与答案均为示意，无真实服务调用。

```json
{
  "observation_id": "OBS-001",
  "query_id": "Q-001",
  "variant_id": "V-02",
  "engine": "ENGINE-A",
  "mode": "search",
  "model_version": null,
  "observed_at": "2026-10-01T09:00:00Z",
  "locale": "zh-CN",
  "run_id": 1,
  "session_context": "new_session",
  "run_status": "completed",
  "citation_observable": true,
  "gold_version": "G-01",
  "annotation_version": "A-01"
}
```

监测面板还应保留实体识别错误、知识库证据链完整率、意图覆盖、风险事件及纠错时长等诊断指标。业务引荐访问、线索和转化另行统计，并明确归因口径；MR 上升不等于营收增长。

异常诊断应区分已观察到的症状与推测的原因：

| 症状 | 优先检查 | 不可直接推断 |
| --- | --- | --- |
| 品牌未提及 | 问题相关性、实体匹配、公开内容可访问性 | 未被检索 |
| 品牌被错误描述 | 事实基准、实体歧义、来源冲突、限定条件 | 某篇文章必然是错误来源 |
| 正确但无目标引用 | 引用功能、来源展示、内容与证据匹配 | 指定页面未被模型采用 |
| 有引用却不支持结论 | 引用定位、版本、单条或联合证据 | 已知模型内部生成过程 |
| 旧信息反复出现 | 版本、失效内容、转载与可核查缓存 | 修订后必然立即恢复 |

自建 RAG 可利用授权的检索日志逐层排查；外部引擎的内部路径通常不可完全观察。保留原始证据及替代解释，避免把推测当成根因。数据存储应遵守授权、隐私及访问控制要求；对外发布只使用获准的脱敏样本。

## 14. 可运行的合成计算示例

以下 Python 3 代码只使用标准库，覆盖核心比例、缺失处理、引用摘要、Wilson 区间与 DiD。数据完全虚构，未执行商业平台采样。示例为聚合计数计算，正式实现应由逐条观测与标注生成这些计数。

```python
from math import sqrt, isclose


def ratio(a, b):
    if not 0 <= a <= b:
        raise ValueError("invalid counts")
    return a / b if b else None


def citation_summary(csr, ecc):
    if csr is None or ecc is None:
        return None
    return 2 * csr * ecc / (csr + ecc) if csr + ecc else 0.0


def wilson(k, n, z=1.96):
    p = ratio(k, n)
    if p is None:
        return None
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def did(t_pre, t_post, c_pre, c_post):
    return (t_post - t_pre) - (c_post - c_pre)


mr = ratio(126, 200)
fa = ratio(7, 7 + 1)
ur = ratio(2, 7 + 1 + 2)
csr = ratio(16, 20)
cur = ratio(2, 22)
ecc = ratio(6, 10)
cq = citation_summary(csr, ecc)
cr = ratio(3, 5)
qc = ratio(8, 10)
orate = ratio(70, 1000)
oar = ratio(18, 200)
ci = wilson(126, 200)
change = did(0.40, 0.60, 0.42, 0.50)

assert isclose(mr, 0.63)
assert isclose(fa, 0.875) and isclose(ur, 0.2)
assert isclose(csr, 0.8) and isclose(cur, 2 / 22)
assert isclose(ecc, 0.6) and isclose(cq, 24 / 35)
assert isclose(cr, 0.6) and isclose(qc, 0.8)
assert isclose(orate, 0.07) and isclose(oar, 0.09)
assert 0.56 < ci[0] < 0.57 and 0.69 < ci[1] < 0.70
assert isclose(change, 0.12)
assert ratio(0, 0) is None and wilson(0, 0) is None
assert citation_summary(None, 0.6) is None
assert citation_summary(0, 0) == 0

for name in ("mr", "fa", "ur", "csr", "cur", "ecc", "cq",
             "cr", "qc", "orate", "oar", "ci", "change"):
    print(name, globals()[name])
```

| 指标 | 合成结果 |
| --- | ---: |
| MR | 63.0% |
| FA / UR | 87.5% / 20.0% |
| CSR / CUR | 80.0% / 9.1% |
| ECC / CQ | 60.0% / 68.6% |
| CR / QC | 60.0% / 80.0% |
| OR / OAR | 7.0% / 9.0% |
| Wilson 区间（仅独立观测假设） | 56.1%–69.4% |
| DiD 点估计 | +12 pp |

不同示例的分母属于各自统计对象；这些计数不是同一批完整逐条数据，不能据此推导跨指标相关性。代码中的区间仅演示独立观测场景，不能替代聚类设计下的区间估计。

## 15. 局限与结论：Trustworthy Visibility

企业信息从原始事实、公开内容、检索与上下文选择到最终答案，可能在不同阶段发生遗漏、错误归属和语义变化。可以将其理解为信息传递中的损耗，但不能在缺少检索日志和条件概率估计时，将知识质量、检索概率与回答质量直接相乘并宣称得到可测量的整体传输效率。

本文的六维框架是一套公开的工程参考设计，尚未报告真实客户实验、跨平台对照结果或标注可靠性实测。模型不可观察性、样本代表性、事实基准缺失、评估器偏差及外部变化均限制结论的外推。测量结果也不直接等于商业增长；访问、线索和转化需要独立的归因与增量评价。

**Trustworthy Visibility（可信可见性）** 是本文对企业 GEO 评价目标的概括：不仅要知道目标实体是否出现，还要知道答案是否正确、证据是否支持、用户需要的事实是否完整、结果是否稳定且符合当前有效信息。这是分析性术语，不宣称为标准化指标或首次提出的概念。

第一篇讨论企业如何建立可维护的事实与证据基础设施；本文则将这些资产连接到观测、核验、指标、诊断和纠错。企业真正需要的是可以复算、解释、比较和修订的测量系统，而非一张截图或无法追溯的综合排名。

## 参考文献

[1] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. (2024). GEO: Generative Engine Optimization. *KDD 2024*, 5–16. [DOI](https://doi.org/10.1145/3637528.3671900) · [arXiv](https://arxiv.org/abs/2311.09735)

[2] Liu, N. F., Zhang, T., & Liang, P. (2023). Evaluating Verifiability in Generative Search Engines. *Findings of EMNLP 2023*, 7001–7025. [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.467/)

[3] Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling Large Language Models to Generate Text with Citations. *EMNLP 2023*. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.398/)

[4] Saad-Falcon, J., Khattab, O., Potts, C., & Zaharia, M. (2024). ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems. *NAACL 2024*, 338–354. [ACL Anthology](https://aclanthology.org/2024.naacl-long.20/)

[5] Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't Measure Once: Measuring Visibility in AI Search (GEO). *arXiv preprint*（预印本）. [arXiv:2604.07585](https://arxiv.org/abs/2604.07585)

[6] Martinez, O. (2026). Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026). *arXiv preprint*（预印本）. [arXiv:2607.14035](https://arxiv.org/abs/2607.14035)

[7] World Bank DIME Analytics. Development Research in Practice: The DIME Analytics Data Handbook, Research Design for Impact Evaluation. [Methodological guidance](https://worldbank.github.io/dime-data-handbook/design.html)

[8] 中国新闻技术工作者联合会. (2026). 生成式引擎优化（GEO）可信信息传播与信息生态治理规范. T/CAPT 026—2026. [全国团体标准信息平台登记页](https://www.ttbz.org.cn/standardDetail.html?id=8617629717344255b65b44426dc77ce8)

[9] NIST/SEMATECH. e-Handbook of Statistical Methods, Confidence Intervals for Proportions. [Methodological guidance](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

---

版权：© 2026 秋鲸 Quinn。第三方资料权利归各自权利人所有；本文不另行授予超出仓库适用许可的权利。
