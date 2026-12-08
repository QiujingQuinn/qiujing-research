# Qwen GEO during Double 11 2026: From Semantic Product Retrieval and Fact Governance to AI Shopping, Commerce Enablement, and Incremental ROI

**Author: Quinn (秋鲸)**

[中文](./qwen-commerce-geo.md)

## Abstract

The integration of the Qwen app with Taobao and Tmall introduces a setting for generative engine optimization (GEO) that differs from web citation. Double 11 in 2026 provides a window into product discovery, natural-language constraints, product comparison, transaction services, and merchant-facing agents. Drawing on public platform disclosures, Taobao search and recommendation research, and generative search citation studies, this article builds on Claim–Evidence, entity governance, CAMR, and multimodal fact consistency (MFC) from the enterprise GEO engineering and generative AI retrieval and recommendation research series, and adapts the product governance and incremental measurement framework from the Doubao Double 11 GEO study to Qwen and Taobao.

Three questions guide the study: how to govern product entities and dynamic offers so that complex shopping requirements can be represented and matched accurately; how to evaluate recommendations without access to the full internal candidate set; and how to distinguish channel attribution, advertising performance, merchant-agent efficiency, and causal incrementality from organic AI recommendations. The article provides an eight-stage diagnostic framework, an SKU fact record, a stratified query benchmark, a controlled evaluation design, metrics, and executable Python examples. It is a public-source analysis and engineering methodology study, not a new native Qwen experiment or a study of actual merchant order data. Simulations validate computation only, not commercial returns.

**Keywords:** GEO; Qwen; Taobao and Tmall; Double 11; AI shopping; semantic retrieval; generative re-ranking; product entity; offer; CAMR; query benchmark; incremental ROI; agentic commerce

## 1. Research questions and foundations

Conventional e-commerce search already uses semantic retrieval and recommendation. Generative AI extends it by integrating natural-language interaction, requirement clarification, comparative explanations, and transaction services rather than simply replacing product listings. Consider a hypothetical query: “For Double 11, my budget is around RMB 3,500. I have a cat and want a robot vacuum with good anti-tangle performance, preferably automatic dust collection and mop self-cleaning, and convenient maintenance. How should I choose?”

| Dimension | Example requirement |
| :--- | :--- |
| Category and task | Robot vacuum; compare and choose |
| Budget and timing | Around RMB 3,500; Double 11 |
| Scenario | Pet hair; household with a cat |
| Primary need | Anti-tangle performance |
| Feature preferences | Automatic dust collection; mop self-cleaning |
| Service and experience | Convenient maintenance |

“Around” is not a strict ceiling, and “preferably” is not a mandatory feature. Preserve the original wording, distinguish hard constraints, soft preferences, and transaction constraints, and seek user clarification where necessary. This query is illustrative, not a native platform observation.

This article builds on [Claim–Evidence and RAG](../../GEO/engineering-practice/01/enterprise-geo-engineering.en.md), [computable evaluation](../../GEO/engineering-practice/02/geo-evaluation-framework.en.md), the [GEO Identity Layer](../../GEO/engineering-practice/03/geo-identity-layer.en.md), [entity governance](../../GEO/engineering-practice/04/entity-governance-system.en.md), [CAMR](../../GEO/retrieval-and-recommendation/01/ai-citations-and-recommendations.en.md), [MFC](../../GEO/retrieval-and-recommendation/02/doubao-multimodal-geo.en.md), and [Doubao commerce GEO](../01/doubao-commerce-geo.en.md). Its additional contribution is the adaptation of technical evidence, SKU/offer constraints, screen context, and commercial attribution to Qwen's product-listing ecosystem rather than the creation of incompatible general metrics.

## 2. Double 11 2026: platform capabilities and denominators

### 2.1 Timeline

| Date | Traceable public information | Source and evidential boundary |
| :--- | :--- | :--- |
| 2025-10-16 | Taobao and Tmall AI search, recommendation, and shopping upgrades | Media coverage of a launch event [1] |
| 2026-05-11 | Qwen app connected to Taobao and Tmall catalog; Qwen shopping assistant launched in Taobao | Group announcement [2] |
| 2026-10-13 | Qwen Go experience application opened; reported price-protection test | Media report [3] |
| 2026-10-14 | Qwen Office e-commerce edition entered invitation testing | Xinhua report [4] |
| 2026-10-15 | Double 11 presale began | Group announcement [5] |
| 2026-10-20 | Main sale began; Qwen announced a phased screen-sharing shopping companion | Group announcement and official social account [5][6] |
| 2026-11-11 | Campaign concluded | Media retrospective of November 17 [7] |

Publication and announcement dates do not necessarily establish the first deployment date. Invitation testing or phased rollout does not establish availability for every account. Announced shopping, order, logistics, and after-sales capabilities do not imply that all transactions can proceed without user confirmation.

### 2.2 Three distinct catalog and campaign measures

| Measure | Reported value | Population |
| :--- | ---: | :--- |
| AI product understanding and organization in 2025 | Approx. 2 billion | Taobao and Tmall search and recommendation upgrade [1] |
| Connected products in May 2026 | Over 4 billion | Taobao and Tmall catalog accessible through Qwen [2] |
| Products participating in Double 11 2026 | 72 million | Campaign participation [5] |

The 2025 launch also reported a 20-percentage-point improvement in complex semantic search relevance, a 10% increase in recommendation-feed clicks, and a 12% increase in merchant advertising ROI [1]. These reported search, recommendation, and advertising measures were not independently audited here and cannot be repurposed as organic Qwen recommendation effects. The 2026 campaign announcement reported more than one million participating brands [5]. Participation is not actual AI exposure, a deduplicated SKU count, or AI-attributed transactions. The campaign retrospective likewise primarily reports platform-wide results [7]. This review found no public data sufficient to calculate independent organic Qwen GMV or causal incrementality during Double 11.

## 3. Technical foundations: retrieval, re-ranking, and citation

### 3.1 Disclosed Taobao mechanisms and semantic retrieval

Taobao's algorithm disclosure describes search intent recognition, candidate retrieval and ranking, and personalization and diversity in recommendation [8]. Its scope and tasks do not establish the full technical implementation of the Qwen shopping assistant. Cosine similarity illustrates one common approach to vector retrieval:

```math
\cos(q,p)=\frac{q\cdot p}{\lVert q\rVert_2\,\lVert p\rVert_2}
```

Here $q$ and $p$ are nonzero query and product vectors. This is a mathematical definition, not Qwen's ranking function. Semantic similarity cannot replace verification of hard constraints such as a budget ceiling or mandatory automatic dust collection for a specific SKU.

### 3.2 List-level generative re-ranking

Meng et al. propose SORT-Gen, combining ordered regression and generative list selection to handle multiple objectives and diversity. The abstract reports online experimental improvements of +4.13% CLCK and +8.10% GMV for Taobao's Baiyibutie (Ten Billion Subsidies) scenario [9]. This supports the use of list-level optimization in some Taobao applications, not adoption of SORT-Gen by Qwen or a Qwen Double 11 growth estimate. A merchant-side hypothesis is that products meeting similar requirements may still be displayed differently because of candidate complementarity, price, and preferences.

### 3.3 GEO studies and limits of transfer

| Study | Research implication | Unsupported conclusion |
| :--- | :--- | :--- |
| Aggarwal et al., GEO [10] | Test generative answer visibility as a black box | Visibility equals transactions |
| Chen and Koudas, 2026 preprint [11] | Examine semantic matching, retrieval, and model knowledge | Explained variation equals Qwen weights |
| Ahrefs, 2026 industry study [12] | Distinguish structured-data governance from causal citation effects | Schema guarantees recommendations |

Chen and Koudas examine 158,099 answers and 468,037 citations across two 90-day windows. In their ChatGPT retrieval analysis, retrieval factors and page properties account for approximately 32% and 2.8% of within-site citation variation, respectively [11]. The preprint concerns web citation, not Taobao product retrieval. After observing about 6 million URLs, Ahrefs compared 1,885 pages adding JSON-LD with approximately 4,000 matched controls. Matched DiD estimates were -4.6% for Google AI Overviews, +2.4% for AI Mode, and +2.2% for ChatGPT; the latter two were statistically indistinguishable from zero [12]. This was not an experiment on e-commerce SKU attributes.

The E-GEO study by Bagga et al. supplies a public benchmark of long-form shopping queries and relevant listings and compares listing rewrites and generative ranking [16]. Its controlled candidate-ranking tasks do not reproduce native Qwen retrieval or directly measure incremental orders. It provides a closer e-commerce reference for the stratified benchmark here; this article neither reproduces its results nor claims a new universal ranking rule.

Following CAMR, record citation, observable fact absorption, brand or product mention, and explicit recommendation separately. Observable evidential support does not establish internal causal reliance. When native product cards lack public citations, citation and absorption should be marked unobservable rather than zero. Long-term brand knowledge and dynamic product facts also require separate governance.

## 4. Eight-stage merchant-side diagnostic model

Following the Doubao Double 11 GEO study, these are merchant-side diagnostic layers rather than an internal platform pipeline. Stages may run in parallel, revisit earlier steps, or remain unobservable; transaction cards can appear without textual recommendations.

```mermaid
flowchart TD
    Q["Query"]
    I["Intent and constraints"]
    E["Product entity and SKU"]
    C["Candidate retrieval"]
    V["Facts and evidence"]
    R["Comparison and recommendation"]
    T["Commerce entry and offer"]
    M["Measurement"]
    Q --> I
    I --> E
    E --> C
    C --> V
    V --> R
    R --> T
    T --> M
    M -.-> Q
```

Figure 1. Conceptual diagnostic relationships; arrows do not establish internal execution order.

| Layer | Research question | Inspectable object |
| :--- | :--- | :--- |
| Query | What task does the user express? | Original query and context |
| Intent | What constraints and preferences apply? | Audience, scenario, budget |
| Entity | Which product is involved? | Brand, model, SKU |
| Candidate Retrieval | Which candidates might match? | Information availability; full internal set generally unobservable |
| Evidence | Are key facts supported? | Specifications, manuals, reviews, timing |
| Recommendation | Is there an explicit recommendation? | Text, rationale, comparisons |
| Commerce | Can subsequent actions be completed? | Card, offer, price, stock, after-sales service |
| Measurement | How can performance be evaluated and improved? | Sampling, factual errors, orders, incrementality |

Requirement matching, evidence reliability, price, preferences, availability, and diversity can serve as diagnostic dimensions, without assigning unverified fixed algorithmic weights. Absence from a recommendation does not establish absence from retrieval, demotion, or a penalty.

## 5. Hypothetical case: a RMB 3,500 robot vacuum

All products and figures below are simulated, not real listings or platform observations.

| Dimension | A | B | C |
| :--- | :--- | :--- | :--- |
| Promotional price (RMB) | 3499 | 2999 | 3699 |
| Anti-tangle | Yes | Yes | Yes |
| Automatic dust collection | Yes | No | Yes |
| Mop self-cleaning | Yes | Yes | Yes |
| Pet-scenario documentation | Complete | Limited | Complete |
| Maintenance documentation | Detailed | General | Detailed |

If RMB 3,500 is a hard ceiling, C fails; if it is indicative, C may be considered with an explanation of the price difference. If automatic dust collection is mandatory, B fails. A meets more explicit conditions in this table, but the fields do not establish that the platform must recommend it first.

| Hypothesis for non-recommendation | Check and test |
| :--- | :--- |
| Weak requirement expression or matching | Verify features and scenarios; vary one constraint and repeat |
| Model or SKU confusion | Check variant, docking station, and actual listing |
| Inconsistent dynamic offer | Verify coupon eligibility, inventory, time, and region |
| Competitive differentiation and evidence | Compare real specifications, experience, and independent evidence |
| Brand knowledge differences | Compare brand conditions while controlling product facts |
| Result instability | Fix entry point and account state; repeat across time |

These are falsifiable diagnostic hypotheses, not established causes of non-recommendation.

## 6. Product knowledge engineering and dynamic offers

Distinguish Product (product entity), Variant/SKU (sale variant), and Offer (seller, price, availability, and fulfillment terms). A model may have different bundles or sellers; specifications and promotional facts also have different lifecycles. The following JSON is an internal governance example, not an official Taobao interface specification. Identifiers, prices, and evidence locators are fictional.

```mermaid
flowchart TD
    P["Product entity"]
    S["Variant or SKU"]
    F["Stable facts"]
    O["Dynamic offer"]
    E["Claim evidence"]
    G["Owner and change history"]
    P --> S
    S --> F
    S --> O
    E --> F
    G --> F
    G --> O
```

Figure 2. Conceptual product knowledge governance. Evidence supports stable claims; dynamic offers require time-stamped verification. The model is not a platform schema.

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

Stable facts should be linked to the model and evidence. Dynamic offers should record seller, currency, conditions, and timestamp. Deployment requires authoritative sources, an update owner, validity periods, conflict resolution, and change history. Features of distinct variants must not be merged into unqualified product claims.

Organize information as question, direct answer, supporting specifications and evidence, applicable scenario, and purchase conditions. FAQs should prioritize identity, scenario, variant differences, maintenance, and transaction services. Start with 20–30 genuine frequent questions per key SKU as an operational baseline, not a ranking threshold. Transaction pages, brand documentation, independent reviews, and genuine feedback have different evidential roles, not official source-weight tiers. Correct conflicting facts at their source rather than publishing repetitive articles.

## 7. Query benchmark and merchant implementation

| Query category | Example | Pilot count |
| :--- | :--- | ---: |
| Category discovery | How should I choose a robot vacuum? | 5 |
| Scenario needs | Which robot vacuum suits a household with a cat? | 10 |
| Attribute constraints | Models around RMB 3,500 with automatic dust collection | 5 |
| Competitive comparison | How do models A and B differ? | 5 |
| Transaction intent | How can I get better value during Double 11? | 5 |
| Total | | 30 |

Build genuine questions from audience, scenario, and constraints rather than prompting a specific brand output. Record whether each question came from customer service, search logs, or researcher construction; constructed prompts do not measure search volume. For Chinese consumer interfaces, preserve the same original Chinese queries as experimental inputs even in English-language research; do not mix translated prompts into the benchmark.

| Merchant type | Priority |
| :--- | :--- |
| Small and medium merchants | 1–3 key SKUs; 20–30 genuine questions; correct facts, then retest |
| Leading brands | Entity registry, cross-channel consistency, competitor comparisons, recommendation share |
| White-label and industrial-cluster sellers | Clear seller identity, stable models, materials, quality evidence, service |
| High-ticket products | Comparison guides, installation, maintenance, consumable costs, after-sales evidence |

A seven-day pilot may use D1 for product and campaign eligibility checks; D2 for SKU/offer governance; D3 for 30 queries and controls; D4 for baseline collection; D5 for fact corrections; D6 for livestream and transaction checks; and D7 for an initial retest. Seven days can establish a pilot, not guarantee statistical significance or sales growth. During campaigns, verify prices and stock daily, retest at scheduled times, and review orders and refunds; formal evaluation requires a sufficient observation window.

## 8. Screen-assisted shopping, Qwen Go, livestreams, and merchant agents

On October 20, 2026, Qwen's official social account introduced a screen-sharing shopping companion for voice questions about reviews, specifications, and comparisons within shopping apps, explicitly describing a phased rollout [6]. This brings page context into assisted shopping but does not establish persistent indexing or organic recommendation weight. Record independent shopping queries without screen context separately from screen-assisted comparisons.

Media coverage of Qwen Go's experience application and a price-protection test [3] illustrates a direction from answers to multi-step service execution. Record authorization, outcomes, failures, and human confirmation; do not generalize trials to universal autonomous payment or service availability. Qwen Office's cross-platform operations, creative production, and ROI analysis tools are merchant-facing productivity capabilities [4], not evidence of an independent organic shopping attribution field.

Livestream operations and AI observations also require separate evaluation. Public sources do not establish fixed Qwen recommendation weights for dwell time, GPM, or broadcast duration.

| Livestream component | Acceptance criterion |
| :--- | :--- |
| Title and featured products | Clear category, truthful selling points, corresponding SKU |
| Demonstration and comparison | Verifiable and variant-specific |
| Promotions and transaction | Coupon conditions, availability, and checkout agree |
| Service | Delivery and returns match actual policy |
| AI observation | Record livestream mention, card availability, and explanation accuracy |

A hypothetical 60-minute session may allocate 0–5 minutes to the theme, 5–15 to selection guidance, 15–30 to demonstrations, 30–40 to variant comparisons, 40–50 to questions, and 50–60 to promotions and service terms. This is a merchant operations template, not a recommendation rule.

## 9. Computable and reproducible recommendation evaluation

### 9.1 Design and records

Test 30 fixed queries separately in the same mode of the Qwen app and the Taobao Qwen shopping assistant. Prespecify five valid new-session samples per query, targeting 150 valid answers per entry point and 300 across both. Record all attempts including failures, and set replacement rules and a retry limit in advance. Do not select successful samples based on recommendation outcomes. Do not pool the two entry points into one recommendation rate.

Retain entry point, version (mark unknown if needed), query_id, original query, run_id, time and region, anonymized account and personalization state, fresh-session/prior-context status, target SKU, offer snapshot, original answer, evidence locator, validity, recommendation/first-choice/card labels, and factual errors. Preserve screenshots and logs only with authorization; anonymize public records. Without platform observations, do not claim native testing.

Prespecify coding: valid non-recommendations remain in the denominator; technical failures and incomplete answers must be recorded separately; an explicit first choice must also be an explicit recommendation. Two annotators should independently label a subset, documenting disagreement and agreement. List position alone does not constitute first choice. Use missing values for unobservable metrics, reporting valid-sample rate, incomplete queries, observable-entry coverage, and verifiable-fact coverage.

```mermaid
flowchart TD
    A["Prespecify query and controls"]
    B["Record baseline"]
    C["Apply documented intervention"]
    D["Repeat matched sampling"]
    E["Code valid answers and facts"]
    F["Compare group changes"]
    G["Review limits and revise"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G -.-> A
```

Figure 3. Prespecified evaluation workflow. Revisions inform the next test cycle rather than retrospectively changing the current benchmark.

### 9.2 Metrics and mathematical definitions

| Metric | Definition |
| :--- | :--- |
| RR | Proportion of valid answers explicitly recommending the target SKU |
| QC | Proportion of completed queries with at least 3 recommendations in the prespecified 5 valid samples |
| FR | Proportion of valid answers explicitly identifying the target as first choice |
| FA | Proportion of verified key facts that are correct |
| CE | Proportion of valid answers with observable entry status displaying a usable transaction entry for the target SKU |
| DiD | Treatment-group change minus control-group change |

**Explicit recommendation rate (RR)**

```math
\mathrm{RR}=\frac{N_{\mathrm{rec}}}{N_{\mathrm{valid}}}
```

**Query coverage (QC)**

```math
\mathrm{QC}=\frac{Q_{\mathrm{covered}}}{Q_{\mathrm{complete}}}
```

**First-choice rate (FR)**

```math
\mathrm{FR}=\frac{N_{\mathrm{first}}}{N_{\mathrm{valid}}}
```

**Fact accuracy (FA)**

```math
\mathrm{FA}=\frac{F_{\mathrm{correct}}}{F_{\mathrm{verified}}}
```

**Commerce entry rate (CE)**

```math
\mathrm{CE}=\frac{N_{\mathrm{usable}}}{N_{\mathrm{observable}}}
```

**Difference-in-differences (DiD)**

```math
\mathrm{DiD}=(\mathrm{RR}_{T,1}-\mathrm{RR}_{T,0})-(\mathrm{RR}_{C,1}-\mathrm{RR}_{C,0})
```

**Variable definitions**

| Symbol | Definition |
| --- | --- |
| $N_{\mathrm{valid}}$ | Number of valid answers |
| $N_{\mathrm{rec}}$ | Number of answers explicitly recommending the target product |
| $N_{\mathrm{first}}$ | Number of answers explicitly identifying the target product as the first choice |
| $Q_{\mathrm{complete}}$ | Number of queries completing all five prespecified valid samples |
| $Q_{\mathrm{covered}}$ | Number of those queries with at least three explicit recommendations |
| $F_{\mathrm{verified}}$ | Total number of verified key facts |
| $F_{\mathrm{correct}}$ | Number of verified key facts that are correct |
| $N_{\mathrm{observable}}$ | Number of valid answers with observable commerce entry status |
| $N_{\mathrm{usable}}$ | Number of those answers displaying a usable target-SKU commerce entry |
| $T$ | Treatment group |
| $C$ | Control group |
| $0,1$ | Pre-intervention and post-intervention windows |
| $\mathrm{RR}$ | Explicit recommendation rate, expressed as a proportion |

A zero denominator returns N/A, not zero. Report completed queries relative to planned queries alongside QC to avoid inflated coverage from missing sampling. Do not select extra runs retrospectively; use only prespecified rounds. Count unverifiable claims separately for FA and report serious safety or compliance errors separately. CE measures entry availability, not clicks or orders. The 3/5 threshold and 30×5 design are pilot parameters, not guarantees of statistical power.

### 9.3 Controls and inference

Use comparable SKUs or staggered implementation with fixed pre/post windows. Record concurrent advertising, discounts, stock, and competition changes. If treatment RR changes from 20% to 35% and control RR from 20% to 25%, DiD is 10 percentage points. Causal interpretation requires evidence of parallel trends, no material differential shocks, stable measurement, and limited interference; competing SKUs may generate spillovers. Repeated answers need not be independent. Account for clustering and uncertainty at appropriate query, date, or account levels; 30×5 is not 150 independent consumers. Without real samples, do not report confidence intervals or significance.

```math
\mathrm{DiD}=(0.35-0.20)-(0.25-0.20)=0.10
```

The following standalone Python 3 example uses only the standard library. All records are synthetic. Pass one entry point, SKU and time window at a time. `round` denotes a prespecified valid sampling slot; failed attempts can be retained under that slot before replacement. `entry=None` and `facts=[]` indicate unavailable evidence; an observable absence is `False`.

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

Actual local execution output (synthetic data):

```text
RR=30%; QC=40%; FR=8%
FA=N/A; CE=N/A; completed=30/30
DiD=10.0 pp
share=40%; ROI=-20%
share=70%; ROI=40%
share=100%; ROI=100%
Boundary tests passed
```

### 9.4 Translating metrics into action

| Observation | Priority check |
| :--- | :--- |
| Brand mention without SKU recommendation | Model mapping, feature constraints, evidence |
| Incorrect SKU recommendation | Fact conflicts, variant recognition, offer status |
| Recommendation without usable purchase entry | Listing availability and account feature access |
| Recommendation improves but orders do not | Clicks, price, conversion, attribution |
| High volatility | Timing, session state, sampling, platform changes |

## 10. Commercial attribution and incremental ROI

### 10.1 Separate three forms of commercial value

Organic AI recommendations, paid advertising, and merchant-agent efficiency require separate accounting. First verify explicit source fields, order mapping, attribution windows, and refund settlement. Without an independent source field, do not classify “other traffic” as Qwen orders; if merchants cannot control platform-generated links, do not assume UTM tags can be added. Even channel attribution does not establish that a purchase would otherwise not have occurred.

```mermaid
flowchart TD
    A["Organic AI recommendations"]
    B["Paid advertising"]
    C["Merchant agent efficiency"]
    D["Observed commerce outcomes"]
    E["Credible counterfactual"]
    F["Incremental contribution"]
    G["Project costs"]
    J["Separate efficiency valuation"]
    H["Incremental ROI"]
    C --> J
    A --> D
    B --> D
    D --> F
    E --> F
    F --> H
    G --> H
```

Figure 4. Attribution and incremental contribution. Paid advertising can affect observed outcomes and must be controlled when estimating organic GEO effects; agent efficiency is valued separately.

### 10.2 Contribution and incrementality

```math
C=R_{\mathrm{net}}-\sum_{i=1}^{m} V_i
```

```math
\Delta C=C_{\mathrm{obs}}-C_{\mathrm{cf}}
```

```math
\mathrm{ROI}_{\mathrm{GEO}}=\frac{\Delta C-K}{K},\quad K>0
```

**Variable definitions**

| Symbol | Definition |
| --- | --- |
| $C$ | Contribution before project cost (distinct from the control-group label in DiD) |
| $R_{\mathrm{net}}$ | Net sales revenue |
| $m$ | Number of variable cost categories |
| $i$ | Variable cost category index |
| $V_i$ | Variable cost in category $i$ |
| $C_{\mathrm{obs}}$ | Observed contribution |
| $C_{\mathrm{cf}}$ | Counterfactual contribution |
| $\Delta C$ | Incremental contribution, which may be negative |
| $K$ | Incremental project cost, which must be positive to calculate ROI |
| $\mathrm{ROI}_{\mathrm{GEO}}$ | Incremental GEO return on investment |

$C$ denotes contribution before project cost. Net sales revenue should exclude refunds, discounts, and similar adjustments under a consistent accounting definition. Variable costs include goods, fulfillment, platform/payment fees, and after-sales service; do not deduct project costs twice. Incremental contribution is the difference between observed contribution and a credible counterfactual, and may be negative. ROI requires a positive project cost.

| Simulated item | Amount (RMB) |
| :--- | ---: |
| Net sales revenue | 100000 |
| Cost of goods | 55000 |
| Fulfillment costs | 8000 |
| Platform and payment fees | 3000 |
| Variable after-sales costs | 2000 |
| Other variable costs | 2000 |
| GEO project cost | 15000 |

Contribution before project cost is RMB 30,000. The following scenarios assume different incremental contribution shares and the same unit contribution for incremental and overall orders. They are sensitivity analysis, not actual attribution estimates.

For this sensitivity analysis only, let $s$ denote the assumed incremental share of contribution $C$.

```math
\Delta C=sC,\qquad \mathrm{ROI}_{\mathrm{GEO}}=\frac{sC-K}{K}
```

| Assumed share | Incremental contribution (RMB) | After project cost (RMB) | ROI |
| ---: | ---: | ---: | ---: |
| 40% | 12000 | -3000 | -20% |
| 70% | 21000 | 6000 | 40% |
| 100% | 30000 | 15000 | 100% |

Break-even incremental contribution is RMB 15,000, corresponding to a 50% contribution share under these assumptions. Real experiments can yield negative incrementality or more complex cost structures; the share model cannot replace a counterfactual estimate. The ROI function accepts signed incremental contribution rather than restricting it to positive effects. Account after refunds mature, considering promotional subsidies, displacement of advertising, and inventory changes.

The break-even condition is as follows (the share formula applies only for positive contribution $C$ in the sensitivity model). The subscript $\mathrm{BE}$ denotes the break-even point.

```math
\Delta C_{\mathrm{BE}}=K,\qquad s_{\mathrm{BE}}=\frac{K}{C}=\frac{15000}{30000}=0.50
```

## 11. Qwen and Taobao versus Doubao and Douyin: shared framework, separate validation

| Dimension | Qwen and Taobao | Doubao and Douyin |
| :--- | :--- | :--- |
| Typical ecosystem foundation | Product listings, search, transactions, after-sales | Content, livestreams, products, transactions |
| Entry points studied | Qwen app, Taobao assistant, screen-assisted shopping | Conversation, product cards, content, livestreams |
| Governance focus | SKU, offer, specifications, comparisons | SKU, offer, video facts, livestreams |
| Shared methodology | Product facts, requirement matching, explicit recommendations, commerce enablement | Product facts, requirement matching, explicit recommendations, commerce enablement |
| Commercial attribution | Verify actual source fields and order data | Public reports in article seven; verify actual merchant fields |

These are differences in research emphasis, not an exhaustive feature matrix or algorithm comparison. Livestream thresholds, advertising rates, data fields, and recommendation weights cannot be transferred across platforms. Both articles share governance and measurement definitions; platform differences require comparable experiments, not ecosystem narratives alone.

## 12. Compliance and further research

Avoid fabricated reviews, false authoritative data, review manipulation, variant confusion, and expired promotions. China's cyberspace regulator included AI data poisoning for malicious marketing in its 2026 enforcement campaign [13]. Internet advertising identifiability guidance and AI-generated content labeling measures may also apply [14][15]. Advertising classification and labeling duties depend on the actual activity and applicable rules. This article does not provide techniques for circumventing platform mechanisms.

Further research should prioritize authorized original Qwen answers and card records, historical product/offer snapshots, identifiable merchant channel data, and controlled commercial contribution data. Test differences between multi-turn preferences, screen-assisted comparison, and independent retrieval. Product API callability must be verified through platform interfaces and user authorization. An internal API does not establish Qwen access, and a prior purchase does not prove a permanent agent default.

## 13. Conclusion

The Qwen–Taobao integration illustrates a path for generative AI to participate in product-listing commerce decisions and services. This study connects product identity, factual evidence, dynamic offers, query experiments, and incremental financial measurement in a single merchant-side diagnostic framework. Its value lies in distinguishing observable phenomena from mechanism hypotheses and converting recommendation questions into governable, repeatable, testable tasks.

GEO should improve the conditions under which products can be discovered, understood, compared, and reasonably selected for genuine needs, rather than making AI repeat a brand name. Recommendations, transaction entries, sales, and incremental contribution require distinct measures. This study has not established specific merchant optimization effects or Qwen's internal algorithmic architecture; subsequent conclusions require actual controls and verifiable evidence.

## References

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

## Research statement

This article is an independent research work by Quinn (秋鲸). The analytical frameworks, experimental designs, and evaluation methods presented here are intended for research and engineering practice. They do not represent official platform algorithms, technical architectures, or guarantees of commercial outcomes. Simulated data are used solely to validate the methodology and do not constitute actual business results.

All rights are reserved for the original content of this article. Rights in cited papers, platform materials, and third-party research findings remain with their respective rights holders.

[Back to series index](../README.md) · [Author profile](https://github.com/QiujingQuinn)

Copyright © 2026 秋鲸 Quinn. All Rights Reserved.
