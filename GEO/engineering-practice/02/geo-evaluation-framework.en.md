# Enterprise GEO Engineering Practice (II): Building a Computable and Reproducible GEO Evaluation Framework

[简体中文](geo-evaluation-framework.md) · **English**

**Author:** 秋鲸 Quinn

## Abstract

Generative engine answers can vary with query wording, product mode, time, and context. A single screenshot of a brand mention or citation records an observation but cannot establish long-term visibility, factual accuracy, or the causal effect of optimization. Building on an enterprise architecture for entity, claim, and evidence governance, this article proposes six evaluation dimensions: visibility, accuracy, citation quality, knowledge coverage, stability, and freshness. It specifies measurement units, denominators, missing-data policies, stratified sampling, human calibration, risk gates, baselines, and controlled comparisons, with a runnable synthetic example. GEO monitoring should function as a measurement system for diagnosis and correction rather than a brand leaderboard. The proposed metrics and examples are engineering designs, not empirical results from commercial platforms or disclosed ranking algorithms.

**Keywords:** GEO; evaluation framework; fact verification; citation support; repeated sampling; causal inference; trustworthy visibility

## 1. Research problem: from screenshots to experimental measurement

An answer to a natural-language query is not a fixed brand ranking. Even with identical wording, model versions, retrieval indexes, search modes, conversation history, region, personalization settings, and generation randomness may affect the output. A screenshot can document an occurrence under particular conditions, but cannot estimate its probability, trend, or intervention effect.

Aggarwal et al.'s KDD 2024 GEO paper investigates content visibility in generative answers and reports improvements of up to approximately 40% under particular experimental conditions [1]. This is not a 40-percentage-point gain in brand mention rate or a guarantee for every enterprise. Enterprises must also examine answer correctness, evidential support, and preservation of important qualifications. A 2026 preprint on repeated measurements investigates variability across runs, wording, and time [5]. A critical survey from the same year emphasizes the multistage and partially observable nature of visibility [6].

This article addresses three questions: how to define computable answer-level metrics; how to conduct comparable observations when external engines cannot be fully controlled; and how to trace anomalous metrics to information assets an enterprise can verify and correct. Reproducibility primarily refers to **reproducibility of the measurement protocol and calculations**, not a guarantee of identical answers from third-party systems.

## 2. Evaluation objects and a shared data contract

[Enterprise GEO Engineering Practice (I)](../01/enterprise-geo-engineering.en.md) introduced the Entity Matrix, Claim Matrix, Evidence Matrix, Query Matrix, Channel Matrix, and Knowledge Hub as a general reference architecture. Rather than redefining these objects, this article adds Observation records and annotation relationships.

```mermaid
flowchart TD
    A[Query Matrix] --> B[Sampling protocol]
    B --> C[External engine observation]
    C --> D[Observation]
    E[Entity Matrix] --> F[Entity and claim validation]
    G[Claim Matrix] --> F
    H[Evidence Matrix] --> I[Citation support validation]
    D --> F
    D --> I
    F --> J[Metrics and risks]
    I --> J
    J --> K[Diagnosis and correction]
    K --> L[Knowledge Hub]
    L --> M[Content and Channel Matrix]
    M --> C
```

*Figure 1. Observation, validation, and correction loop. Published content may influence external engines but is not guaranteed to be indexed, retrieved, or adopted.*

Separate the following statistical objects:

| Object | Measurement unit | Example |
| --- | --- | --- |
| Observation | Result of one scheduled test | Query variant, engine, mode, time, answer |
| Claim instance | Atomic factual assertion in one answer | Battery life with model and test conditions |
| Citation link | Association between one citation and one claim | Whether a cited page supports the battery-life assertion |
| Expected claim | Verified fact appropriate to a question | Defined beforehand by question, version, and market |
| Source group | Traceable original information origin | An original release and its republications in one group |

Deduplicate repeated statements of the same fact within an answer using a predefined rule; count instances across separate answers independently. A citation link is not a URL count: one page may support multiple claims, and a claim may require several sources jointly.

Valid answers include normal answers, explicit no-result responses, and refusals. Record timeouts, system failures, and unexecuted tests separately. Do not treat unobservable citations as zero citations. Every ratio requires its numerator, denominator, applicable population, and reason for missing data. A zero denominator yields N/A. Also report planned and completed runs and failure rates to prevent selective exclusion of unfavorable samples.

## 3. Six-dimensional evaluation framework

| Dimension | Core question | Example metrics |
| --- | --- | --- |
| Visibility | Does the entity appear, and in what role? | MR, weighted visibility, explicit recommendation rate |
| Accuracy | Are the factual assertions correct? | FA, unknown rate, severe error count |
| Citation | Do displayed citations support the associated facts? | Citation presence, CSR, ECC |
| Coverage | How well are user needs and expected facts covered? | CR, Query Coverage |
| Stability | How does performance vary under fixed or changing conditions? | Repeated-run distributions, variant differences, temporal drift |
| Freshness | Do facts and answers reflect the currently applicable versions? | Overdue review rate, outdated answer rate |

These dimensions are related but not interchangeable. Visits, leads, and conversions belong to a separate outcome layer; they are not substitutes for answer quality.

## 4. Visibility: distinguish mentions, descriptions, and recommendations

Let $N$ be the number of valid answers and $m_i$ indicate whether answer $i$ explicitly mentions the target entity (1 if yes, otherwise 0).

$$
MR=\frac{\sum_{i=1}^{N}m_i}{N}
$$

For example, 126 mentions in 200 valid answers yield an MR of 63%. Entity recognition should account for aliases, ownership, context, and disambiguation, rather than string matching alone. Report branded queries and unbranded discovery queries separately.

To characterize the manner of appearance, predefine an ordinal code: 0 for absent, 1 for a list or passing mention, and 2 for a substantive description. Assess correctness separately under Accuracy. Recommendation roles need independent labels: explicit recommendation, conditional recommendation, neutral comparison, negative recommendation, or indeterminate. Measure explicit recommendation rate only on recommendation-eligible queries. Negative exposure or mechanical repetition in a branded query must not be interpreted as endorsement. The explicit recommendation rate is the number of eligible valid answers explicitly recommending the target divided by all eligible valid answers; report conditional and indeterminate labels separately.

Map appearance levels to predefined weights $w_i\in[0,1]$ and compute weighted visibility:

$$
WV=\frac{1}{N}\sum_{i=1}^{N}w_i
$$

For example, use 0, 0.5, and 1. This is an enterprise-defined observation code, not the original visibility function in [1] or an engine ranking factor. Freeze weights before sampling rather than selecting favorable weights afterward.

## 5. Accuracy: fact verification and uncertainty

Decompose answers into verifiable atomic assertions and compare them with verified Claim versions and Evidence appropriate to the observation date. Enterprise statements are not automatically independent facts, and assertions missing from the knowledge base are not automatically false.

| Judgment | Meaning | Category |
| --- | --- | --- |
| Correct | Entity, predicate, value, and required qualifiers are correct | T |
| Incorrect | Sufficient contrary evidence, including wrong entity or essential conditions | F |
| Outdated | Historical information misrepresented as current | F (with freshness tag) |
| Unsupported | Available verification material is insufficient | U |
| Ambiguous | Statement or entity cannot be reliably disambiguated | U |

Correctly dated historical information is not Outdated. Conflicting reference evidence should remain U pending review. An answer with no factual assertions about the target entity does not automatically receive 100% accuracy.

Let $T,F,U$ be the counts of correct, incorrect, and indeterminate claim instances, consistent with Part I:

$$
FA=\frac{T}{T+F},\qquad UR=\frac{U}{T+F+U}
$$

Also report decision coverage $(T+F)/(T+F+U)$. With seven correct, one incorrect, and two indeterminate claims, FA is 87.5% and UR is 20%. This does not mean 87.5% of all claims were verified. A conservative confirmed-correct proportion can be reported as $T/(T+F+U)=70\%$. Interpret these ratios together.

High-impact claims, such as incorrect certification or major safety assertions, require severity labels and underlying evidence. Numerous low-risk correct facts must not dilute a severe error.

## 6. Citation: from source display to evidential support

Liu et al.'s historical evaluation of four generative search systems found full citation support for 51.5% of generated sentences, and support for the associated sentence in 74.5% of citations [2]. These are citation-verifiability findings in that sample, not the current factual accuracy of all systems. The ALCE benchmark also evaluates correctness and citation quality separately [3].

### 6.1 Citation presence and target sources

Let $N_c$ denote valid answers for which citation functionality is observable, $n_c$ the number displaying at least one citation, and $n_d$ the number citing at least one predefined target source:

$$
CIR=\frac{n_c}{N_c},\qquad TSR=\frac{n_d}{N_c}
$$

Predefine the target-source set and rules for domain normalization, redirects, and republication. CIR measures citation display; TSR measures target-source appearance. Neither proves retrieval of all pages or adoption of an enterprise-specified fact.

### 6.2 Citation support rate and answer-level evidence coverage

Following Part I, classify observable citation–claim links as sufficient support $S$, insufficient support $B$ (including partial support, contradiction, or irrelevance), or indeterminate $U_c$:

$$
CSR=\frac{S}{S+B},\qquad CUR=\frac{U_c}{S+B+U_c}
$$

CSR is this article's Citation Support Rate, related to citation precision research but not necessarily identical in units or rules. Individual sources may provide only partial support while jointly supporting a complete claim.

Let $C_a$ count factual instances requiring evidence in citation-observable answers and $C_s$ count those sufficiently supported by displayed citations, including joint support:

$$
ECC=\frac{C_s}{C_a}
$$

Claims requiring evidence without citations remain in the denominator. Inaccessible citations cannot count as confirmed support; report pending verification separately. ECC is confirmed displayed-evidence coverage, not a judgment about hidden sources. Citation support does not guarantee objective truth: verify source quality and freshness independently.

When both CSR and ECC are measurable, an optional harmonic mean can serve as an internal summary:

$$
CQ=\frac{2\,CSR\,ECC}{CSR+ECC}
$$

If both are zero, define CQ as zero; if either is unmeasurable, CQ is N/A. This is not the standard classification F1 or a literature-mandated GEO metric. With CSR of 100% and ECC of 20%, CQ is approximately 33.3%, compared with an arithmetic mean of 60%.

Evaluate source authority in relation to the specific fact type. Measure diversity by original source groups rather than domains or republication counts. More sources do not necessarily imply stronger evidence.

## 7. Coverage: from claim recall to real user needs

### 7.1 Answer-level core claim recall

Let $G_i$ be the predefined expected claims for observation $i$ and $H_i$ the correctly expressed claims in the answer. Use the micro-average from Part I:

$$
CR=\frac{\sum_i|G_i\cap H_i|}{\sum_i|G_i|}
$$

Three correctly expressed claims out of five expected yield 60%. Incorrect statements and keyword-only matches do not count. Expected facts must fit the question, product version, and market; not every answer needs every brand selling point. Queries without expected facts are inapplicable. CR measures answer-level claim coverage, not retrieval Recall@k.

Micro-averaging gives greater influence to questions with many expected facts. Also consider macro-averages with equal weight per core Query or Intent, so a few complex questions do not dominate results.

### 7.2 Query Coverage and intent coverage

The number of queries is not a coverage rate. Define a core question set $Q$ grounded in actual user needs, with an explicit coverage criterion (e.g., compliant, complete, valid factual answers and evidence, or an appropriate clarification path). Let $a_q$ indicate whether the criterion is met and $v_q$ be the predetermined demand weight:

$$
QC=\frac{\sum_{q\in Q}v_q a_q}{\sum_{q\in Q}v_q}
$$

With equal weights, covering eight out of ten core questions yields 80%. Intent Coverage requires its own intent set, aggregation threshold, and weights; do not mix intent and query counts.

Build a Query Set from search analytics, internal search, customer service, sales inquiries, user research, and public questions. Validate AI-assisted expansions manually. Separate branded, unbranded discovery, comparison, price, risk, usage, and after-sales intents. Variants should preserve intent, entity scope, and constraints. “Is brand A reliable?” and “Which is more reliable, A or B?” should be treated as different questions, not simple paraphrases.

## 8. Stability: distributions, repetition, and uncertainty

For a fixed core question, variant, engine, mode, and time window, perform $r$ repeated runs and estimate mention probability $\hat p=\sum_j m_j/r$. The empirical dispersion of a binary variable is:

$$
\sigma_m=\sqrt{\hat p(1-\hat p)}
$$

Seven mentions in ten runs yield $\hat p=0.7$ and $\sigma_m\approx0.458$. This describes dispersion of individual observations, not the standard error of the mean. Both persistent absence and persistent presence have zero dispersion. Low variation is not high quality. Report mention rate, factual accuracy, sample size, and uncertainty for repeated runs; optionally compare entity or claim sets across answers.

For two deduplicated target claim sets $A$ and $B$ from repeated answers to the same Query, Jaccard similarity describes consistency:

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

If both sets are empty, report N/A and separately record the empty-answer proportion. Consistency does not establish correctness.

For comparable metrics $p_t$ across $K$ fixed time windows, report the mean and sample standard deviation:

$$
\bar p=\frac{1}{K}\sum_{t=1}^{K}p_t,\qquad s_t=\sqrt{\frac{\sum_{t=1}^{K}(p_t-\bar p)^2}{K-1}}
$$

When $K<2$, the standard deviation is unmeasurable. Equal window weighting is illustrative; predefine whether to weight time windows or valid samples. The coefficient of variation $CV=s_t/\bar p$ is only supplementary when the mean is clearly positive and the ratio scale appropriate. For bounded proportions, also report percentage-point standard deviations, ranges, and time series. Different window sample sizes produce different sampling noise; not all variability reflects engine updates.

### 8.1 Interval estimation and dependence

For independent and identically distributed Bernoulli observations, a Wilson confidence interval may be used [9]. With $z=1.96$ for approximately 95% confidence:

$$
\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}
$$

For 126 out of 200 independent observations, the interval is approximately 56.1%–69.4%. In actual GEO, variants, repeated runs, and windows within an engine are often dependent. Do not treat every record as independent. To infer about a population of core queries, consider cluster resampling by core Query or intervention-assignment unit, preserving variants, engines, and paired time records within clusters; alternatively use a hierarchical model appropriate to the design. Without probability sampling, intervals reflect only the assumed sampling process, not the entire user population.

## 9. Freshness: measuring Digital Fact Debt

Distinguish fact validity from review deadlines. An overdue review does not prove factual incorrectness, and historical facts are not invalid within their applicable periods.

Let $D$ be monitored active Claim versions with review deadlines, and $O$ those overdue and not yet reviewed. Let $N_f$ be answers containing freshness-assessable facts and $n_o$ those misrepresenting at least one outdated fact as current:

$$
OR=\frac{O}{D},\qquad OAR=\frac{n_o}{N_f}
$$

Seventy overdue incomplete reviews among 1,000 active records with review deadlines yield 7%; 18 outdated answers among 200 assessable answers yield 9%. Also report active facts without review deadlines and answers whose freshness cannot be determined. A 93% timely-review rate cannot be called 93% factual truthfulness.

For dynamic facts such as price, inventory, certification, and product versions, retain effective dates, markets, observation times, and evidence dates. Evaluate historical answers against the fact baseline applicable at observation time. Distinguish controlled-content correction time from recovery time in external answers.

## 10. Evaluation governance: hard gates and optional composite scoring

Prefer a six-dimensional dashboard over a single GEO Score. If management needs a composite, define normalized quality measures $x_k\in[0,1]$ (higher is better) and nonnegative weights $\alpha_k$ within the same scope:

$$
CS=\sum_{k=1}^{K}\alpha_k x_k,\qquad \sum_{k=1}^{K}\alpha_k=1
$$

For example, after passing risk gates, weight MR, CR, and CQ by 0.3, 0.4, and 0.3. Values of 0.6, 0.8, and 0.5 yield 0.65. This is an internal management illustration, not a universal GEO score. Low variance must not be converted directly into high quality; negative freshness metrics require an explicit reverse transformation. Do not silently replace missing dimensions with zero or redistribute weights: mark the result N/A or use a predefined comparable subpanel. Report sensitivity to weights and all components.

Multiplication is not inherently more reasonable: measures may be dependent and have different denominators. A product can be interpreted as a joint success probability only with suitable conditional-probability definitions; otherwise it is an arbitrary penalty function. Prefer non-compensatory gates for severe risks.

```mermaid
flowchart TD
    A[Valid observations and evidence] --> B{Key risks fully reviewed}
    B -->|No| C[Pending review]
    B -->|Yes| D{Severe error or violation}
    D -->|Yes| E[Risk handling and correction]
    D -->|No| F{Predefined minimum quality met}
    F -->|No| E
    F -->|Yes| G[Report six dimensions and optional score]
```

*Figure 2. Evaluation logic with risk gates first.*

Gates may include severe errors, missing critical evidence, minimum accuracy, maximum indeterminate rates, and minimum valid sample sizes. Define them beforehand according to sector risk, regulation, sample size, and responsibility. For example, FA of at least 95% is a configurable illustration, not a standard requirement. Zero observed severe errors do not establish zero true risk. The Chinese association standard T/CAPT 026—2026 provides contextual guidance on trustworthy dissemination and information ecosystem governance [8], not the source of these formulas or thresholds.

## 11. Reproducible observation protocol and human calibration

### 11.1 Sampling design

Let $Q,V,E,R,T$ be the number of core questions, total expressions per question (including the original), engine–mode combinations, repeated runs per combination, and time windows. In a balanced full-factorial design:

$$
N_{plan}=Q\times V\times E\times R\times T
$$

With 100 questions, three expressions, five engine–mode combinations, three repetitions, and four windows, there are 18,000 planned runs. This is not the count of valid or statistically independent observations, nor a recommended fixed sample size. In unbalanced designs, sum scheduled runs across combinations.

| Protocol field | Required records |
| --- | --- |
| Query and variant | Stable IDs, wording, intent, demand source, market, language |
| Engine and mode | Product/interface, visible model version, search settings; unknown if not available |
| Session | New session, account environment, context, personalization, region; note uncontrolled factors |
| Run | observation_id, repetition, timestamp, scheduling batch, execution status |
| Gold | Applicable Claim and Evidence versions, qualifiers, expected claim set |
| Annotation | Rubric version, evaluator version, review status, citation evidence locator |

Establish the fixed test set before intervention, retaining held-out validation queries not used for optimization. Test engines in randomized or balanced order within comparable time windows whenever possible. Stratify reporting by engine and mode; do not assume APIs and consumer interfaces offer identical capabilities. Run tests only within permitted access, rate limits, and authorization.

### 11.2 LLM-as-a-Judge and human validation

ARES evaluates context relevance, answer faithfulness, and answer relevance in RAG, combining human annotations with prediction-powered inference (PPI) to address automated evaluation error [4]. External GEO rarely exposes complete retrieval context, so true retrieval relevance or faithfulness to hidden context cannot be directly calculated. Evaluate displayed citations and factual assertions instead, specifying the observable scope.

```mermaid
flowchart TD
    A[Raw answers and citations] --> B[Automated entity and claim extraction]
    B --> C[Rule checks and evidence matching]
    C --> D[Model-assisted semantic judgment]
    D --> E[Stratified human audit]
    D --> F[Review every high-risk claim]
    E --> G[Adjudication and error estimation]
    F --> G
    G --> H[Freeze annotations and calculate metrics]
```

*Figure 3. Semi-automated evaluation pipeline.*

Audit across engines, intents, risk levels, and automatic judgment classes rather than only suspicious answers. If sampling probabilities differ, use appropriate weights to estimate population error. Review critical claims manually and predefine audit size and adjudication rules; a fixed 10% sample is not universally sufficient. Report double-annotation agreement, confusion matrices, automatic labeling bias, and accuracy against a human reference. Automated extraction can omit claims, so review raw answers rather than just extracted items. PPI is a specific statistical method; a human audit alone does not constitute PPI.

## 12. Baselines, controls, and causal boundaries

For comparable metrics $p_0,p_1$, report absolute and relative changes:

$$
\Delta=p_1-p_0,\qquad R_{change}=\frac{p_1-p_0}{p_0}\quad(p_0>0)
$$

A mention rate rising from 40% to 50% increases by 10 percentage points, or 25% relative to baseline. If the metric is a custom score, report score change, not AI recommendation growth. Relative change is N/A for a zero baseline.

To estimate incremental content effects, prefer randomized assignment where feasible. Otherwise preselect a comparable control group and observe multiple periods. The two-group, two-period difference-in-differences (DiD) estimator is:

$$
\widehat{\tau}_{DID}=(p_{T,post}-p_{T,pre})-(p_{C,post}-p_{C,pre})
$$

| Synthetic example | Before | After | Change |
| --- | ---: | ---: | ---: |
| Optimized group | 40% | 60% | +20 pp |
| Control group | 42% | 50% | +8 pp |

The DiD point estimate is +12 percentage points. This is a difference in changes. Causal interpretation requires credible identification assumptions, including parallel trends without intervention, no material spillovers or anticipation, stable sample composition, and no differential concurrent shocks [7]. Similar pre-intervention trends do not prove those assumptions. Site-wide updates, index changes, and shared content can contaminate controls. Assign interventions at page, entity, or intent-group levels as appropriate to potential interference; record news events and model changes, and estimate uncertainty at the assignment-unit level. If the assumptions are not credible, report an associated improvement rather than a causal increment.

## 13. From metric engine to diagnostic system

Separate scheduling, observation collection, annotation and validation, metric computation, and diagnosis:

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

*Figure 4. Reference monitoring pipeline.*

Store Observation, Claim Annotation, Citation Link, and Gold Snapshot separately to avoid duplicated denominators from one-to-many joins. The following observation metadata is fictional; no actual service was called.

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

The dashboard should also retain Entity identification errors, knowledge-base evidence completeness, intent coverage, risk incidents, and correction latency as diagnostic indicators. Business referrals, leads, and conversions should be reported separately with their attribution rules; a rise in MR is not evidence of revenue growth.

Distinguish observed symptoms from hypothesized causes:

| Symptom | First checks | Not directly inferable |
| --- | --- | --- |
| Brand absent | Query relevance, entity matching, public accessibility | No retrieval occurred |
| Incorrect brand description | Fact baseline, ambiguity, conflicting sources, qualifiers | A specific page caused the error |
| Correct answer without target citation | Citation functionality, source display, evidence fit | A specific page was not used |
| Citation does not support claim | Citation locator, version, individual or joint evidence | Known internal generation process |
| Repeated outdated information | Versions, expired content, republications, verifiable caches | Immediate recovery after correction |

Enterprise-controlled RAG can use authorized retrieval logs to diagnose stages. Internal paths of external engines are generally not fully observable. Preserve original evidence and alternative explanations rather than treating hypotheses as root causes. Follow authorization, privacy, and access-control requirements in storage; publish only permitted de-identified samples.

## 14. Runnable synthetic calculation example

The following Python 3 code uses only the standard library and covers core ratios, missing values, citation summary, Wilson intervals, and DiD. All data are fictional; no commercial platform sampling was performed. Counts are aggregated for illustration; production systems should derive them from observation and annotation records.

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

| Metric | Synthetic result |
| --- | ---: |
| MR | 63.0% |
| FA / UR | 87.5% / 20.0% |
| CSR / CUR | 80.0% / 9.1% |
| ECC / CQ | 60.0% / 68.6% |
| CR / QC | 60.0% / 80.0% |
| OR / OAR | 7.0% / 9.0% |
| Wilson interval (independent-observation assumption only) | 56.1%–69.4% |
| DiD point estimate | +12 pp |

The denominators belong to different statistical objects. These illustrative counts are not one complete record-level dataset and cannot establish correlations across metrics. The interval illustrates independent observations only; it cannot substitute for uncertainty estimates under clustered sampling.

## 15. Limitations and conclusion: Trustworthy Visibility

Information may be omitted, misattributed, or semantically altered as it passes from enterprise facts and published content through retrieval and context selection to answers. This can be understood as information transmission loss. Without retrieval logs and suitable conditional probability estimates, however, multiplying knowledge quality, retrieval probability, and answer quality does not establish measurable overall transmission efficiency.

The six-dimensional framework is a public engineering reference design. It does not report actual client experiments, cross-platform controlled outcomes, or empirical annotation reliability. Engine opacity, sample representativeness, missing ground truth, evaluator bias, and external changes limit generalization. Measurement also does not establish business growth: visits, leads, and conversions require independent attribution and incremental evaluation.

**Trustworthy Visibility** summarizes this article's evaluation objective: understand not only whether the target entity appears, but whether the answer is correct, evidence supports it, user-relevant facts are covered, and results are stable and current. This is an analytical term, not a claim of a standardized metric or of first coinage.

Part I discussed maintainable fact and evidence infrastructure. This article links those assets to observation, validation, metrics, diagnosis, and correction. Enterprises need measurement systems whose results can be recomputed, explained, compared, and revised, not a screenshot or an untraceable composite ranking.

## References

[1] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. (2024). GEO: Generative Engine Optimization. *KDD 2024*, 5–16. [DOI](https://doi.org/10.1145/3637528.3671900) · [arXiv](https://arxiv.org/abs/2311.09735)

[2] Liu, N. F., Zhang, T., & Liang, P. (2023). Evaluating Verifiability in Generative Search Engines. *Findings of EMNLP 2023*, 7001–7025. [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.467/)

[3] Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling Large Language Models to Generate Text with Citations. *EMNLP 2023*. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.398/)

[4] Saad-Falcon, J., Khattab, O., Potts, C., & Zaharia, M. (2024). ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems. *NAACL 2024*, 338–354. [ACL Anthology](https://aclanthology.org/2024.naacl-long.20/)

[5] Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't Measure Once: Measuring Visibility in AI Search (GEO). *arXiv preprint*. [arXiv:2604.07585](https://arxiv.org/abs/2604.07585)

[6] Martinez, O. (2026). Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026). *arXiv preprint*. [arXiv:2607.14035](https://arxiv.org/abs/2607.14035)

[7] World Bank DIME Analytics. Development Research in Practice: The DIME Analytics Data Handbook, Research Design for Impact Evaluation. [Methodological guidance](https://worldbank.github.io/dime-data-handbook/design.html)

[8] 中国新闻技术工作者联合会. (2026). 生成式引擎优化（GEO）可信信息传播与信息生态治理规范. T/CAPT 026—2026. [National group standard registry](https://www.ttbz.org.cn/standardDetail.html?id=8617629717344255b65b44426dc77ce8)

[9] NIST/SEMATECH. e-Handbook of Statistical Methods, Confidence Intervals for Proportions. [Methodological guidance](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

---

Copyright: © 2026 秋鲸 Quinn. Third-party materials remain the property of their respective rights holders. No additional rights beyond the applicable repository license are granted.
