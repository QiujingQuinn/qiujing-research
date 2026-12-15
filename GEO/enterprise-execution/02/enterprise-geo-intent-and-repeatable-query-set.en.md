# Enterprise GEO Execution: Real-World User Intent Identification and Repeatable Query Set Construction

[简体中文](enterprise-geo-intent-and-repeatable-query-set.md) · **English**

**Author:** 秋鲸 Quinn

## Abstract

The measurement quality of enterprise Generative Engine Optimization (GEO) depends first on whether research questions correspond to actual user needs and whether each question has explicit, stable factual and evaluation conditions. This article combines enterprise inquiry data with fixed-version enterprise documentation to examine the construction of measurement tasks and factual reference sets from real user expressions, business categories, and intent identification. The data include 60 manually selected authentic user utterances from a one-month window and 18,171 aggregated inquiry occurrences in 20 selected business categories. Operational rules defined by the researcher yield 13 primary intent classes, 40 measurement task types, and 46 task-shape groups. All 1,770 unordered record pairs are screened by rules, and a three-wave coverage schedule of 20 records per wave is constructed. In a separate document-case track, 4 fixed enterprise documents support the construction of 22 cases with explicit reference answers and evaluation boundaries. All 59 retrospectively registered verification anchors are located in their designated sections, and all 81 controlled negative checks involving removal of an anchor or section trigger rejection. The contribution is an auditable research-preparation process connecting business frequency, measurement granularity, coverage design, and factual evidence, rather than a demonstration of platform optimization effectiveness.

**Keywords:** GEO; user intent; query set; semantic boundary; stratified coverage; factual baseline; evidence provenance

## 1. Research question: Why business inquiry categories cannot directly become a test set

Enterprises commonly organize inquiries by operational areas such as products, delivery, pricing, after-sales support, and services. Such categories facilitate routing, but they do not necessarily define suitable units for evaluating generative engines. Two logistics questions, for instance, may ask about dispatch time and delivery time respectively. Even when the answers concern the same order, the facts required for evaluation differ. Conversely, multiple expressions of one need may cause a test set to count the same capability repeatedly.

An enterprise should distinguish three questions: what the user wants to resolve, what information the enterprise must provide, and how a researcher determines whether a generated answer satisfies that need. This article addresses the following tasks:

- Extract traceable intents and measurement tasks from real expressions while preserving original utterances.
- Distinguish similar wording, shared task shapes, and genuinely interchangeable measurement inputs.
- Establish computable scheduling rules for business-category and intent coverage, separating test weights from inquiry frequencies.
- Construct fixed reference cases for questions that have documentary support, and execute checks of evidence location and data structure.

The scope is demand analysis and document-level engineering verification. The study neither infers the internal ranking mechanisms of generative engines nor estimates commercial conversion or optimization returns.

## 2. Related research and contribution

The GEO-bench benchmark introduced by Aggarwal et al. categorizes questions from multiple sources to support generative-engine research [1]. Search Arena distinguishes multiple user intents and mixed intents in search-augmented conversations [2]. Datasheets for Datasets emphasizes documenting dataset composition, collection, intended uses, and limitations [3]. These works provide foundations for benchmark design, intent annotation, and data governance, but cannot substitute for verifying the facts and evidence required by specific enterprise questions.

This work builds on the author's earlier Query Matrix [4], GEO evaluation framework [5], enterprise baseline diagnosis [6], Claim Matrix [7], and research data contract [8]. It does not introduce a universal theory of search intent or redefine GEO effectiveness metrics. Its additional contribution is to convert real enterprise inquiries into auditable measurement tasks and use document cases to verify the connection from tasks to evidence.

## 3. Research data and design

### 3.1 Three types of data units

The observation window covers one month between November and December 2026. The provider confirms that all 60 records are authentic user utterances, de-identified and selected manually for representativeness. The original inquiry counts were categorized through a combination of systems and human judgment, with each question occurrence assigned to one category only. The study covers 20 manually selected priority categories rather than all inquiries. The 18,171 figure counts question occurrences aggregated across those categories, not people or occurrences of the 60 exact expressions.

| Data object | Quantity | Research use |
| --- | ---: | --- |
| Real user expressions | 60 records | Intent and task rule analysis |
| Priority business categories | 20 categories | Business demand classification |
| Aggregated inquiry counts | 18,171 occurrences | Descriptive frequencies within selected categories |
| Fixed-version enterprise documents | 4 documents | Construction of closed-document reference questions |
| Document reference cases | 22 cases | Document-answer and evidence-location verification |

The document cases were constructed by the researcher from enterprise materials. They are not additional real user utterances and inherit no historical inquiry counts. Historical product aliases have not been mapped item by item to the specific products in the new cases. The 22 cases must therefore not be described as 22 of the 60 historical inquiries having undergone factual verification; nor can the two sets be added to produce 82 real inquiries.

### 3.2 Data processing

Original utterances, business categories, and aggregated counts are stored separately. Each expression has a stable identifier; cleaned text, intents, tasks, standardized templates, and classification versions are recorded independently. Cleaning removes only leading and trailing whitespace that does not affect meaning and never overwrites the original. Business context was supplemented by the provider. The author revised the research rules during analysis, making the design retrospective and exploratory rather than a preregistered validation experiment. Previous labels and disagreements are retained internally to avoid presenting revised classifications as an independent human-annotated ground truth.

## 4. From business demand to measurement tasks

### 4.1 Dual-layer classification and task shapes

The business layer retains the original 20 categories and counts. The measurement layer first records primary intent, then required output tasks and constraints. Expressions with multiple explicit outputs retain a multi-task structure. The following 13 classes are operational categories for this study, not an industry-standard taxonomy.

| Primary intent | Utterances | Examples of measurement tasks |
| --- | ---: | --- |
| Product use | 6 | Usage method, daily quantity |
| Efficacy verification | 3 | Applicable evidence and scope of effects |
| After-sales support | 3 | Refund eligibility, remedy |
| Fulfillment | 3 | Dispatch time, delivery time |
| Price and promotion | 6 | General discount, coupon eligibility |
| Safety and suitability | 6 | Allergy warning, co-use |
| Authenticity | 6 | Channel authorization, authenticity checks |
| Brand identity | 3 | Origin, owning entity |
| Service scope | 3 | Service offerings |
| Service access | 6 | Location lookup, visit eligibility |
| Trust and credibility | 3 | Credibility and capability information |
| Business partnership | 6 | Partnership options, requirements, benefits |
| Comparison and selection | 6 | Comparative differences, selection criteria |

The rules map the 60 records to 40 task types. Five records contain multiple explicit tasks, yielding 65 factual requirement slots in total. A task type specifies a class of required output; a factual requirement slot specifies evidence needed for a particular task in a particular record. Neither implies that 65 factual values have been obtained.

The measurement task-shape signature of a record is defined as:

$$
M(q)=(E(q),T(q),C(q))
$$

Here, $E(q)$ is the business-object alias, $T(q)$ is the normalized set of tasks, and $C(q)$ is the constraint class. Identical signatures are assigned to the same task-shape group under these rules. The 60 records yield 46 groups. Business-object aliases may not distinguish specific product versions, and constraint classes may be coarser than real conditions. Membership in the same group therefore indicates structural similarity only, not interchangeability of answers or test inputs. Group counts may change if entity, constraint, or evidence granularity increases.

### 4.2 Real examples of semantic boundaries

| Real utterance (de-identified; English translation) | Comparison utterance (de-identified; English translation) | Measurement boundary |
| --- | --- | --- |
| How long until dispatch? | How long until I receive it? | Dispatch and delivery are different temporal events |
| Are there any discounts? | Can I use a coupon? | General discounts differ from a specific discount mechanism |
| Can I take it together with A? | Can I take this together with product XX? | The provider confirmed different products are involved; compatibility conclusions cannot be shared |

These examples show that tasks may require different facts; they do not evaluate product safety or actual after-sales policies. Operational staff can place these expressions within a common demand category, while researchers still preserve distinct measurement tasks and specific objects. The English utterances are translations of the same Chinese records.

## 5. Query standardization and relationship screening

Standardized templates should preserve the original task and explicitly register slots for objects, time, or applicable conditions. For instance, “How long until I receive it?” can be standardized as “When is a specified item expected to arrive at a specified destination under specified order conditions?” The additional slots are researcher-defined conditions, not words spoken by the user. Without a definite item and delivery conditions, the template cannot directly serve as a brand-fact test input.

Enumerating all unordered record pairs among the 60 utterances gives:

$$
\frac{60\times59}{2}=1770
$$

Of these, 60 pairs are within the same business category and 1,710 cross category boundaries. The screen compares normalized text, business-object aliases, task-shape signatures, shared tasks, business categories, and primary intents in a fixed order; identical texts referring to different objects are flagged first. Each pair receives one screening result.

| Rule-based screening result | Record pairs |
| --- | ---: |
| Same task shape, conditional relationship | 17 |
| Shared task, constraints need differentiation | 15 |
| Related intent but different tasks | 90 |
| Identical text but different business objects | 1 |
| No rule overlap detected | 1,647 |
| Total | 1,770 |

This is a programmatic screen of all record combinations, not 1,770 human semantic adjudications. “No rule overlap detected” does not establish semantic unrelatedness. The rule outputs do not provide a classification accuracy estimate. When comparing real-world answers, one input should replace another only if their entities, tasks, constraints, factual baselines, and evaluation boundaries are all compatible. All original expressions are retained; shared task shapes do not justify deletion.

## 6. Stratified coverage and test weights

### 6.1 Inquiry frequency is not a test weight

Let $n_b$ denote the count for a selected business category and $N$ the sum of those counts. Define the within-selected-category share as $p_b=n_b/N$; it is undefined when $N=0$. This share does not describe overall market demand and must not be allocated to finer tasks without separate occurrence counts. One high-frequency category accounts for approximately 30% of selected counts, illustrating how directly allocating tests by inquiry frequency may concentrate measurement resources on a small number of business tasks. Whether that concentration is appropriate depends on the research objective.

If every measurement input should receive equal attention, use $w_q=1/m$, where $m$ is the number of inputs in the test set; weights are undefined for an empty set. If the objective is intent balance, establish category quotas first and then schedule tasks within each class. These two weighting approaches answer different business-demand and measurement-design questions and should not be conflated.

### 6.2 Executed coverage scheduling

A historical 48/12 split met business-object quotas and known group-isolation constraints, but the side containing 12 records covered only 3 of the 8 primary-intent classes used at the time. It was therefore unsuitable as a comprehensive evaluation set. The result is retained as an engineering counterexample and is not directly compared with the revised 13-class definition.

Using the 3 records per business category, the study shuffles each category with a fixed random seed and takes one record per category in each wave, producing three batches with no repeated record identifiers. Recalculation yields:

| Schedule | Records | Business category coverage | Primary intent coverage |
| --- | ---: | ---: | ---: |
| Wave 1 | 20 | 20/20 | 13/13 |
| Wave 2 | 20 | 20/20 | 13/13 |
| Wave 3 | 20 | 20/20 | 13/13 |
| Total (deduplicated) | 60 | 20/20 | 13/13 |

Record counts and coverage in each wave pass structural checks, and no record identifier is repeated across the full schedule. Because the current rules assign a single primary intent to each business category, selecting one record per category ensures primary-intent coverage. This verifies a design constraint, not an improvement in classification quality. This design organizes existing questions and verifies coverage; it neither supports market estimates from probability sampling nor constitutes an independent holdout. The waves contain related variants and do not individually cover all 40 tasks, so they should not be treated as three independent repeat experiments.

## 7. Document reference set: Connecting demands to facts and evaluation

The original demands generate 65 factual requirement slots, consolidated into 50 evidence-request groups according to business object, task, and constraint. Against 4 fixed-version enterprise documents, 13 groups have direct documentary support, 19 have partial support, and 18 lack sufficient support. Rather than replacing missing values with affirmative answers, the study constructs bounded questions from the supported material and excludes unsupported original factual tasks. Consolidating related requests and narrowing the questions produces 22 researcher-constructed cases with separate identifiers. Related variants may remain among cases; they are not statistically independent.

| Object | Required information | Design requirement |
| --- | --- | --- |
| Original expression | Record ID, utterance, category, provenance scope | Preserve originals and permissions |
| Measurement template | Task, object, conditions, version | Do not hide missing real-world conditions |
| Document reference case | Fixed question, reference answer, evaluation boundary | Evaluate statements in the designated document version only |
| Evidence | Source version, section, verification anchors | Locate evidence in the fixed source |
| Platform measurement contract | Complete input, entity, factual snapshot, environment, evaluation rules | Use only when consistent with the particular measurement objective |

The document track does not manufacture real-world answers for the 60 historical questions. It supplies a reference-question structure that can be checked repeatedly against designated materials. The following illustrations abstract the measurement logic of the cases, omitting actual products, policy values, and platform names; they are not the full public reference answers.

| Bounded question type | Verification target | Conclusion that must not be inferred |
| --- | --- | --- |
| Official purchasing channels in designated materials | Whether materials identify a channel as authorized | Any individual item is necessarily genuine |
| Service scope in designated materials | Listed services and conditions for applicable outlets | Every outlet provides the same services |
| Partnership application rules in designated materials | Application method and eligibility constraints | Approval or business returns are guaranteed |
| Product classification in designated materials | Category and boundaries of its description | Actual efficacy has been clinically verified |

This design keeps unsupported current prices, delivery times, and individual suitability out of reference answers, even when the questions concern facts that can change over time.

## 8. Document evidence and engineering verification results

The original bytes of the 4 authorized documents were fixed using SHA-256 hashes, and text was extracted by numbered section. The researcher reviewed the reference answers and their boundaries case by case and selected 59 key textual anchors. The validator checks whether each anchor occurs in the designated section after whitespace normalization. A case passes the anchor check when all its registered anchors occur. The program does not use a language model to determine factual truth or answer quality.

To check whether missing evidence is detected, each registered anchor is removed individually from an in-memory copy of the documents, and one referenced source section is removed for each case. The input is restored independently before each corresponding case check. Actual results are:

| Check | Number of checks | Passes or detections |
| --- | ---: | ---: |
| All registered anchors present for a document case | 22 | 22 |
| Textual anchor located in designated section | 59 | 59 |
| Synthetic negative: remove one anchor | 59 | 59 |
| Synthetic negative: remove one source section | 22 | 22 |
| Total synthetic negatives | 81 | 81 |

These are recalculable integrity checks for specified files and rules. The negatives are researcher-generated fault injections, not user questions, generated answers, or real business incidents. The anchors were selected after reading the documents, so complete matching does not estimate evidence-retrieval recall, model accuracy, or independent factual verification. String occurrence also does not necessarily establish that an entire reference answer is supported; answer scope still requires semantic review. Hashes verify the integrity of fixed input bytes only. When a source version changes, evidence must be relocated and reviewed, and the reference set updated rather than carrying over old answers unchanged.

## 9. Enterprise implementation and acceptance method

Enterprises can connect inquiry data, knowledge governance, and GEO monitoring through consecutive but separately accepted stages. Business teams maintain real demand categories; researchers maintain intents and task shapes; knowledge owners maintain facts and evidence with applicable conditions; measurement owners maintain complete inputs, factual snapshots, and planned slots. The earlier Claim Matrix and data contract provide the foundations for managing fact versions and observations [7][8].

A recommended acceptance sequence is to verify provenance, counts, and authorization first, then inspect task coverage, repeated inputs, and entity conditions. Next, check the scope of document answers and evidence locations. For formal platform measurement, separately freeze the sendable text, actual entities, factual snapshots, environmental conditions, evaluation rules, and repetition plan. Failures, refusals, and not-run conditions should remain separate records rather than disappearing from the denominator because successful answers are unavailable.

These are engineering admission requirements, not completed external measurement results from this article. Knowledge development is valuable because it identifies which demands have factual support, which need separate measurement conditions, and which are not eligible for evaluation. Prioritize completing business facts over merely increasing the number of synonymous queries.

## 10. Conclusion, scope, and data availability

This article establishes rules separating business categories from measurement tasks in real demand data and recalculates relationship screening and coverage scheduling. A separately constructed set of 22 document reference cases undergoes evidence-location and controlled deletion checks. The results support an engineering design principle: explicitly representing different required facts and constraints in a query set is more consistent with the requirements of repeatable research than deduplication by business category or surface text alone. This support comes from limited cases and rule construction, not an effectiveness comparison against alternative classification methods.

The sample is purposively selected; underlying inquiry logs have not been independently audited, and rule-based classification lacks an independent semantic ground truth. Enterprise-provided documentation does not substitute for independent verification of real-world fulfillment or product efficacy. This article reports no platform question-answering results, model generalization, market representativeness, or GEO optimization effects. Full enterprise utterances, source documents, reference answers, and internal verification assets are not released for confidentiality reasons; disclosure is restricted to necessary de-identified statistics and a small number of examples. External readers cannot independently recalculate the complete original data from this article. The author has a business consulting relationship with the case enterprise; identifying information is withheld, and the cases do not constitute product or enterprise recommendations. The contribution is limited to a real-demand-driven query construction method and document-level verification, not a completed cross-platform benchmark for historical inquiries.

## References

[1] Aggarwal, P., et al. (2024). [GEO: Generative Engine Optimization](https://arxiv.org/html/2311.09735v3), §3.2. KDD 2024. DOI: 10.1145/3637528.3671900.

[2] Miroyan, M., et al. (2026). [Search Arena: Analyzing Search-Augmented LLMs](https://arxiv.org/html/2506.05334v2), §2.2, Appendix B.2. arXiv:2506.05334v2.

[3] Gebru, T., et al. (2021). [Datasheets for Datasets](https://arxiv.org/abs/1803.09010v8). Communications of the ACM.

[4] 秋鲸 Quinn. [Enterprise GEO Engineering Practice (1)](https://github.com/QiujingQuinn/qiujing-research/blob/main/GEO/engineering-practice/01/enterprise-geo-engineering.md), §§4, 7.

[5] 秋鲸 Quinn. [Enterprise GEO Engineering Practice (2)](https://github.com/QiujingQuinn/qiujing-research/blob/main/GEO/engineering-practice/02/geo-evaluation-framework.md), §§7.2, 11.

[6] 秋鲸 Quinn. [Enterprise GEO Baseline Diagnosis](https://github.com/QiujingQuinn/qiujing-research/blob/main/GEO/enterprise-execution/01/enterprise-geo-baseline-diagnosis.md), §§3, 7.

[7] 秋鲸 Quinn. [Claim Matrix](https://github.com/QiujingQuinn/qiujing-research/blob/main/GEO/engineering-practice/05/brand-story-to-claim-matrix.md), §§4, 7.2.

[8] 秋鲸 Quinn. [GEO Research Data Contract](https://github.com/QiujingQuinn/qiujing-research/blob/main/GEO/engineering-practice/06/research-data-contract.md), §§4–5.

## About the Author

秋鲸 Quinn is an independent researcher focusing on generative AI, GEO, AEO, Personal Agent, Agentic Commerce, and enterprise brand strategy. Combining technical research and enterprise practice, Quinn studies information distribution mechanisms, commercial ecosystems, and enterprise growth in the agent era.

[GitHub](https://github.com/QiujingQuinn)

[Back to Enterprise GEO Execution](../README.md) · [Back to GEO Research](../../README.md) · [Copyright Notice](../../../COPYRIGHT.md)

Copyright © 2026 秋鲸 Quinn. All Rights Reserved.
