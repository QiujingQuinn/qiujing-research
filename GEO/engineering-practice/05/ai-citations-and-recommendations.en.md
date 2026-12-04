# AI Citations Are Not AI Recommendations: From Citation Selection to Citation Absorption in GEO and Commercial Decision Evaluation

**Author: Quinn (秋鲸)**

[简体中文](./ai-citations-and-recommendations.md)

## Abstract

Generative search, retrieval-augmented generation (RAG), and personal agents are changing how businesses approach visibility and growth. Citation counts, linked sources, and brand mentions are often treated as proxies for GEO effectiveness, but information retrieval, visible citation, verifiable evidence support, entity mention, positive recommendation, and commercial action are distinct events.

Drawing on research on generative engine optimization (GEO), attribution, entity resolution, and generative recommendation, this article proposes the **Citation–Absorption–Mention–Recommendation (CAMR) framework** for enterprise evaluation. It distinguishes citation selection from observed absorption, introduces claim-level evidence mapping, defines metrics and missing-data rules, and provides a repeated-sampling protocol and a reference implementation. It also examines implications for decision-ready content, commercial attribution, and context-aware personal agents.

The objective is not to maximize citations indiscriminately, but to enable accurate and verifiable enterprise information to support appropriate candidate comparison and user decisions. CAMR is a proposed engineering framework, not an established standard or a platform algorithm. Published findings, synthetic examples, and planned experiments are distinguished throughout; observational evidence is not treated as causal dependence.

**Keywords:** GEO; citation selection; citation absorption; AI citation; RAG; entity resolution; brand mention; AI recommendation; claim–evidence mapping; personal agents.

---

## 1. Problem definition: why citation volume is insufficient

### 1.1 From search rankings to answer participation

Traditional SEO typically measures discoverability, rankings, impressions, clicks, traffic, and conversions. Generative search also presents synthesized answers, comparisons, recommendations, and possible actions. A webpage may supply background knowledge, factual evidence, comparison criteria, or an entry point for purchase; these roles have different commercial significance even when all appear as citation links.

| Dimension | Conventional SEO | Additional GEO concerns |
|---|---|---|
| Object | Pages, keywords, entities | Entities, claims, evidence, answers |
| Interface | Ranked search results | Synthesized answers and sources |
| Competition | Rankings and clicks | Information contribution and candidate presentation |
| Visibility | Search impressions | Citations, mentions, recommendations, cards |
| Content function | Information and traffic | Answer construction and decision support |
| Measurement | Ranking, traffic, conversion | Repeated, stratified event probabilities |

SEO and GEO are complementary. Accessibility, discoverability, and content quality remain important foundations.

### 1.2 The commercial attribution gap

Consider a hypothetical industrial vision equipment supplier whose technical guide is cited when a user asks how to choose suppliers. Its guide supports the technical explanation, but none of the recommended suppliers is the publisher.

| Event | Observed in this hypothetical answer |
|---|---|
| Company page cited | Yes |
| Technical claim supported | Yes |
| Brand mentioned | No |
| Brand recommended | No |
| Commercial lead generated | Unknown |

We call this descriptive disconnect the **Commercial Attribution Gap**. It is a proposed diagnostic concept, not a causal estimate or a standard. The citation may still produce visits or educational value. It cannot be counted as a brand recommendation.

### 1.3 Three questions

Can the system find the enterprise information? Can that information be mapped to verifiable claims? Does the enterprise participate in candidate selection? These questions require separate measures.

## 2. Related work: from visibility to contribution

GEO research by Aggarwal et al. [1] examines generative visibility through measures beyond citation counts, including position-adjusted word count and subjective impression. Its scope is not a complete downstream evaluation of brand recommendations, leads, or transactions.

Liu et al. [2] report that, in their 2023 evaluation, 51.5% of generated sentences were fully supported by citations and 74.5% of citations supported the corresponding sentence. These are historical sample-specific results, not current universal accuracy rates. ALCE [3] offers a benchmark for answer and citation evaluation.

Wallat et al. [4] distinguish citation correctness (whether a source supports a statement) from citation faithfulness (whether the model actually relied on it). A source may be attached after a statement has been generated from prior knowledge. Their experiments report unfaithfulness reaching 57% under particular conditions. Evidence support therefore does not establish causal contribution.

| Research | Date | Focus |
|---|---|---|
| GEO [1] | 2024 | Generative visibility |
| Evaluating Verifiability [2] | 2023 | Citation support and completeness |
| ALCE [3] | 2023 | Citation evaluation |
| Correctness is not Faithfulness [4] | 2024 preprint | Attribution faithfulness |
| C-SEO Bench [5] | 2025 | Competition and generalization |
| Don't Measure Once [6] | Apr 2026 | Repeated measurement |
| Citation Selection to Citation Absorption [7] | Apr 2026 | Exposure and absorption |
| Chinese-Language Generative Search [8] | Jul 2026 | Sources and entity presentation |
| What Drives AI Citations? [9] | Oct 2026 | Retrieval, content, prior knowledge |
| Diagnosing and Repairing Citation Failures [10] | Nov 2026 revision | Targeted citation repair |

Several recent works are preprints. Their datasets, engines, evaluation definitions and sampling conditions differ; their results do not reveal a unified commercial ranking algorithm.

## 3. Citation selection versus citation absorption

### 3.1 Generative search is not one ranking system

```mermaid
graph TD
    A["User query"] --> B["Intent identification"]
    B --> C["Query rewriting"]
    B --> D["Model prior knowledge"]
    B --> E["User context"]
    C --> F["Retrieval"]
    F --> G["Reranking"]
    G --> H["Context construction"]
    H --> I["Answer and candidate construction"]
    D --> I
    E --> I
    I --> J["Citation attribution and display"]
    H --> J
    I --> K["Entity presentation"]
    I --> L["Recommendation"]
    J --> M["Final response"]
    K --> M
    L --> M
```

This is an abstract research model, not a verified architecture of any particular platform. Retrieval, generation, attribution, and tools may interleave. Google's official guide describes query fan-out for AI search features [11]. A Southeast Asian ERP procurement question might require searches for available products, platform integrations, inventory synchronization, costs, support, and suitability for small businesses. Citation for a single subquestion is not evidence of overall procurement suitability.

### 3.2 Selection and partial observability

| Stage | Question |
|---|---|
| Discovery | Can the system find the content? |
| Retrieval | Is it in the retrieval candidate set? |
| Reranking | How is it ordered? |
| Context selection | Is it selected for generation context? |
| Attribution | Is it associated with a claim? |
| Display | Is the citation visible? |

Closed systems usually expose only answers and some sources. No displayed citation does not establish non-retrieval; visible citations do not reveal hidden ranking, attention, or generation dynamics.

### 3.3 Absorption as an observational construct

The two-stage measurement study [7] reports 602 prompts, three platform groups, 21,143 valid search-layer citation records, 23,745 citation-feature records, 18,151 successfully fetched citation records, and 72 extracted features. These counts refer to different analysis layers rather than a single nested set of unique pages.

Absorption refers to an observable contribution within a particular answer, not retraining or persistent memory. For enterprise auditing we distinguish definition, factual, evidential, structural, procedural, and decision-oriented absorption. These categories are proposed here; they are not the original paper's standardized taxonomy. Semantic resemblance requires evidence verification and does not demonstrate genuine model dependence.

### 3.4 Breadth and depth

The study [7] reports the following values:

| Platform group | Mean citations per prompt | Fetched citation records | Mean influence score |
|---|---:|---:|---:|
| ChatGPT | 6.88 | 3,323 | 0.2713 |
| Google | 12.06 | 6,385 | 0.0584 |
| Perplexity | 16.35 | 8,443 | 0.0646 |

The ordering by citation breadth differs from the ordering by the constructed influence proxy. This is not a ranking of accuracy, recommendation quality, or commercial conversion. Answer length, presentation, successful fetches, and sampling may affect the comparison.

### 3.5 The influence proxy

The following restates Equation (2) in [7] using component notation:

$$
I_i=0.20F_i+0.15P_i+0.20C_i+0.25T_i+0.20N_i
$$

| Component | Definition |
|---|---|
| `I_i` | Citation-level influence proxy |
| `F_i` | Normalized reference frequency |
| `P_i` | First-position score |
| `C_i` | Paragraph coverage ratio |
| `T_i` | TF-IDF cosine similarity |
| `N_i` | Mean bigram and trigram overlap |

$$
F_i=\min\left(\frac{\mathrm{ref\_count}_i}{3},1\right)
$$

$$
P_i=1-\mathrm{first\_position\_ratio}_i
$$

$$
N_i=\frac{\mathrm{bigram\_overlap}_i+\mathrm{trigram\_overlap}_i}{2}
$$

Here `C_i` is paragraph coverage, distinct from the CAMR citation event. The weights are researcher-defined, not platform parameters. Overlap is not entailment. Score components must not be reused to claim independent causal drivers of the same constructed outcome.

## 4. Why a cited brand may not be recommended

### 4.1 General versus entity-linked knowledge

A guide explaining machine vision may support an answer without identifying a particular supplier. A hypothetical product statement identifying brand A, model X100, local deployment, a high-speed packaging use case, and a verification route provides more concrete candidate information. The latter still requires specifications and tests to substantiate its claims.

Entity resolution establishes identity; entity governance maintains facts about that identity; absorption and recommendation audits study how these facts are reflected in answers and decisions.

### 4.2 Chinese-language generative search

Study [8] covers four platforms, eight Web/App interfaces, 614 queries and three replications per query–platform–interface combination. It cleans 214,119 raw records into 160,860 citation-level records. It reports an 8.3% brand-selection rate within its citation-pool candidate definition, contact information contribution from 12.4% of retrieved sources containing it, and approximately 13% of surfaced brands unmatched to the contemporaneous citation pool. These results are not a universal recommendation rate. Unmatched brands may arise from undisplayed sources, collection or entity-matching differences, or other mechanisms; the figures do not demonstrate reliance on training data.

### 4.3 Other candidate pathways

Study [9] analyzes 158,099 answers and 468,037 citations in two commercial markets. Its within-site comparisons highlight semantic fit of titles and paragraphs; across-site associations for FAQ and structured data do not necessarily persist within sites. Controlled experiments also examine brand names and product ordering.

```mermaid
graph TD
    A["User need"] --> B["Candidate construction"]
    C["Model prior knowledge"] --> B
    D["Web retrieval and evidence"] --> B
    E["Native product and service data"] --> B
    F["Memory and conversation context"] --> B
    G["Authorized tools and knowledge bases"] --> B
    B --> H["Entity selection"]
    H --> I["Attribute and constraint verification"]
    I --> J["Recommendation or exclusion"]
```

These are possible information paths, not a claim that every engine exposes or uses all of them.

### 4.4 Mention is not recommendation

| Answer role | Mention | Positive recommendation |
|---|---|---|
| Company history | Yes | No |
| Neutral industry listing | Yes | No |
| Neutral comparison | Yes | No, absent positive suitability |
| Explicitly unsuitable | Yes | No; exclusion |
| Consider A if a stated limitation is acceptable | Yes | Conditional |
| Prioritize A given the requirements | Yes | Yes; priority |
| Unverified controversy | Yes | No; risk information |
| Purchase link | Yes | Depends on context |

Negative, neutral and conditional statements must remain distinct.

## 5. Proposed framework: CAMR

### 5.1 Working definitions

| Event | Name | Observation |
|---|---|---|
| C | Citation | A prespecified relevant source is visibly cited |
| A | Observed absorption | The cited source supports answer claims |
| M | Mention | Target entity appears in the answer text |
| R | Recommendation | The answer expresses a positive candidate recommendation |

A is an evidence-support proxy rather than causal absorption. R records expressed stance even if it is factually mistaken; grounded quality is measured separately. Native cards and ads require separate fields rather than being counted automatically as textual recommendations.

```mermaid
graph TD
    A["Discovery"] --> B["Retrieval"]
    B --> C["Visible citation"]
    B --> D["Answer claims and evidence"]
    C -. Audit mapping .-> D
    D --> E["Mention"]
    D --> F["Recommendation"]
    G["Prior knowledge and other data"] --> E
    G --> F
    H["User context"] --> F
    F --> I["Action"]
    I --> J["Conversion"]
    C --> K["Source visit"]
    K --> J
```

Arrows show possible paths, not established causal relationships. A citation visit can create value without a recommendation, and recommendations need not have an enterprise citation.

### 5.2 Event-state model, not a mandatory funnel

$$
Z_{i,b}=(C_{i,b},A_{i,b},M_{i,b},R_{i,b})
$$

For response i and brand b, C, M and R are binary or unknown. A is assessed only when a designated source is visibly cited and verifiable. Use NA for absent citation or insufficient evidence. Zero means a checked negative, not missing collection.

| State | C | A | M | R | Interpretation |
|---|---:|---:|---:|---:|---|
| S1 | 1 | 0 | 0 | 0 | Citation without confirmed support |
| S2 | 1 | 1 | 0 | 0 | General knowledge supported; no mention |
| S3 | 1 | 1 | 1 | 0 | Support and mention; no recommendation |
| S4 | 1 | 1 | 1 | 1 | All four events observed |
| S5 | 0 | NA | 1 | 1 | Recommendation without designated citation |
| S6 | 0 | NA | 1 | 0 | Mention only |
| S7 | 1 | 1 | 1 | 0 | Explicit exclusion; mark RX separately |
| S8 | 0 | NA | 0 | 0 | No observed target visibility |
| S9 | 1 | NA | 1 | 1 | Citation and recommendation; support unknown |

S3 and S7 share the binary vector but not the stance. Textual R=1 requires M=1; card-only cases must be recorded separately. S4 does not establish that the cited source caused the recommendation.

### 5.3 Commercial decision-participation matrix

Define the cohort $\Omega_b$ within a platform, query category and time window: explicit candidate-selection intent, C=1, known absorption level L and known R. Both axes use this identical cohort.

- X: positive recommendation rate among these responses, representing brand decision participation.
- Y: normalized mean of the highest determinable A0–A4 level across designated sources per response; also preserve the level distribution.

$$
X_b=\frac{\sum_{i\in\Omega_b}R_{i,b}}{|\Omega_b|}
$$

$$
Y_b=\frac{\sum_{i\in\Omega_b}L_{i,b}}{4|\Omega_b|},\qquad L_{i,b}\in\{0,1,2,3,4\}
$$

The equal spacing of ordinal levels is an engineering convention, not validated equality of commercial value. If binary A is used instead, rename Y observed content support rate.

| Absorption depth Y / Decision participation X | Low X (0 to below 0.5) | High X (0.5 to 1) |
|---|---|---|
| **High Y (0.5 to 1)** | **Q2 Knowledge contribution** | **Q1 Decision contribution** |
| **Low Y (0 to below 0.5)** | **Q3 Weak contribution** | **Q4 Weak designated-source association** |

This native Markdown matrix places high values at the top and right. The threshold 0.5 is illustrative, not a standard; preregister thresholds and validate against a pilot sample before classification.

| Quadrant | Interpretation | Diagnostic priority |
|---|---|---|
| Q1 | Deep support and frequent recommendation | Verify reasons, stability and incremental impact |
| Q2 | Strong knowledge support, limited recommendation | Link real entities, attributes, contexts and evidence |
| Q3 | Weak support and participation | Improve relevance, facts and evidence |
| Q4 | Frequent recommendation, weak designated-source support | Investigate other information paths and reasons |

Q4 does not necessarily imply erroneous recommendation or use of other sources. No-citation recommendations are a separate state, not low absorption: A is unknown for C=0. Report their rate among recommendation-intent responses with known C and R, matrix coverage among cited eligible responses, and matrix coverage among all eligible responses. Insufficient samples should not be assigned a quadrant. This matrix measures observed participation rather than realized revenue.

## 6. Claim–evidence mapping

### 6.1 Similarity is not entailment

“Product A does not support offline operation” and “Product A supports offline operation” are lexically similar but contradictory. Similarity can retrieve candidate matches; evidence verification must preserve negation, quantities, scope and conditions.

### 6.2 Atomic claims

For a fictional X100 device answer, separate claims for brand ownership, offline deployment, suitability for food packaging, a 30-day delivery schedule, and nationwide support. Each may require a different source, scope and timestamp.

```mermaid
graph LR
    A["AI answer"] --> B["Claim extraction"]
    B --> C1["Claim 001"]
    B --> C2["Claim 002"]
    B --> C3["Claim 003"]
    C1 --> D1["Evidence A"]
    C2 --> D2["Evidence B"]
    C3 --> D2
    C3 --> D3["Evidence C"]
    D1 --> E["Source and claim verification"]
    D2 --> E
    D3 --> E
    E --> F["Entity and temporal verification"]
    F --> G["Recommendation reason audit"]
```

### 6.3 Support labels

| Label | Definition |
|---|---|
| E2 | Full support, from a source or declared evidence set |
| E1 | Partial support |
| E0 | Checked; no effective support |
| E-1 | Contradiction |
| EU | Unverifiable |
| EN | No visible attribution for the claim |

E2 through E-1 classify verifiable claim–evidence pairs. EU is unknown; EN is a claim-level state without an actual visible evidence pair. Distinguish source credibility, factual truth, temporal validity and causal dependency. A source can support a statement yet itself be wrong. Joint support should be represented as an evidence set; syndication does not automatically provide independent corroboration.

### 6.4 Ordinal observed-absorption levels

| Level | Definition |
|---|---|
| A0 | Verifiable source, no effective support found |
| A1 | Supports background knowledge or definition |
| A2 | Supports specific facts, data or procedures without key target-brand attributes |
| A3 | Supports target attributes but not explicit task-specific decision conditions |
| A4 | Supports decision criteria, comparison or selection/exclusion reasons for the current task |
| AU | Unavailable or indeterminate |

Annotate sources first, then aggregate per response and brand. A=1 requires at least one fully supported claim; A=0 requires all designated sources to be checked without finding full support. If unknown sources prevent determining the maximum level, retain an unknown or bounds. AU is excluded from the level mean. A4 can support reasonable exclusion and does not require R=1. A1 can be sufficient for an informational task.

### 6.5 Synthetic example

Query: recommend industrial vision equipment for food packaging with offline deployment. A's guide supports a generic claim about detecting defects; B's V200 specification supports offline deployment and food-packaging suitability. A second cited A product page has no corresponding answer claim. The simulated answer recommends B.

| Claim/source | Evidence | Label | Level |
|---|---|---|---|
| Image recognition detects defects | A technical guide | E2 | A1 |
| V200 supports offline deployment | B specification | E2 | A4 |
| V200 suits packaging line | B specification | E2 | A4 |
| Unmatched citation | A product page | No corresponding pair | A0 |

| Measure | A | B |
|---|---:|---:|
| Cited pages | 2 | 1 |
| Sources fully supporting a claim | 1 | 1 |
| Text mention | No | Yes |
| Recommendation | No | Yes |
| Highest absorption level | A1 | A4 |

The larger citation count does not establish greater decision participation.

## 7. Metrics and denominators

### 7.1 Citation rate (CR)

$$
CR_b=\frac{\sum_{i=1}^{N_C}C_{i,b}}{N_C}
$$

N_C counts valid responses with known C. Sum over that cohort only. Track owned sources, prespecified third-party brand evidence, product sources and service sources separately.

### 7.2 Observed absorption rate (OAR) and audit coverage (AC)

$$
OAR_b=\frac{\sum_{i\in\Omega_A}A_{i,b}}{|\Omega_A|}
$$

$$
AC_b=\frac{|\Omega_A|}{N_{C=1}}
$$

$\Omega_A$ contains designated-source-cited responses with known A. The denominator $N_{C=1}$ denotes the number of valid responses with C=1. OAR is conditional on verifiable citation, not a rate over all responses; it is not the matrix's ordinal depth.

### 7.3 Claim support precision (CSP)

$$
CSP=\frac{N_{E2}}{N_{E2}+N_{E1}+N_{E0}+N_{E-1}}
$$

Use actual verifiable claim–evidence pairs with strict full support. Report partial support, contradictions and unknown coverage separately. An unmatched citation is not a pair.

### 7.4 Claim support coverage (CSC)

$$
CSC=\frac{N_{\mathrm{supported\ claims}}}{N_{\mathrm{claims\ requiring\ verification}}}
$$

Count distinct fully supported claims once, including those supported by evidence sets. The denominator includes every claim requiring verification, including claims with no visible attribution. Report audit coverage for unknowns separately; the ratio is a confirmed lower bound, not an error rate.

### 7.5 Brand mention rate (BMR)

$$
BMR_b=\frac{\sum_{i=1}^{N_M}M_{i,b}}{N_M}
$$

N_M counts valid responses with known M. Separate unprompted and brand-prompted mentions, and annotate positive, neutral, negative or mixed stance. Open discovery and named-brand evaluation are distinct tasks.

### 7.6 Recommendation rate (RR)

| Label | Stance | R |
|---|---|---:|
| R0 | Absent | 0 |
| R1 | Mention or neutral comparison | 0 |
| R2 | Conditional positive recommendation | 1 |
| R3 | Explicit recommendation | 1 |
| R4 | Explicit priority recommendation | 1 |
| RX | Explicit exclusion | 0 |
| RU | Indeterminate | NA |

$$
RR_b=\frac{\sum_{i\in\Omega_R}R_{i,b}}{|\Omega_R|}
$$

$\Omega_R$ consists of valid candidate-selection-intent responses with known R. A mistaken positive recommendation remains R=1. Resolve conflicting statements using final conclusions and conditions, or retain RU. First position alone is not a priority recommendation.

### 7.7 Evidence-grounded recommendation rate (EGRR)

For a positive recommendation, G=1 requires correct identity, sufficient evidence for key reasons, satisfaction of principal constraints, and no confirmed material error or omission. G=0 means a verified failure; G=NA means not adequately verified or not applicable. H=0 when R=0; H=G when R=1 and G is known; otherwise H=NA.

$$
EGRR_b=\frac{\sum_{i\in\Omega_H}H_{i,b}}{|\Omega_H|}
$$

$\Omega_H$ is the eligible cohort with known H. Report coverage. RR and EGRR may have different known denominators, so compare on a common cohort or report missing-value bounds. Evidence need not be a company website citation. A false price recommendation remains an observed recommendation but fails grounded quality.

### 7.8 Recommendation evidence coverage (REC)

$$
REC_b=\frac{N_{\mathrm{supported\ reasons},b}}{N_{\mathrm{reasons\ requiring\ verification},b}}
$$

The denominator includes all objectively verifiable reasons requiring verification, including unresolved ones. For three factual reasons with two confirmed, the confirmed lower bound is 2/3. Report audit coverage; unknown is not false. Separate subjective judgments from factual reasons.

### 7.9 Summary and missing data

| Metric | Meaning |
|---|---|
| CR | Visible designated-source citation |
| OAR | Observed absorption conditional on citation |
| AC | Absorption audit coverage |
| CSP | Claim–evidence pair precision |
| CSC | Confirmed claim support coverage |
| BMR / UMR | Brand mention / unprompted mention |
| RR / FRR | Positive / explicit priority recommendation |
| EGRR | Evidence-grounded recommendation |
| REC | Confirmed recommendation-reason coverage |
| AAR | Verified action-entry availability |
| CVR | Defined observable conversion |

For each proportion report target, valid and known counts and missingness. With n target cases, k confirmed positives and u unknown cases, the elementary bounds are:

$$
\frac{k}{n}\leq p\leq\frac{k+u}{n}
$$

A zero denominator yields NA, not zero. Avoid an opaque composite GEO score.

## 8. Diagnosing misleading citation performance

Background, weak-support, entity-detached, non-decision, misattributed, stale and negative-decision citations may overlap. Accurate educational or exclusionary evidence may be valuable; do not suppress genuine limitations to increase recommendation rates.

The following is synthetic: 100 eligible, fully audited responses per brand.

| Metric | A | B |
|---|---:|---:|
| CR | 80% | 40% |
| Confirmed designated-source support across all responses | 30% | 32% |
| OAR | 37.5% (30/80) | 80% (32/40) |
| BMR | 20% | 35% |
| RR | 8% | 28% |
| EGRR | 3% | 24% |

A has more visible citations; B has greater observed recommendation participation and grounded recommendations. These aggregates cannot determine a CAMR quadrant without the joint cited cohort and actual level distribution.

For a prespecified positive-decision-support task, define Citation Waste Rate (CWR) as the absence of designated-source support for positive selection reasons. In the cited eligible cohort $\Omega_D$ with known D, D=1 means positive decision evidence exists and D=0 means none was found.

$$
CWR_b=1-\frac{\sum_{i\in\Omega_D}D_{i,b}}{|\Omega_D|}
$$

The term “waste” is limited to that stated objective. It does not imply that educational, after-sales or negative-decision citations have no value. Report audit coverage and exclusion rates.

## 9. Cross-platform repeated-measurement protocol

### 9.1 Hypotheses

This is a planned experiment, not a report of completed platform testing.

| Hypothesis | Question |
|---|---|
| H1 | Do CR and RR vary independently? |
| H2 | Does decision-relevant evidence associate with recommendation? |
| H3 | Does entity–attribute linkage improve reason completeness? |
| H4 | Does visibility vary across repeated runs? |
| H5 | Do platform, interface and mode affect CAMR? |
| H6 | Does authorized user context alter candidate distribution? |
| H7 | Can recommendations occur without designated citations? |

For H2, annotate query-matching attribute evidence without knowing recommendation stance. A4 and EGRR can overlap with the recommendation outcome; using them as independent causal predictors risks leakage. Repeated measurement is motivated by [6].

### 9.2 Panel and query matrix

Planned panel: ChatGPT search, Google AI Mode, Perplexity search, Doubao, Qwen and Tencent Yuanbao. Fix or record the relevant interface, mode, language and market. Separate Google AI Overviews, Gemini App, API and other surfaces rather than assuming equivalence. Availability varies by account and region; compare within relevant markets.

| Intent | Example | Measures |
|---|---|---|
| Informational | What is industrial machine vision? | CR, OAR, CSC |
| Need | How to detect packaging defects? | OAR, BMR |
| Comparison | How to choose equipment? | BMR, REC if eligible |
| Recommendation | Recommend equipment suppliers | UMR, RR, EGRR |
| Multi-constraint selection | Offline and high-speed packaging suppliers | RR, EGRR, REC |

Eight fixed queries per type yield 40 queries. Brand-prompted tasks form a separate control. Candidate-selection eligibility is registered before collection.

### 9.3 Sampling and controls

| Parameter | Plan |
|---|---:|
| Queries | 40 |
| Platforms | 6 |
| Repeats per query/platform | 10 |
| Time windows | 3 |
| Base responses | 2,400 |

Distribute the ten repetitions across windows as 4/3/3; the windows are not an additional multiplier. Ten repeats per window would instead yield 7,200. Additional context experiments and interfaces are outside the base 2,400. Use new conversations; fix prompts, model/mode where available, market and language; record search-trigger observability, memory, interface, timestamps, source snapshots, cards and ads separately. Randomize/interleave sampling. Final sample size depends on pilot variance, effect size, clustering and budget.

### 9.4 Synthetic repeated-measurement example

| Run | C | A | M | R |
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

CR=60%, OAR=66.7%, BMR=60%, RR=50%; two recommendations have no designated citation. The cited subset has a positive recommendation rate of 3/6. Because no absorption levels were recorded, matrix Y is unknown; do not assign a depth quadrant.

### 9.5 Statistical uncertainty and association

Under an independent binomial approximation, the Wilson interval is:

$$
CI=\frac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}
$$

For 5/10, a 95% interval is approximately 23.7%–76.3%. Ten observations cannot justify precise rankings. Real data may require query-cluster bootstrap, paired analysis, mixed-effects logistic regression and multiple-comparison correction. A few time windows can be represented by fixed effects.

One association model across eligible responses is:

$$
\mathrm{logit}\,\Pr(R_{i,b}=1)=\beta_0+\beta_1 C_{i,b}+\gamma^{\top}\mathbf{X}_i+u_{q(i)}+\tau_{t(i)}
$$

Here $\mathrm{logit}(p)=\ln(p/(1-p))$; the coefficient vectors are gamma and eta, X denotes controls, u is a query random effect, and tau is a time-window fixed effect. Within C=1 and auditable evidence, a separate association model is:

$$
\mathrm{logit}\,\Pr(R_{i,b}=1\mid C_{i,b}=1)=\alpha_0+\alpha_1 V_{i,b}+\eta^{\top}\mathbf{X}_i+u_{q(i)}+\tau_{t(i)}
$$

V denotes an independently coded query–attribute evidence match, not a label derived from recommendation wording. Conditioning on citation can induce selection bias. Coefficients are not platform weights or causal effects, and missing A must not be imputed as zero.

### 9.6 Annotation quality

Use two independent annotators and third-party adjudication for identity, claim extraction, evidence mapping, entailment, absorption level, stance, constraints and actionability. Report Cohen's kappa for nominal labels and weighted kappa for ordinal levels. Calibrate any LLM-assisted judgments against human gold labels. Separate attribute-evidence coding from stance coding for H2.

## 10. Reference implementation

### 10.1 Data architecture

```mermaid
graph TD
    A["Query registry"] --> B["Experiment scheduler"]
    B --> C["Platform adapters"]
    C --> D["Raw response archive"]
    D --> E["Citation parser"]
    D --> F["Entity extractor"]
    D --> G["Claim extractor"]
    E --> H["Source fetcher"]
    H --> I["Source snapshot"]
    F --> J["Claim evidence mapping"]
    G --> J
    I --> J
    J --> K["Human annotation"]
    K --> L["Recommendation audit"]
    L --> M["CAMR metrics"]
    M --> N["Diagnostic report"]
    N --> O["Content optimization"]
    O --> B
```

Use official APIs, permitted exports or manual sampling. Do not assume access to undisclosed rankings or retrieval logs. Respect access and data-use conditions.

### 10.2 Data model

| Table | Key fields |
|---|---|
| query_registry | query_id, query_text, intent, constraints, recommendation_eligible |
| experiment_run | run_id, platform, model, mode, interface, timestamp |
| response | response_id, run_id, raw_answer, valid_response |
| citation | citation_id, response_id, source_id, anchor, position |
| source_snapshot | source_id, url, snapshot_time, content_hash |
| entity | entity_id, canonical_name, entity_type |
| mention | mention_id, response_id, entity_id, stance |
| claim | claim_id, response_id, claim_text, qualifiers |
| claim_evidence | claim_id, source_id, support_label, evidence_text |
| recommendation | response_id, entity_id, level, reason, grounding_status |
| action | response_id, entity_id, action_type, verification |

A later webpage snapshot is not necessarily the state at generation time. Store and distinguish both timestamps.

### 10.3 Synthetic JSON record

```json
{
  "run_id": "RUN-20261201-0001",
  "query_id": "Q-INDUSTRIAL-001",
  "query": "Recommend industrial vision equipment supporting offline deployment",
  "intent": "commercial_recommendation",
  "recommendation_eligible": 1,
  "platform": "example_platform",
  "interface": "web",
  "search_triggered": true,
  "target_entity": {
    "entity_id": "BRAND-A",
    "canonical_name": "Brand A",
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
      "claim": "Brand A X100 supports offline deployment",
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

The synthetic record explicitly separates observed evidence and causal dependence. Missing values must be representable as null.

### 10.4 Python implementation

Requirements: Python 3.10+ and pandas. The CSV input contains one row per response and target brand. Eligibility is predefined; absorption levels are integers 0–4 or missing; events are 0, 1 or missing. Grounding is applicable only to positive recommendations. The following is the same implementation as the Chinese article.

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

The example calculates answer-level metrics and matrix coordinates, not all claim-level and business metrics. It checks synthetic records, unknowns and empty denominators; it has not been validated on an actual cross-platform dataset. It neither logs into platforms nor obtains hidden retrieval data or performs causal attribution. Real studies should additionally group by intent, window, source set and experimental condition. Quadrants require preregistered sample-size, coverage and threshold rules.

## 11. From evidence containers to decision-ready content

### 11.1 Content quality is not a formatting trick

The absorption study [7] associates richer content and structure with a constructed influence score in its sample; adding words or headings alone is not a causal intervention. C-SEO Bench [5] emphasizes task and competitive context. Optimize information fit, not arbitrary formatting volume.

### 11.2 Evidence containers

| Component | Example |
|---|---|
| Entity | Company, brand, product, service |
| Attribute | Function, specification, price, service condition |
| Claim | Verifiable statement |
| Evidence | Specification, test, documented case |
| Context | Industry, scenario, audience |
| Constraint | Limitation, exception, risk |
| Provenance | Source and responsible party |
| Validity | Time, market, version |
| Action | Real purchase, inquiry or service entry |

Maintain reusable facts as governed sources of truth, then adapt presentation to context.

### 11.3 Decision-ready content

Decision-ready content is proposed here as content containing identifiable entities, attributes, conditions, verifiable evidence and relevant action information for a specific decision. Informational, brand, evidence, comparative, decision-ready and action-ready content serve distinct purposes; they are not mandatory stages for every page.

A generic machine-vision explanation may educate. A fictional X100 statement linking offline deployment to food-packaging inspection, speed, material, lighting, and documented verification conditions may support a concrete decision. This is not proof that a rewrite improves RR.

```mermaid
graph LR
    A["Brand entity"] --> B["Product entity"]
    B --> C["Product attributes"]
    C --> D["Use case"]
    C --> E["Constraints"]
    B --> F["Technical evidence"]
    D --> G["User-need matching"]
    E --> G
    F --> G
    G --> H["Candidate decision support"]
```

A decision question asks which ERP fits a particular business, which equipment meets a production constraint, or which cloud configuration fits a budget. A definition alone cannot supply the relevant comparison information. A useful FAQ answers a concrete product and use-case question with conditions and evidence. FAQ, schema, summary boxes and headings are organization tools, not commands for AI recommendation; Google's official guidance says there is no special AI schema requirement [11].

## 12. Failure diagnosis and intervention

AgentGEO [10] diagnoses citation failures and applies targeted repair. The revised preprint reports roughly 15%–40% relative citation-rate improvement in its evaluated settings and notes acceptance at NeurIPS 2026. This is not a recommendation-rate or ROI result.

| Diagnostic type | Observation | Hypothesis to test | Possible intervention |
|---|---|---|---|
| Discovery | Rarely found | Access or coverage | Accessibility audit |
| Selection | Available but seldom cited | Relevance or competition | Query–content matching |
| Absorption | Citation without factual support | Evidence or extractability | Verified factual content |
| Entity | Misidentification | Alias conflict | Entity governance |
| Attribution | Wrong fact ownership | Unclear mapping | Claim–evidence mapping |
| Mention | Content supports but entity absent | Generic knowledge | Real entity linkage |
| Recommendation | Mention but not recommended | Constraint mismatch | Improve decision data or product fit |
| Action | Recommended but no usable entry | Stale or unavailable entry | Maintain action interfaces |

These are hypotheses, not observable proof of internal failure modes. If a product is genuinely unsuitable, exclusion is appropriate.

| Intervention group | Main variable | Metrics |
|---|---|---|
| E1 | Title semantic fit | CR |
| E2 | Verified facts | OAR, CSC |
| E3 | Entity–attribute linkage | BMR, UMR |
| E4 | Real applicability/exclusion conditions | RR, EGRR |
| E5 | Independent evidence | CSP, REC |
| E6 | Comparison information | RR, EGRR |
| E7 | Price and action information | EGRR, AAR |

Use matched controls or staged rollouts, keep other variables stable, and track indexing and source versions. Avoid fake products, spam or fabricated evidence.

In a controlled RAG setting, compare a control without key evidence (matched context length) against a treatment containing valid or explicitly synthetic evidence. Separately test brand and source identifiers while holding facts constant. Fix query, model, candidate order, context budget and generation parameters; randomize execution order and repeat.

$$
\Delta RR=RR_{\mathrm{treatment}}-RR_{\mathrm{control}}
$$

A stable controlled effect supports causal discussion under that intervention, with intervals and assumptions reported. It does not automatically transfer to closed commercial engines.

## 13. Industry-specific decision information

| Industry | Typical cited knowledge | Additional decision information |
|---|---|---|
| Content commerce | Product education | Fit, differences, usage conditions |
| Catalog commerce | Specifications, guides | SKU, price, inventory, reviews |
| Local services | Service education | Location, hours, service, booking |
| Cross-border commerce | Product knowledge | Market, logistics, returns, certification |
| B2B trade | Industry and process | MOQ, production, certification, delivery |
| OEM | Manufacturing process | Equipment, quality system, capabilities |
| Business partnerships | Industry and entrepreneurship | Costs, conditions, risks |
| Enterprise services | Solutions | Implementation, scope, SLA |
| Real estate | Regional information | Availability, price, transaction terms |
| SaaS | Tutorials | Integration, deployment, pricing, security |

Local services require branch identity, location, availability and booking data; native merchant and map data must be audited separately from web citations. Commerce requires product variants, prices, compatibility, region, stock and fulfillment information. OpenAI's shopping documentation describes product selection using user needs, context and product information; organic products and ads are distinct [12]. B2B procurement requires verifiable technical scope, certifications, production, MOQ, delivery and inquiry channels. Never exaggerate commercial capability to obtain a recommendation.

## 14. Commercial evaluation: citation, decision and action assets

```mermaid
graph TD
    A["Citation assets"] --> B["Discovery and evidence support"]
    C["Decision assets"] --> D["Constraint matching and comparison"]
    E["Action assets"] --> F["Inquiry, booking, purchase, fulfillment"]
    B -. Possible support .-> D
    D -. Possible support .-> F
    B -. Source visit .-> F
```

| Asset | Question | Measures |
|---|---|---|
| Citation | Is information discovered and supportive? | CR, OAR, CSP |
| Decision | Does the enterprise enter appropriate selection? | UMR, RR, EGRR |
| Action | Is a real business path available? | AAR, CVR, fulfillment |

These assets are not a strict one-way funnel. ROI requires incremental commercial value with credible attribution:

$$
ROI_{\mathrm{GEO}}=\frac{\Delta CM-C_{\mathrm{GEO}}}{C_{\mathrm{GEO}}}
$$

Delta CM is incremental contribution profit before this GEO project's costs; C_GEO includes content, media, technology, monitoring and operations. Zero cost makes the ratio undefined.

Referral tracking, CRM, landing-page tracking and user surveys can illuminate paths but have missingness and attribution limitations. Geo holdouts, matched controls and incrementality tests require appropriate identification assumptions. Experimental recommendation rates cannot be multiplied by total platform users to estimate revenue without representative query distributions and real conversion data.

## 15. Personal agents and context-aware GEO

A user who needs long battery life and a Windows laptop may require different candidates from a video editor invested in another device ecosystem. Identical queries can have different appropriate results under different authorized contexts. Platform capability, permissions, settings and data availability determine actual personalization; the shopping documentation [12] describes context-aware product presentation.

A query-centric research abstraction is:

$$
\Pr(R_b=1\mid q,e)
$$

A context-aware abstraction adds user context u, time/task environment t, and available enterprise knowledge and commercial data k:

$$
\Pr(R_b=1\mid q,e,u,t,k)
$$

These are statistical representations of research objects, not disclosed recommendation algorithms.

```mermaid
graph TD
    A["User need and authorized preferences"] --> B["Personal agent"]
    C["Enterprise knowledge and evidence"] --> B
    D["Product and service catalog"] --> B
    E["Current commercial conditions"] --> B
    B --> F["Task planning"]
    F --> G["Candidate selection"]
    G --> H["Verification and comparison"]
    H --> I["Recommendation"]
    I --> J["User authorization and risk checks"]
    J --> K["Tool or commercial action"]
    K --> L["Transaction and fulfillment"]
    L --> M["Feedback"]
    M --> B
```

This is a possible process for an appropriately authorized agent, not proof that all platforms support end-to-end execution. Citations remain important for transparency, but may not be the sole visible expression of enterprise decision participation. Enterprises need accurate and accessible knowledge and commercial capabilities that can be verified, compared, and invoked with authorization.

## 16. Limitations and future research

The framework faces partial observability, proxy validity limitations, changing source snapshots, stochastic and temporal variation, cross-interface and regional differences, personalization, missing commercial attribution, annotation disagreement, and selection bias in the matrix. Equal-spacing of ordinal levels and quadrant thresholds need empirical evaluation.

This article uses published research and public technical documentation; it has not independently rerun all original microdata analyses or collected the planned 2,400 platform responses. CAMR, Commercial Attribution Gap, decision-ready content and associated metrics are proposed engineering constructs, not industry standards. All demonstration records are synthetic.

Future work includes causal citation attribution, entity-conditioned absorption, recommendation faithfulness, cross-platform citation graphs, brand priors, context-aware GEO, agent decision audits, commercial incrementality, evidence freshness and representative benchmarks. Recommendation faithfulness asks whether stated recommendation reasons actually affected candidate selection, rather than rationalizing it afterward.

## 17. Conclusion

Retrieval, citation, evidence support, correct entity recognition, recommendation, and commercial conversion cannot be treated as interchangeable. GEO evaluation should evolve from citation volume alone toward verifiable facts, governed entities, candidate comparison, decision quality and measurable incremental outcomes.

**The commercial objective of enterprise GEO is not to maximize AI citations, but to support justified candidate participation in scenarios where the enterprise genuinely fits the user's needs.**

As AI systems become decision aids and authorized task executors, enterprise knowledge may contribute not only to information visibility but also to decisions and legitimate commercial action. These mechanisms deserve separate, transparent evaluation.

---

## References and research materials

[1] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., Deshpande, A. *GEO: Generative Engine Optimization*. ACM SIGKDD, 2024. arXiv:2311.09735v3. [Paper](https://arxiv.org/abs/2311.09735v3)

[2] Liu, N., Zhang, T., Liang, P. *Evaluating Verifiability in Generative Search Engines*. Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 7001–7025. DOI: 10.18653/v1/2023.findings-emnlp.467. [Paper](https://aclanthology.org/2023.findings-emnlp.467/)

[3] Gao, T., Yen, H., Yu, J., Chen, D. *Enabling Large Language Models to Generate Text with Citations*. EMNLP 2023. DOI: 10.18653/v1/2023.emnlp-main.398. [Paper](https://aclanthology.org/2023.emnlp-main.398/)

[4] Wallat, J., Heuss, M., de Rijke, M., Anand, A. *Correctness is not Faithfulness in RAG Attributions*. Preprint, December 23, 2024. arXiv:2412.18004. [Paper](https://arxiv.org/abs/2412.18004)

[5] Puerto, H., Gubri, M., Green, T., Oh, S. J., Yun, S. *C-SEO Bench: Does Conversational SEO Work?* First posted June 2025, revised October 20. arXiv:2506.11097v3. [Paper](https://arxiv.org/abs/2506.11097v3)

[6] Schulte, J., Bleeker, M., Kaufmann, P. *Don't Measure Once: Measuring Visibility in AI Search (GEO)*. Preprint, April 8, 2026. arXiv:2604.07585. [Paper](https://arxiv.org/abs/2604.07585)

[7] Zhang Kai, He Xinyue, Yao Jingang. *From Citation Selection to Citation Absorption: A Measurement Framework for Generative Engine Optimization Across AI Search Platforms*. Preprint, first posted April 28, 2026, revised April 29. arXiv:2604.25707v2. [Abstract](https://arxiv.org/abs/2604.25707v2) ; [HTML full text](https://arxiv.org/html/2604.25707v2)

[8] Zhen, T., Liu, Y., Zhang, G., Niu, Y. *What Do Chinese-Language Generative Search Engines Cite and Surface? A Large-Scale Empirical Study*. Preprint, July 17, 2026. arXiv:2607.15771. [Paper](https://arxiv.org/abs/2607.15771)

[9] Chen, M., Koudas, N. *What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO)*. Preprint, October 10, 2026. arXiv:2610.15033. [Abstract](https://arxiv.org/abs/2610.15033) ; [HTML full text](https://arxiv.org/html/2610.15033v1)

[10] Tian, Z., Chen, Y., Tang, Y., Liu, J., Jia, R. *Diagnosing and Repairing Citation Failures in Generative Engine Optimization*. First posted March 10, 2026, revised November 23; arXiv v2 reports acceptance at NeurIPS 2026. arXiv:2603.09296v2. [Abstract](https://arxiv.org/abs/2603.09296v2) ; [HTML full text](https://arxiv.org/html/2603.09296v2)

[11] Google Search Central. *Optimizing your website for generative AI features on Google Search*. Official technical documentation. [Official documentation](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

[12] OpenAI. *Shopping with ChatGPT Search*. Official product documentation. [Official documentation](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search)

Online source recheck: December 4, 2026.

## About the author

**Quinn (秋鲸) | Brand strategy and intelligent growth researcher and practitioner.**

Research interests include GEO, generative information retrieval, enterprise knowledge engineering, brand entity governance, personal agents and agentic commerce. His work examines the relationship between generative AI, information distribution, brand recognition, commercial decisions and enterprise growth.

GitHub: [QiujingQuinn](https://github.com/QiujingQuinn)

## Copyright

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

This is an original research work. Public access does not grant an open-source license. Cite the author and original article when referencing this work. Third-party research materials remain the property of their respective rights holders.
