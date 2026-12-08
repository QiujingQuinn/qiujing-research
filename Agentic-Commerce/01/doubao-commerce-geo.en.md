# Doubao GEO during Double 11 2026: Product Fact Governance, AI Recommendations, Commerce Enablement, and Incremental Growth Measurement

**Author: Quinn (秋鲸)**

[简体中文](./doubao-commerce-geo.md)

## Abstract

During China's 2026 Double 11 shopping festival, the integration of Doubao and Douyin E-commerce brought product cards, live shopping sessions, cross-app coupons, and purchase entry points into conversational shopping. For enterprise generative engine optimization (GEO), the research scope extends beyond information visibility to product discovery, constraint matching, explicit recommendations, and commercial outcomes. Aggregate platform sales growth, AI-channel-attributed orders, and the causal incremental effect of GEO are distinct quantities.

Using public reporting on the 2026 campaign and Doubao shopping as a case study, this article connects foundational GEO and retrieval-to-citation research with the author's earlier Claim–Evidence, entity governance, CAMR, and multimodal fact consistency (MFC) frameworks. It proposes an eight-stage merchant-side diagnostic model, a SKU- and Offer-level governance schema, a repeated-query test design, coordinated livestream and commerce practices, recommendation and query coverage metrics, a control-adjusted comparison, and incremental ROI sensitivity analysis. Executable standard-library Python examples and edge-case tests accompany the metrics.

The original contribution is an engineering bridge between knowledge governance, observable recommendation outcomes, and commercial incrementality—not a reconstruction of Doubao's proprietary ranking algorithms or a claim of guaranteed returns. Public facts, third-party observations, proposed frameworks, synthetic examples, and testable hypotheses are distinguished throughout. No new controlled platform experiment or merchant transaction dataset was collected for this study.

**Keywords:** GEO; Doubao; Douyin E-commerce; Double 11; AI shopping; product entities; offers; CAMR; livestream commerce; queries; incremental ROI; agentic commerce

---

## 1. Research problem: from information discovery to purchase decisions

Shelf-based search, interest-driven feeds, and conversational shopping are complementary discovery routes. A customer may develop interest through video, compare prices in a marketplace, consult AI about constraints, and buy through an existing channel. Merchants therefore need to investigate whether a product enters a relevant comparison and whether a valid commerce entry point supports the resulting decision—not simply whether it ranks in a single channel.

Consider a synthetic query: “For Double 11, I have a budget around CNY 3,500 and two cats. Which robot vacuum handles hair tangling well, preferably with automatic dust collection and mop self-cleaning?” This is an illustrative prompt, not a collected Doubao response.

| Demand dimension | Example constraint |
| :--- | :--- |
| Category and objective | Robot vacuum; compare specific models |
| Budget and timing | Around CNY 3,500; Double 11 |
| Environment | Two cats; pet hair |
| Core requirement | Anti-tangle performance |
| Feature preferences | Automatic dust collection and mop self-cleaning |
| Maintenance preference | Less manual maintenance |

Whether the budget is a hard ceiling or dust collection is mandatory depends on the user's wording and follow-up clarification. The merchant cannot assume either. Three research questions follow: how can product facts support verifiable demand matching; how can recommendations, cards, orders, and genuine incrementality be distinguished; and how can a merchant maintain and repeatedly test the resulting workflow?

International evidence provides context rather than a Chinese market-share estimate. Adobe reported 693.4% year-on-year growth in generative-AI referrals to US retail sites during November–December 2025 [1]. In Gartner's June–July 2025 survey of 377 US consumers, published in 2026, 31% reported spending more time researching because of AI summaries, versus 16% spending less [2]. In a separate August 2026 survey of 1,004 consumers, 34% were very or extremely willing to consult AI for holiday gift suggestions [3]. Referral growth, stated willingness, and incremental transactions are not interchangeable measures.

This study builds on [Claim–Evidence knowledge engineering](../../GEO/engineering-practice/01/enterprise-geo-engineering.en.md), [computable evaluation](../../GEO/engineering-practice/02/geo-evaluation-framework.en.md), the [GEO Identity Layer](../../GEO/engineering-practice/03/geo-identity-layer.en.md), [entity governance](../../GEO/engineering-practice/04/entity-governance-system.en.md), [CAMR](../../GEO/retrieval-and-recommendation/01/ai-citations-and-recommendations.en.md), and [MFC](../../GEO/retrieval-and-recommendation/02/doubao-multimodal-geo.en.md). Its new focus is the measurement interface for offer freshness, purchase enablement, and incrementality, rather than a redefinition of the existing frameworks.

## 2. Double 11 2026: platform facts, product observations, and merchant data

### 2.1 Timeline and evidence status

The following milestones are traceable in public reporting. A report date is not necessarily a deployment date, and a limited observation does not establish general availability.

| Event timing | Publicly reported development | Evidence type |
| :--- | :--- | :--- |
| 2025-10 | Initial product suggestions and shopping links | Retrospective media account [4] |
| Late 2026-03 and 2026-04-24 | One-sentence shopping test and evolution of the shopping entry point | Retrospective media account [4] |
| 2026-07-15 | Doubao reportedly identified as a separate order source | Media reporting [4] |
| 2026-10-15 | Campaign launch; cross-app coupons include Doubao | Xinhua reporting [5] |
| 2026-10-21 | Shopping responses contain livestream entry points and in-app purchase paths | Media product test [6] |
| 2026-11-11 | Campaign ends | Public reporting of platform figures [7] |

### 2.2 Campaign mechanics and closing figures

Xinhua's October 16 report describes an October 15–November 11 campaign emphasizing in-stock sales. Participating items used either a 15% discount on the campaign registration price or a direct item-level reduction; platform-funded coupons were distributed across multiple apps [5]. These are reported campaign conditions, not permanent transaction rules or AI ranking weights.

| Period | Aggregate platform metric | Reported change |
| :--- | :--- | ---: |
| First day | Merchants newly exceeding CNY 1 million in transaction value | +74% YoY [8] |
| First day | Merchants exceeding CNY 10 million through store livestreams | +96% YoY [8] |
| Opening phase | Store livestream rooms exceeding CNY 10 million | +98% YoY [9] |
| Full campaign | SMEs exceeding CNY 1 million with platform-coupon support | Over 20,000 [7] |
| Full campaign | Merchants exceeding CNY 10 million through product cards | +29% YoY [7] |
| Full campaign | Merchants exceeding CNY 10 million through search | +31% YoY [7] |

These metrics have different units, denominators, and time windows. They cannot be summed or treated as Doubao-specific GMV. A September media report estimated more than CNY 10 million in average daily Doubao e-commerce GMV during the first half of 2026 and approximately CNY 100 million during the 618 festival [4]. These are third-party reported figures, not audited results or Double 11 totals.

### 2.3 Prices, livestreams, and transaction state

An October 21 media account documented account-specific coupon differences: CNY 113 versus CNY 102 for milk; and a displayed CNY 999 jacket priced at CNY 894 after a Doubao coupon versus CNY 919 through another entry point [6]. Eligibility, channel, region, inventory, and timing can change purchase terms. Livestream cards demonstrate a possible path from AI advice to live shopping and transactions in observed settings; they do not establish a universal ranking advantage, access for all merchants, or unattended payment capability.

| Context | Typical entry point | Main observations |
| :--- | :--- | :--- |
| Douyin feed | Interest content, videos, livestreams | Impressions, engagement, transactions |
| Douyin search and marketplace | Search, filters, product pages | Search visibility, clicks, orders |
| Doubao shopping | Conversation or shopping features | Recommendations, product cards, live cards, attributed orders |

Measure these entry points independently. Do not assume advertising, search rankings, or livestream sales automatically improve organic Doubao recommendations.

## 3. Research foundations: separating retrieval, citation, and recommendation

Foundational GEO research treats visibility within generated responses as an optimization target [10], not as reverse engineering of a commercial product ranker. Chen and Koudas' 2026 preprint analyzes 158,099 commercial-question responses and 468,037 citations. In its ChatGPT retrieval analysis, retrieval-related factors and page properties explain approximately 32% and 2.8% of within-site citation variation, respectively [11]. The study also examines how prior brand knowledge shapes retrieval and brand presentation. Jiang et al.'s preprint investigates ChatGPT Web query rewriting and repeated retrieval; Google Search and the Responses API together recover only about one quarter of cited URLs [12]. Neither study establishes Doubao ranking parameters.

Ahrefs' May 2026 study found an association between JSON-LD and citations across about six million URLs, then compared 1,885 pages adding markup with roughly 4,000 controls [13]. Reported relative changes were -4.6% for AI Overviews, +2.4% for AI Mode, and +2.2% for ChatGPT; the latter two were not distinguishable from zero. Since the sample already had AI Overview visibility, the findings cannot be generalized to all pages or Douyin SKUs. Google's Product/Offer documentation [14] supports structured product information for websites, not guaranteed Doubao recommendations.

| Evidence | Supported engineering implication | Unsupported inference |
| :--- | :--- | :--- |
| Foundational GEO [10] | Generative visibility can be tested | Fixed product ranking weights |
| Retrieval and model knowledge [11] | Observe semantics, entities, and retrieval | 32% is a Doubao ranking weight |
| ChatGPT Web citation research [12] | External proxies cannot fully reconstruct internal candidates | No citation means no retrieval |
| Schema study [13] and documentation [14] | Accurate structured information has governance value | Markup necessarily improves AI recommendations |

Following CAMR, we distinguish Citation, Absorption (observable factual support), Mention, and Recommendation. External evidence of absorption does not prove causal dependence on a source. Where a native commerce surface exposes no citations, citation and absorption may be unobservable; mark them as unavailable rather than zero.

## 4. Eight-stage merchant-side GEO diagnostic framework

The eight stages form an author-proposed diagnostic framework, not the platform's internal pipeline. Candidate retrieval and evidence processing may run concurrently, iterate, or remain hidden. Recommendation and commerce are not necessarily sequential, since a product card may appear independently. Measurement provides feedback.

```mermaid
graph TD
    A["User query"]
    B["Intent and constraints"]
    C["Product entity resolution"]
    D["Candidate retrieval"]
    E["Facts and evidence"]
    F["Recommendation and comparison"]
    G["Commerce enablement"]
    H["Measurement and feedback"]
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

Figure 1. Eight-stage diagnostic chain; dotted edges indicate possible non-sequential relationships and governance feedback.

| Stage | Merchant-side task | Auditable record |
| :--- | :--- | :--- |
| Query | Fix genuine consumer questions | Query ID and text |
| Intent | Separate requirements and preferences | Budget, context, features |
| Entity | Resolve brand, model, and SKU | Identifiers and aliases |
| Candidate Retrieval | Improve availability of genuine facts | Exposed candidates or unknown |
| Evidence | Verify claims and conditions | Claim–Evidence mapping |
| Recommendation | Identify explicit purchase advice | Response and recommended model |
| Commerce | Check purchase routes and offers | Cards, links, price state |
| Measurement | Evaluate layers and retest | Samples, orders, costs, controls |

Code brand mentions, product recommendations, product cards, live cards, and valid transactions separately. Without exposed candidate logs, internal retrieval rates cannot be inferred from final recommendations. Absence of a brand justifies investigating identities and facts, not diagnosing a ranking penalty.

## 5. Product comparison: why a superior fit may not be recommended

The three products below are fictional; prices illustrate constraint-based comparison only.

| Product attribute | A | B | C |
| :--- | :--- | :--- | :--- |
| Final price (CNY) | 3499 | 2999 | 3699 |
| Anti-tangle feature | Supported | Supported | Supported |
| Automatic dust collection | Supported | Not supported | Supported |
| Mop self-cleaning | Supported | Supported | Supported |
| Pet-context evidence | Complete | Limited | Complete |

If CNY 3,500 is a hard limit, C fails the budget condition; if it is a target, C could remain an alternative with the price difference explained. If A offers vague flagship messaging while C provides specific feature descriptions, C's accessible information addresses the query more directly. This does not establish that a real system will recommend C. Missing evidence also does not establish absence of a feature.

| Hypothesis for a competitor appearing | Test and action |
| :--- | :--- |
| Different demand fit | Verify features, use contexts, and limitations |
| Different brand familiarity | Separate brand-cued and anonymized specification tests |
| SKU confusion | Verify model, configuration, and evidence binding |
| Price mismatch | Verify channel, time, and eligibility |
| Insufficient comparison information | Supply genuine specifications, test conditions, and instructions |
| Unavailable purchase terms | Check stock, links, delivery, and after-sales support |

Without internal platform logs, these are testable diagnostic hypotheses rather than established explanations for any individual recommendation.

## 6. Product fact governance: entities, SKUs, offers, and evidence

Separate brand, product family, model, sales SKU, and commerce offer. One model can have multiple SKUs, and one SKU can have offers across multiple entry points. Stable facts are not immutable: revalidate them when models change. Dynamic facts need observation time, validity, and eligibility. This design follows the bitemporal governance and MFC principles in the earlier articles.

| Object | Key fields | Maintenance responsibility |
| :--- | :--- | :--- |
| Brand / Product / Model | Unique ID, canonical name, aliases, version | Brand and product owners |
| SKU | SKU ID, model relation, configuration, sales variant | Merchandise operations |
| Claim | Claim ID, value, scope, status | Fact Owner |
| Evidence | Source ID, locator, verification time, permissions | Product and compliance owners |
| Offer | Offer ID, channel, currency, price, eligibility, validity | Commerce operations |
| Availability | Stock state, region, delivery, live state | Supply and livestream operations |
| Governance | Recorded time, effective time, changes and corrections | Relevant fact owner |

The JSON below illustrates an internal data model. It is not a Doubao API, Schema.org JSON-LD, or a real purchasable product. A `null` value denotes missing or unverified information, not feature absence.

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

`price_minor` is in fen (349900 fen = CNY 3499). All amounts, stock, and identifiers are synthetic. A real offer requires verification of eligibility, region, links, and validity. Expired or unconfirmed data must not be represented as definite purchase terms. An internal knowledge base does not imply platform access: information can reach the platform only through supported integrations, merchant systems, or accessible pages.

A product page can follow a consumer question, direct answer, relevant model and specifications, use context and limitations, and current purchase terms. Anti-tangle design, brush maintenance, dust bags, and plumbing requirements should be bound to the actual model and manual. Spoken video claims, subtitles, demonstrations, listings, and livestream promises should use the same verified fact set.

```mermaid
graph TD
    A["Product and model"]
    B["Sales SKU"]
    C["Stable facts and evidence"]
    D["Dynamic commerce offer"]
    E["Content and multimodal assets"]
    F["Actual purchase entry point"]
    G["Verification and correction"]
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

Figure 2. Separate governance of product facts and commerce offers.

## 7. Queries and sources: from keyword coverage to demand evidence

| Query class | Example | Initial test count |
| :--- | :--- | ---: |
| Category discovery | How to choose a robot vacuum | 5 |
| Use context | Robot vacuum for cat owners | 10 |
| Attribute constraints | Automatic dust collection around CNY 3500 | 5 |
| Comparative decision | Model A versus model B | 5 |
| Transaction intent | Best value during Double 11 | 5 |
| Total | Fixed test panel | 30 |

Thirty queries are a starting point, not evidence of statistical sufficiency. Stratify by category, context, region, and price constraint; retain separate brand-cued and unbranded subsets rather than pooling their interpretation.

For furniture, small-space sofas map to genuine dimensions and construction; solid-wood identification maps to material and manufacturing evidence; cat-owner queries map to fabric, cleaning, and limitations; campaign comparisons map to offers and after-sales terms. Link each query to entities, SKUs, constraints, claim IDs, evidence, content assets, and historical observations.

| Source layer | Content | Acceptance criterion |
| :--- | :--- | :--- |
| Official facts | Listings, manuals, qualifications | Correct model and traceable source |
| Professional explanation | Buying guides, genuine tests, comparisons | Test conditions and limitations documented |
| Genuine feedback | Reviews, Q&A, after-sales issues | Authentic and permissioned, not selectively fabricated |

These layers are a governance strategy, not fixed algorithmic source weights. Fabricated reviews, fake testing, invented media coverage, and unsupported promises of permanent ranking dominance are excluded.

## 8. Livestream GEO: content comprehension and commerce enablement

Livestreaming primarily helps customers understand products and make purchases. Verifiable demonstrations can become multimodal knowledge assets; Doubao discovery and live-card triggering require independent observation. Before going live, verify the title, SKU, price, stock, host knowledge, delivery, and returns. A title can combine category, genuine use context, and demonstration topic, such as “Robot vacuum session: selection and demonstrations for pet-owning households.”

| Example 60-minute SOP | Content | Acceptance criterion |
| :--- | :--- | :--- |
| 0–5 minutes | Product and session theme | Clear theme and SKU |
| 5–15 minutes | Buying knowledge | Explain conditions of use |
| 15–30 minutes | Genuine demonstration | Features agree with evidence |
| 30–40 minutes | Configuration, price, and service comparison | Correct model and current price |
| 40–50 minutes | Interactive Q&A | Truthful answers and logged questions |
| 50–60 minutes | Purchase instructions | Valid links, stock, and service |

This is an operational template, not a platform requirement or algorithmically optimal duration. An alternative initial test allocation could be 20% education, 35% demonstrations, 25% offers and service, and 20% interaction. That is a separate content-mix hypothesis, not an exact allocation of the schedule above.

After the session, record entries, viewing duration, clicks, sales, and refunds independently from fixed-query observations of mentions, recommendations, live cards, and competitors. Match live cards to actual live status and SKU. Without separate source logs, changes in livestream GMV cannot be counted as incremental Doubao GEO.

## 9. Engineering priorities across merchant types and a public case

| Merchant type | Priority capabilities |
| :--- | :--- |
| Small and medium merchants | A few core SKUs; 20–30 priority queries; one baseline test |
| Large brands | Cross-team entity governance, version management, evidence, and offer updates |
| Industrial-cluster merchants | Genuine origin, craftsmanship, materials, and demonstrations |
| High-value products | Constraint comparison, professional explanations, installation, and support |
| Standardized products | Specifications, stock, prices, sales variants |
| Non-standardized products | Context, experience, demonstrations, and limitations |

For example, a Lin'an hickory nut merchant could start with genuine questions about origin, storage, gift-pack sizes, and budget rather than operating many accounts or publishing repetitive promotional content. Large brands should resolve conflicts across websites, listings, videos, and livestreams before scaling distribution.

A September 2026 media report described Doubao-channel orders for Yueji Kiln in Dehua, Fujian, growing roughly tenfold from July to mid-August, with transaction value approximately 677% higher year on year [4]. Gift tea sets were a reported conversational use case. This is an individual business observation without a control group, complete baseline, costs, or exposure logs. It cannot establish GEO's causal return or a generalizable growth rate.

## 10. Reproducible evaluation: sampling, coding, and metrics

### 10.1 Fixed test panel and observation protocol

Register 30 queries and five planned valid test slots per query (150 planned valid responses), with a prespecified coverage threshold of at least three explicit recommendations. Record account conditions, product version, surface, region, language, personalization, time, campaign prices, and interventions. Randomize or interleave test order where feasible and record fresh versus ongoing sessions. Repeated follow-ups are not independent tests. Keep failure logs and retry under predefined rules rather than selecting favorable answers retrospectively.

| Event | Coding rule |
| :--- | :--- |
| Valid response | Successful and evaluable request, including valid non-recommendations |
| Brand mention | Target brand appears, including neutral or negative mentions |
| Explicit recommendation | Target SKU or uniquely mapped model is a positive purchase option |
| Uncertain | Ambiguous model, inadequate evidence, or brand-only recommendation; flag separately |
| Product card / live card | Record each display and target mapping separately |
| Fact accuracy | Code each verifiable claim as correct, incorrect, or unknown |
| Transaction | Record attributed orders and refunds separately; do not infer from responses |

Use two independent coders and adjudicate disagreement. Ambiguous names, unclear variants, and negative recommendations are not hits. Unresolved recommendations are not target-SKU hits within valid responses; report their uncertainty rate separately. Prespecify exclusions, blind coding where feasible, and retain original response evidence. Store only authorized minimum account information and remove personal identifiers.

### 10.2 AI product recommendation rate (ARR)

Let V be the valid-test set and `r_i` the indicator of an explicit target-SKU recommendation (0 or 1). Rate formulas are expressed as percentages, and rate changes in percentage points.

```math
\mathrm{ARR}=100\,\frac{\sum_{i\in V}r_i}{|V|}
```

With 45 hits in 150 valid responses, ARR = 30%. If there are no valid responses, return NA, not 0%. This is the frequency within the test panel, not platform-wide exposure or market share.

### 10.3 Query coverage rate (QCR)

Let Q be the queries with all prespecified valid slots completed, `h_q` the number of hits for a query, and `k` the prespecified threshold.

```math
\mathrm{QCR}=100\,\frac{\sum_{q\in Q}\mathbf{1}(h_q\geq k)}{|Q|}
```

If all 30 queries are completed and 12 meet the 3/5 threshold, QCR = 40%. Also report completion (completed/planned queries), failed requests, and uncertainty records. Incomplete queries are excluded from the QCR denominator. With no completed queries, QCR is NA. Extra tests beyond prespecified slots must be tracked separately; do not select the five most favorable results.

### 10.4 Control-adjusted recommendation change

Let T and C denote treatment and comparison groups, with 0 and 1 denoting pre- and post-intervention periods. Fix query slots, target mapping, and weights. Use the balanced panel completed in all four cells for the main analysis.

```math
\Delta_{\mathrm{DID}}=(\mathrm{ARR}_{T,1}-\mathrm{ARR}_{T,0})-(\mathrm{ARR}_{C,1}-\mathrm{ARR}_{C,0})
```

| Group | Before | After | Change |
| :--- | ---: | ---: | ---: |
| Treatment | 20% | 35% | +15 percentage points |
| Comparison | 20% | 25% | +5 percentage points |

The net change is 10 percentage points. This is an arithmetic example. Causal interpretation requires plausible parallel trends, comparability, no interference, similar measurement environments, and controls for contemporaneous price and marketing changes. Otherwise describe it as a descriptive control-adjusted difference, not a demonstrated GEO effect.

### 10.5 Auxiliary metrics and statistical limits

Following CAMR, independently measure mention rate, citation rate, verifiable factual support, and recommendation rate. Commerce metrics include product-card and live-card display, attributed valid orders, and incremental contribution. Conversion rates require actual exposure and click denominators with matching scope; 150 test responses cannot substitute for unknown traffic. Fact accuracy uses verifiable claims as its denominator and reports the unknown-claim share. Responses may be correlated within queries, accounts, and time windows; estimate uncertainty with query-level or higher-level clustering. Five repeats do not guarantee statistical power.

## 11. Incremental ROI: from channel bookkeeping to business contribution

A channel-attributed order may come from someone who would otherwise have purchased through Douyin or another entry point. GMV divided by spend is a revenue-scale-to-cost ratio, not profit ROI. Use settlement-aligned net revenue, variable costs, pre-marketing contribution, incremental contribution relative to the counterfactual, and additional GEO spending.

Let P be settled net sales revenue, V the relevant variable costs excluding the GEO investment, G the incremental GEO cost (strictly positive), and `C_inc` the incremental business contribution relative to the counterfactual before GEO expenditure.

```math
C=P-V
```

```math
\mathrm{ROI}_{\mathrm{inc}}=100\,\frac{C_{\mathrm{inc}}-G}{G}
```

When the counterfactual is unavailable, use a contribution incrementality share `s` from 0 to 1 for sensitivity analysis rather than claiming the true incrementality is known. The simplification below assumes attributed contribution is an appropriate base, incremental and non-incremental transactions have similar contribution structures, and additional channel cannibalization or spillovers are absent. Actual incremental contribution may be negative or exceed attributed contribution and must be estimated separately.

```math
C_{\mathrm{inc}}^{\mathrm{scenario}}=sC,\qquad 0\leq s\leq 1
```

| Synthetic cost item | Amount (CNY) |
| :--- | ---: |
| Net sales revenue | 100000 |
| Cost of goods | 55000 |
| Fulfillment | 8000 |
| Platform fees | 3000 |
| Variable after-sales cost | 2000 |
| Other variable costs | 2000 |
| GEO investment | 15000 |

Pre-marketing contribution is CNY 30000. The following synthetic sensitivity analysis is not a merchant return forecast.

| Assumed incremental contribution share | Incremental contribution (CNY) | After investment (CNY) | ROI |
| ---: | ---: | ---: | ---: |
| 40% | 12000 | -3000 | -20% |
| 70% | 21000 | 6000 | 40% |
| 100% | 30000 | 15000 | 100% |

The break-even share under these assumptions is 50%; this is not an industry benchmark. Do not deduct refunds twice when already netted, and consistently allocate advertising and subsidy costs. If only Doubao-attributed order data are available, without full exposure or counterfactual data, report channel contribution and sensitivity ranges instead of claiming causal attribution. A third-party author on Tencent Cloud's developer community describes related merchant modules [15], but this does not establish uniform access for all merchants.

```mermaid
graph TD
    A["Channel-attributed orders"]
    B["Settled net revenue"]
    C["Deduct variable costs"]
    D["Pre-marketing contribution"]
    E["Counterfactual or scenarios"]
    F["Incremental contribution"]
    G["Deduct GEO cost and compute ROI"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

Figure 3. Accounting boundaries from attributed data to incremental business contribution.

## 12. Executable Python: measurement, validation, and sensitivity analysis

The example uses Python 3.10+ and only its standard library. Inputs are human-coded results for one target SKU and one test batch. Each `(query_id, slot)` has at most one final record; failed attempts are retained in a separate log. `recommended` must be a boolean and invalid records must be `False`. Unknown queries, out-of-range slots, duplicate slots, and invalid parameters are rejected; empty samples never return zero. ARR uses all valid slots and QCR uses completed queries. Formal pre/post comparisons must first construct a balanced panel common to all four cells. The difference function operates on four aggregated percentages; it does not infer causality or confidence intervals.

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

Execution output (synthetic data):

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

Production data also require batch IDs, timestamps, platforms, SKUs, intervention groups, original evidence, coder identities, and uncertainty flags. Linking sample observations to orders must respect authorization and privacy. The example calls no platform API, collects no user data, and does not simulate internal ranking.

## 13. Enterprise implementation: seven-day pilot, retesting, and correction

| Schedule | Work | Deliverable and acceptance criterion |
| :--- | :--- | :--- |
| Day 1 | Business and campaign eligibility check | Qualifications, stock, fulfillment, actual rules |
| Day 2 | Product entities, claims, and offers | SKU profiles and fact owners |
| Day 3 | Fixed query and competitor panel | Constraints, coding, and sampling rules |
| Day 4 | Baseline measurement | Raw responses, layered metrics, failure log |
| Day 5 | Listing and content governance | Change records and evidence mapping |
| Day 6 | Livestream theme and purchase-route verification | SOP, dynamic prices, and card records |
| Day 7 | Initial retest and business analysis | Descriptive report and follow-up experiment plan |

Seven days can initiate a diagnostic cycle; they cannot guarantee re-retrieval, stable effects, or completed refund settlement. Check current eligibility through the actual merchant system. Do not infer Doubao recommendation thresholds from merchant experience scores, advertising budgets, or other operational requirements.

| Anomaly | Priority investigation |
| :--- | :--- |
| Brand absent | Demand relevance, identity, information availability |
| Mention without recommendation | SKU constraints, competitor fit, evidence |
| Wrong model recommended | Entity binding and multimodal fact conflicts |
| Recommendation without purchase route | Feature availability, offer and link state |
| Many clicks, few transactions | Price, listing, delivery, service |
| More sales and more refunds | Claim accuracy and product experience |
| Volatile results | Sample, account, model, and campaign changes |

Review fixed samples weekly and prioritize corrections. After the festival, return to ordinary price and inventory conditions and stratify campaign-period versus non-campaign observations.

```mermaid
graph TD
    A["Questions and baseline"]
    B["Fact verification"]
    C["Content and offer updates"]
    D["Fixed-query retest"]
    E["Layered recommendation and commerce review"]
    F["Correction and next-cycle plan"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> A
```

Figure 4. A repeatable merchant governance and retesting cycle.

## 14. Limitations, testable hypotheses, and the link to agentic commerce

This is a public-source case study and engineering-method design. Studies [11][12] are preprints concerning ChatGPT retrieval or citations. Industry cases are subject to selection bias, and some platform rules and merchant permissions cannot be fully verified in public. No new controlled platform data or merchant order-level counterfactual dataset was collected. The code reproduces metric calculations, not real Doubao performance. Product search, native commerce surfaces, livestreams, and web retrieval require separate validation.

| Testable hypothesis | Proposed experiment | Falsification condition |
| :--- | :--- | :--- |
| H1: Fact completeness improves recommendation fit | Randomized or matched SKU intervention with stable price and stock | Recommendation change does not exceed control, or errors increase |
| H2: Multimodal consistency improves model accuracy | Compare corrected and uncorrected samples with blinded factual coding | Error rate does not improve |
| H3: Dynamic offer validation improves purchase-information accuracy | Check prices, stock, and links by entry point and time | Incorrect prices and invalid links do not decrease |
| H4: Recommendation interventions produce positive incremental ROI | Authorized randomized holdout or quasi-experiment with settlement tracking | Incremental contribution fails to cover additional costs |

The expected direction is not a validated result. Prespecify effect size, sample size, primary outcomes, and analysis windows; report failures, contamination, and uncertainty. A recommendation-rate gain accompanied by worse factual accuracy is not a successful optimization.

As personal agents and agentic commerce develop, product governance can extend to machine-usable offer lookups, service capabilities, authorized actions, and order and refund states. AI product advice and delegated transaction execution remain distinct capabilities. The latter requires available interfaces, user authorization, safe confirmation, and auditable state. See the repository's [AEO and personal-agent study](../../AEO/01/geo-to-aeo-personal-agents.en.md). This article does not assume that Doubao supports autonomous purchases for arbitrary products.

## 15. Conclusion: GEO's commercial value depends on verifiable system capabilities

Double 11 2026 provides a case for examining conversational shopping and native commerce integration, not evidence that GEO is universally profitable. Enterprises need separate governance of product entities, truthful claims, evidence, dynamic offers, queries, recommendations, and transactions, linked through reproducible measurement.

The central argument is that product facts underpin demand matching; mentions cannot substitute for explicit recommendations; recommendations cannot substitute for valid purchase entry points; and channel sales cannot substitute for commercial incrementality. Structured data, professional content, and livestream demonstrations are governable and testable supply assets—not established ranking switches. The durable enterprise capability is to maintain cross-channel facts, support customer decisions, diagnose failures, and measure incremental contribution rather than chase short-term AI exposure.

---

## References

References are numbered in order of first appearance. Original Chinese report titles are retained with English descriptions.

[1] Adobe. *Holiday Shopping Season Drove a Record $257.8 Billion Online with Consumers Embracing Generative AI Tools*. 2026-01-07. Company analytics report. [Original source](https://news.adobe.com/news/2026/01/adobe-holiday-shopping-season)

[2] Gartner. *Gartner Survey Finds Only One-Third of Consumers Say GenAI Rivals Search Engines; Marketers Must Optimize for Both AI-Driven and Traditional Search*. 2026. Survey report. [Original source](https://www.gartner.com/en/newsroom/press-releases/gartner-survey-finds-only-one-third-of-consumers-say-genai-rivals-search-engines-marketers-must-optimize-for-both-ai-driven-and-traditional-search)

[3] Gartner. *Gartner Marketing Survey Finds 34% of U.S. Consumers Are Willing to Use GenAI for Holiday Gift Recommendations*. 2026-10-07. Survey report. [Original source](https://www.gartner.com/en/newsroom/press-releases/2026-10-07-gartner-marketing-survey-finds-thirty-four-percent-of-us-consumers-are-willing-to-use-genai-for-holiday-gift-recommendations)

[4] Xinmou. 《豆包的电商赌局，比想象中更复杂》 (Doubao’s complex e-commerce bet). 36Kr, 2026-09-28. Third-party business reporting. [Original source](https://www.36kr.com/p/4002454472282248)

[5] Xinhua. 《抖音电商双11启动：主打现货、优惠更直接，持续为商家降本增收》 (Douyin Double 11 launch and campaign mechanics). 2026-10-16. Public reporting of campaign rules. [Original source](https://www.xinhuanet.com/tech/20261016/7fc4e06d797d43879577a0054a9f3ee2/c.html)

[6] Zimubang. 《为了带货，豆包先开口了》 (Doubao’s shopping and coupon features). 36Kr, 2026-10-21. Third-party product observation. [Original source](https://www.36kr.com/p/4035422102901635)

[7] Ebrun. 《抖音双11收官：消费券带动超2万中小商家成交额破百万》 (Douyin Double 11 closing figures). 2026-11-12. Public reporting of platform figures. [Original source](https://www.ebrun.com/20261112/720031.shtml)

[8] People.cn. 《抖音电商“双11”开局数据公布 助力商家稳增长》 (Douyin Double 11 first-day figures). 2026-10-21. Public reporting of platform figures. [Original source](https://finance.people.com.cn/n1/2026/1021/c1004-40819053.html)

[9] Xinhua Finance. 《抖音电商公布“双11”开门红数据 成交额破千万元的店播直播间数量同比增长98%》 (Douyin opening-phase livestream figures). 2026-10-20. Public reporting of platform figures. [Original source](https://www.cnfin.com/gs-lb/detail/20261020/4483902_1.html)

[10] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. *GEO: Generative Engine Optimization*. KDD 2024. arXiv:2311.09735v3. Conference paper. [Original source](https://arxiv.org/abs/2311.09735v3)

[11] Chen, M., & Koudas, N. *What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO)*. 2026-10-10. arXiv:2610.15033v1. Preprint. [Original source](https://arxiv.org/abs/2610.15033v1)

[12] Jiang, Y., Zhang, S., Xing, A., Chang, X., & Xiao, X. *Understanding ChatGPT Citations: Evidence from Production Web Search Across Model Generations*. 2026-10-11. arXiv:2610.15382v1. Preprint. [Original source](https://arxiv.org/abs/2610.15382v1)

[13] Linehan, L. (Ahrefs). *We Tracked 1,885 Pages Adding Schema. AI Citations Barely Moved.* 2026-05-11. Industry observational study. [Original source](https://ahrefs.com/blog/schema-ai-citations/)

[14] Google Search Central. *Merchant listing structured data (Product, Offer)*. Official technical documentation. [Original source](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)

[15] Huiyin Talks AI Search. 《抖店上线「豆包运营」专区：AI 渠道第一次可以独立归因了》 (Third-party account of merchant-side Doubao reporting). Tencent Cloud Developer Community, updated 2026-10-09. Third-party contributor article. [Original source](https://developer.cloud.tencent.com/article/2755845)

Online sources reviewed on December 7, 2026.

---

## About the Author

Quinn (秋鲸) is a researcher in generative AI and intelligent commerce, with a long-term focus on artificial intelligence, agent ecosystems, brand strategy, and intelligent growth.

GitHub: [QiujingQuinn](https://github.com/QiujingQuinn)

## Copyright

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

This article is the author's original research. Public access does not grant an open-source license. Cite the author and original article URL. Rights to third-party research materials remain with their respective owners.
