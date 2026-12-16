# 秋鲸研究文库 | Qiujing Research

**Generative AI · GEO · AEO · Agentic Commerce · Intelligent Business · Intelligent Living**

面向未来智能生活与智能商业生态的生成式 AI、智能体与品牌智能增长研究

## About | 关于文库

秋鲸研究文库由秋鲸（Quinn）持续维护，收录个人原创研究文章、技术机制分析、产业观察、专题研究报告及公开研究框架与实验设计索引，关注人工智能如何重构信息发现、品牌认知、商业决策、交易体系及软硬件生态。

Qiujing Research is a public research collection maintained by Quinn. It brings together original research articles, technical analyses, industry observations, research reports, and indexes of published research frameworks and experimental designs on how AI reshapes information discovery, brand perception, commercial decisions, transactions, and software–hardware ecosystems.

研究方向同时关注可运行研究代码、实证验证、学术复现、开放研究资产与可信治理。研究脚本与独立软件、实验方案与已完成实验、模拟与真实数据分别标注。索引仅列已实际发布的成果及其验证状态。

The research also emphasizes runnable research code, empirical validation, replication, open research assets and trustworthy governance. Research scripts are distinguished from standalone software, proposed protocols from completed experiments, and synthetic data from real data. Indexes list only actually published assets and their validation status.

## Publications | 研究文章索引

已发表研究按核心研究对象归类，提供中文与英文版本。

Published research is organized by its primary research question and available in Chinese and English.

| 研究方向 / Research Area | 研究内容 / Focus |
| :--- | :--- |
| [GEO / 生成式引擎优化](GEO/README.md) | 信息检索、知识工程、信源引用、实体治理、多模态检索及评估 / Retrieval, knowledge engineering, citations, entity governance, multimodal retrieval and evaluation |
| [AEO / 智能体生态优化](AEO/README.md) | 个人智能体、长期记忆、连接器、能力调用与企业生态适配 / Personal agents, memory, connectors, capability invocation and enterprise adaptation |
| [Agentic Commerce / AI 购物与智能体商业](Agentic-Commerce/README.md) | 商品发现、商业推荐、交易承接与增量评价 / Product discovery, commercial recommendations, commerce enablement and incrementality |
| [Intelligent Business / 智能商业与产业战略](Intelligent-Business/README.md) | 产业结构、商业权力配置、企业经营与服务网络 / Industry structure, allocation of commercial power, business operations and service networks |

### Research Series | 研究系列

| 系列 / Series | 研究范围 / Focus |
| --- | --- |
| [企业 GEO 工程化实践 / Enterprise GEO Engineering Practice](GEO/engineering-practice/README.md) | 知识、事实、证据、实体与评价 / Knowledge, claims, evidence, entities and evaluation |
| [生成式 AI 检索与推荐机制 / Generative AI Retrieval & Recommendation](GEO/retrieval-and-recommendation/README.md) | 检索、引用、推荐与多模态 / Retrieval, citations, recommendations and multimodality |
| [企业 GEO 落地执行 / Enterprise GEO Execution](GEO/enterprise-execution/README.md) | 基线诊断、技术可达性与实施 / Baseline diagnosis, technical accessibility and implementation |
| [智能体生态优化 / AEO](AEO/README.md) | 个人智能体、长期记忆与任务可服务性 / Personal agents, memory and task serviceability |
| [AI 购物与智能体商业 / Agentic Commerce](Agentic-Commerce/README.md) | 商品发现、交易承接与归因 / Product discovery, commerce enablement and attribution |
| [智能商业与产业战略 / Intelligent Business and Industry Strategy](Intelligent-Business/README.md) | 商业控制点、产业竞争及企业战略 / Commercial control points, industry competition and enterprise strategy |

## Research Assets | 研究资产

| 研究资产 / Asset | 内容 / Scope |
| :--- | :--- |
| [Frameworks / 研究框架](Frameworks/README.md) | 已公开研究模型、工程参考架构及其验证状态 / Published research models, engineering reference architectures and validation status |
| [Experiments / 实验研究](Experiments/README.md) | 已公开实验设计、观察与模拟算例索引 / Index of published protocols, observations and synthetic examples |

研究资产通过链接指向原始文章，避免重复版本。实验设计与模拟算例不等同于实证研究结果。

Research assets link to their source articles to avoid duplicate versions. Experimental designs and simulations are not empirical findings.

### Research Code | 研究代码

- [Claim Matrix Python 验证程序 / Python validator](GEO/engineering-practice/05/validate_claim_matrix.py) · [合成数据 / Synthetic fixture](GEO/engineering-practice/05/claim-matrix.synthetic.json) · [研究原文 / Study](GEO/engineering-practice/05/brand-story-to-claim-matrix.md)
- [GEO 研究数据契约与复算校验器 / GEO research data contract and recomputation validator](GEO/engineering-practice/06/repro/README.md) · [研究原文 / Study](GEO/engineering-practice/06/research-data-contract.md) · [English](GEO/engineering-practice/06/research-data-contract.en.md) — 合成参考实现，非真实数据集或独立软件 / Synthetic reference implementation, not an empirical dataset or standalone software.

上述文件为研究配套验证资产，不是独立发行的软件包，也不能证明真实业务效果。使用权限见著作权声明。

These files accompany a research study; they are not a standalone software distribution and do not demonstrate real business outcomes. See the copyright notice for usage rights.

## Open-source Software | 开源软件

| Software / 软件 | Release / 版本 | Scope / 功能 |
| --- | --- | --- |
| [Claim Matrix](https://github.com/QiujingQuinn/claim-matrix) | [v0.1.0](https://github.com/QiujingQuinn/claim-matrix/releases/tag/v0.1.0) · 2026-12-10 | 本地主张与证据治理、发布规则预检、版本与依赖查询 / Local claim and evidence governance, publication-rule checks, versioning and dependency queries |

独立软件承接[企业 GEO 工程化实践（五）](GEO/engineering-practice/05/brand-story-to-claim-matrix.md)，软件许可与研究文库著作权声明分别适用。正式支持范围及验证结果以对应 Release 为准；合成测试不证明真实业务效果或 GEO 增量。

The standalone software builds on [Enterprise GEO Engineering Practice (V)](GEO/engineering-practice/05/brand-story-to-claim-matrix.en.md). Software licensing is separate from the research collection's copyright terms. See the versioned release for verified environments and limitations; synthetic tests do not establish real-world outcomes or GEO uplift.

## Research Areas | 研究领域

| 研究领域 | Research Area |
| :--- | :--- |
| 生成式引擎优化与企业 GEO 工程化、落地应用 | Generative Engine Optimization (GEO), engineering and implementation |
| 智能体生态优化、个人智能体与长期记忆 | Agent Ecosystem Optimization (AEO), personal agents and long-term memory |
| AI 购物与智能体商业 | AI shopping and Agentic Commerce |
| 品牌战略与智能增长 | Brand Strategy and Intelligent Growth |
| 智能商业与产业战略：产业结构、企业经营与服务网络 | Intelligent Business and Industry Strategy: industry structure, business operations and service networks |
| 智能生活与软硬件生态：用户需求、设备生态与跨设备任务 | Intelligent Living and Software–Hardware Ecosystems: user needs, device ecosystems and cross-device tasks |
| 全球 AI 产业与平台生态 | Global AI Industry and Ecosystems |

智能商业与产业战略系列索引已启用；智能生活与软硬件生态系列索引将在首篇成果正式发表后启用。

The Intelligent Business and Industry Strategy series index is active; the Intelligent Living and Software–Hardware Ecosystems series index will be activated when its first study is published.

**术语说明 / Terminology Note**

AEO 在本文库中指 Agent Ecosystem Optimization（智能体生态优化），是研究工作定义，区别于 Answer Engine Optimization（答案引擎优化），不将其视为既定行业标准。

AEO is used in this collection as a research working definition for Agent Ecosystem Optimization, distinct from Answer Engine Optimization, rather than an established industry standard.

## Research Principles | 研究原则

工程与实证研究重视前置依赖、实际测试、可复算和验证；产业前沿与战略研究以独立研究问题、原始证据及反例分析为基础。桌面研究不必强制实验，但不得将推论、预测或第三方观察描述为作者实测。

Engineering and empirical research emphasizes prerequisites, actual testing, recomputation and validation. Frontier and strategic research is guided by independent research questions, primary evidence and counterexamples. Desk research need not include experiments, but inferences, forecasts and third-party observations must not be presented as the author's own tests.

- 区分公开事实、实验观察、研究假设与作者观点。 / Distinguish public facts, experimental observations, research hypotheses, and author interpretations.
- 区分正式上线、测试阶段与尚未验证的平台能力。 / Distinguish launched, experimental, and unverified platform capabilities.
- 注重研究资料与参考文献的可追溯性。 / Emphasize traceability of evidence and references.
- 明确研究结论的适用条件与局限性。 / State the conditions and limitations of research findings.

- 保留失败、零结果与负结果，分别报告同数据复算、按协议重做及独立重复验证。 / Retain failures, zero and negative results; report recomputation, rerunning a protocol and independent replication separately.
- 尊重事实真实性、来源独立性、用户授权与数据权益；不以虚假内容操纵推荐。 / Respect factual integrity, source independence, user consent and data rights; do not manipulate recommendations through false content.

## Research Governance & Contributions | 研究治理与参与

- [术语表 / Glossary](GLOSSARY.md)
- [研究伦理 / Research Ethics](RESEARCH_ETHICS.md)
- [贡献、复现与纠错指南 / Contributing, replication and corrections](CONTRIBUTING.md)

欢迎有证据的纠错、方法讨论、合法复现及真实代码问题报告。 / Evidence-based corrections, methodological discussion, lawful replication and genuine code issue reports are welcome.

## Citation | 研究引用

引用具体研究文章时，请注明作者、文章标题、发布日期（如已核实）及原文链接。

When citing an individual article, include the author, article title, publication date (where verified), and original URL.

**作者 / Author:** 秋鲸 Quinn

[Citation metadata | 文库引用元数据](CITATION.cff)

此文件用于引用整个文库，而非替代具体文章的引用信息。

This metadata describes the research collection, not the citation information of each individual article.

引用特定代码、数据或实验时，应注明对应文件及可核实的提交或版本；如无独立版本或 DOI，不应虚构。 / When citing specific code, data or experiments, identify the relevant files and verifiable commit or version. Do not invent versions or DOIs.

## Author | 作者

秋鲸 Quinn — 人工智能研究者：智能商业与智能生活 / AI researcher focusing on intelligent business and intelligent living.

[GitHub](https://github.com/QiujingQuinn) · [CSDN](https://blog.csdn.net/2601_96291720)

## Copyright | 著作权

Copyright © 2026 秋鲸 Quinn. All Rights Reserved.

公开访问不等于授予开放许可。具体使用条件及法定例外见完整著作权声明。

Public access does not grant an open license. See the full copyright notice for usage conditions and legal exceptions.

[著作权声明 | Copyright Notice](COPYRIGHT.md)
