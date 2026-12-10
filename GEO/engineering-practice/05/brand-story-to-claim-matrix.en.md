# Enterprise GEO Engineering Practice (V): From Brand Story to Claim Matrix — Claim Atomization, Evidence Mapping, and Cross-Channel Governance

**English** · [简体中文](brand-story-to-claim-matrix.md)

**Author:** 秋鲸 Quinn

## Abstract

Brand narratives organize corporate history, values, and market positioning, but do not inherently provide the structure required for factual verification. Generative search may reassemble information across questions, times, and contexts, making entity references, quantities, comparison conditions, and applicability potential sources of error. Building on the Claim–Evidence architecture, Knowledge Hub, GEO Identity Layer, and Entity Governance System introduced earlier in this series, this article investigates how factual statements within brand narratives can become verifiable, versioned, reusable claims without changing their original meaning. It proposes qualifier-preserving atomization rules, evidence sets bound to specific claim versions, cross-channel expression contracts, and publication acceptance controls. A fictional example involving commercial warranties and measured product parameters supplies executable synthetic validation. The contribution is an engineering refinement of the existing claim-governance architecture, not an empirically validated generative-engine ranking method. The simulation tests explicit rules and dependencies; it reports neither real brand growth nor external-platform experimental results.

**Keywords:** GEO; Brand Story; Claim Matrix; claim atomization; evidence mapping; factual governance; cross-channel consistency; knowledge engineering

## 1. Research problem: why a brand story cannot directly serve as a fact repository

Suppose a company introduces its brand as follows: “We serve customers worldwide with reliable products. Our X series offers up to two years of warranty coverage and all-day runtime, and leads the industry.” Readers may understand the intended impressions of reliability, convenience, and expertise. Yet the passage leaves important purchasing questions unresolved. Which market, sales channel, and model qualify for the two-year warranty? Does all-day runtime describe a use scenario, a typical test result, or a guarantee of continuous operation? Which ranking, period, and comparison population establish leadership?

This is a fictional narrative. It illustrates the difference between brand expression and factual governance: the former establishes meaning and differentiation; the latter asks under what conditions an assertion holds and why it should be believed. Brand stories should not be eliminated or mechanically reduced to keyword inventories. Governance should address their verifiable factual content, especially statements that influence user decisions or are susceptible to overgeneralization.

[Part I](../01/enterprise-geo-engineering.en.md) introduced the Claim Matrix as a logical object within the Knowledge Hub. [Part III](../03/geo-identity-layer.en.md) addressed names, entity binding, and relationships. [Part IV](../04/entity-governance-system.en.md) established stable identifiers, bitemporal records, Fact Owners, and the Identity Gate. Rather than introducing a competing fact repository, this article focuses on three questions arising after entity boundaries are resolved but before publication:

- How can a narrative be decomposed without losing conditions, negation, causal relationships, or comparisons?
- How can an enterprise determine whether multiple evidence records genuinely support a claim and avoid publishing unresolved assertions when evidence conflicts?
- How can websites, FAQs, product pages, short videos, and other authorized channels use different expressions without changing the subject, scope, or strength of a claim, while retaining traceable dependencies when facts change?

This is an engineering-design study. Academic work and technical documentation inform the problem formulation; the proposed claim structures, publication contracts, and acceptance rules are engineering recommendations. Synthetic data and proposed experiments are identified separately as Simulation and Protocol. Literature was reviewed through December 8, 2026; this is not a claim about the article's first publication date.

## 2. Related work: from fact-checking to pre-publication governance

Aggarwal et al. study GEO primarily as optimization of content visibility in generative engines [1]. From an enterprise implementation perspective, visibility alone does not establish whether content is accurate or retains its conditions of applicability. FActScore decomposes long-form text into fine-grained facts and assesses support against reference knowledge [2]. SAFE introduces search into long-form factuality assessment [3]. Both motivate fact-level verification, but their task is to evaluate generated outputs, not to define enterprise publication policy.

Finer decomposition is not invariably better. Hu, Long, and Wang examine decompose-then-verify pipelines at NAACL 2025, identifying context omission, ambiguity, over-decomposition, and alteration of meaning as potential sources of verification error [4]. In 2026, Kim et al. propose Atomic Contrastive Verification (ACV), combining atomic claims, knowledge graphs, and contrastive perturbations of entities, relations, time, and quantities for document-grounded fact-checking. They also identify limitations involving dependent reasoning chains, extraction errors, computational overhead, and multilingual validation [5]. These observations motivate testing not only correct assertions but also plausible alternatives with subtly altered scope.

Chinese research also investigates the connection between claims, retrieval, and evidence extraction. The abstract of a 2025 paper by He et al. in the *Journal of Wuhan University (Natural Science Edition)* describes an approach combining document retrieval, evidence extraction, and LLM-based claim verification [6]. The 2026 ACL Findings paper GAVEL describes binding atomic subclaims to precise evidence units and checking citation locations in its abstract [7]. The abstract of SegmentFact, published in EMNLP Findings in the same year, describes sharing evidence across semantic segments to reduce redundant retrieval [8]. These two recent papers are included as research developments and design inspiration; their abstracts do not establish enterprise effectiveness or specific performance figures in this study.

W3C PROV-O provides a vocabulary for provenance relationships among information objects, activities, and responsible agents [9]. SHACL supports validation of RDF graphs against specified constraints [10]. Passing structural validation does not establish factual truth, just as source support does not establish that the source itself is correct.

This article's incremental contribution is to bring these methods into the enterprise-side lifecycle of factual content production: preserve narrative meaning, delimit verification scope, require evidential coverage and publication authorization, and turn reviewed claims into channel expressions with version dependencies. This is not a claim that related workflows have never existed. It is a public reference design compatible with the data contracts in this series, whose effectiveness remains to be tested.

## 3. From narrative spans to qualified claims

### 3.1 Classification precedes extraction

Brand values, subjective experiences, factual assertions, and future commitments often appear in the same paragraph. Following the Fact Zone, Opinion Zone, and Marketing Zone introduced in Part I, the Claim Matrix retains verifiable candidate facts and review states. Opinions and creative expressions remain in their appropriate zones, with dependencies on any underlying factual statements. An assertion is not verified merely because it appears in an official brand introduction.

| Claim category | Fictional example | Primary verification target |
| --- | --- | --- |
| Identity and relations | X belongs to a brand; a company operates in a region | Entity records, ownership and authorization documents |
| History and events | A model was released on a specific date | Contemporary announcements, archives, event records |
| Specifications and capabilities | X V2 ran for 10 hours under test T1 | Test method and results for the relevant model |
| Product and service policies | Commercial warranty is 12 months for direct sales in M1 | Policy for the specified market, channel and dates |
| Comparison and ranking | Highest sales in a specified market and category | Defined measure, comparison population, period and source |
| Outcomes and causation | Using X increases productivity by 20% | Research design, baseline, sample and attribution conditions |
| Values and aspirations | We are committed to reliable service | A position or commitment, not direct proof of outcomes |

Categories route reviews; they are not evidence-strength rankings. A service promise may contain a verifiable contractual obligation, but promising delivery and having fulfilled it are different predicates. Customer testimonials must distinguish attributable individual experience from general product effects. First-party statements may establish that a company made an assertion, without establishing the truth of that assertion.

### 3.2 A stopping rule for atomization

This article retains the qualified claim representation in Parts III and IV: subject, predicate, object or value, and qualifiers. An atomic claim should be independently reviewable, versionable, and citable in the business context; it need not be the shortest possible sentence. Stop splitting when the predicate and value form a determinate verifiable proposition, entities have been disambiguated, all truth-relevant conditions are retained, and further splitting would damage meaning or prevent independent review.

Consider the fictional statement “X V2 carries a 12-month commercial warranty under the 2026 direct-sales policy in M1, and ran for 10 hours under test T1.” Warranty duration and measured runtime can be separate claims. However, “under test T1” should not become a separate fact whose removal leaves an unconditional runtime assertion. Conditions and quantities jointly determine meaning. The same applies to historical periods, negation, approximations, bounds, obligations, and possibility.

| Unsafe decomposition | Problem | Correct treatment |
| --- | --- | --- |
| X has a 24-month warranty | Extends M2 conditions to every market | Retain M2, direct sales, policy interval, and model |
| X runs for 10 hours | Generalizes a measurement into a guarantee | Retain T1 and the measured modality |
| X improves productivity; by 20% | Removes the baseline, comparator, and causal relation | Review the full comparative proposition together |
| X does not support offline deployment → X supports offline deployment | Negation is lost | Preserve polarity and check the source |

For composite claims, retain the parent narrative's `span_id`, source location, and composition relation. “Both A and B” requires both; “A or B” does not establish both; “B because of A” cannot be established merely by verifying A and B independently. Composition markers such as `all_of`, `any_of`, and `causal_relation` can preserve these distinctions, with separate review objects for causal or comparative relationships. After extraction, reconstruct the original meaning and review whether facts were added, conditions removed, or assertions strengthened. String similarity alone cannot establish semantic equivalence.

## 4. Claim Matrix data contracts and relationship model

Within the five existing logical objects, the Claim Matrix is the canonical claim record; the Evidence Matrix stores traceable evidence; the Query Matrix describes questions to be answered; and the Channel Matrix maintains publication dependencies and distribution roles. Narrative spans, evidence sets, channel expressions, and conflict events are supporting objects, not competing sources of truth.

```mermaid
graph TD
    A["Brand Story"] --> B["Narrative Span"]
    E["Entity Matrix"] --> C["Claim Matrix"]
    B --> C
    V["Evidence Matrix"] --> L["Claim Evidence Links and Sets"]
    C --> L
    L --> R["Review and Adjudication"]
    R --> G{"Publication Gate"}
    Q["Query Matrix"] --> G
    H["Channel Policy"] --> G
    G -->|Allow| T["Content and Version Manifest"]
    G -->|Hold| X["Review Queue"]
    T --> D["Channel Matrix"]
    D --> O["Observation"]
    O --> X
    X --> R
```

*Figure 1. Conceptual information flow from narrative to claims, evidence, publication, and correction; not an external engine's internal algorithm.*

| Object | Key fields and responsibility |
| --- | --- |
| Narrative Span | `span_id`, `source_id`, `locator`, `source_version`; original narrative and semantic boundary |
| Claim | `claim_id`, `version`, `entity_id`, `predicate`, `value`, `qualifiers`, `status`; inherited contract |
| Claim metadata | `claim_type`, `unit`, `owner`, `required_parts`, `next_review_at`; review routing and essential qualifiers |
| Evidence | `evidence_id`, `source_url`, `locator`, `origin_group`, `access_scope`, `verified_at`; evidence location and provenance |
| Claim–Evidence | `claim_id`, `version`, `evidence_id`, `support_status`, `scope_match`, `covers`; many-to-many association |
| Evidence Set | Specific claim version, evidence IDs, joint-support decision, reviewer and rationale |
| Channel Expression | Claim version, template version, channel, language, audience, scope, mandatory qualifiers and approval |
| Publication | `content_id`, `content_version`, `channel_id`, `claim_id`, `version`; published-content dependencies |
| Conflict / Change Event | Affected claim versions, candidate evidence, state, owner, time, and resolution record |

Entities and claims remain connected by stable identifiers. Do not treat a company name, product series, individual SKU, and market as a single subject. A Claim ID identifies a record, not a full-text hash, and need not change with channel wording. Corrections to the same proposition can create a new version; materially different scope or a new product version generally requires a new claim or entity with an explicit relationship. A predicate dictionary should specify types, cardinality, units, required qualifiers, evidence rules, and risk. For example, warranty months may be single-valued within a particular model, market, sales channel, and policy interval; multiple distributors may coexist.

The following JSON is an excerpt from one synthetic claim; the full example is in [claim-matrix.synthetic.json](claim-matrix.synthetic.json).

```json
{
  "claim_id": "CL-01",
  "version": 1,
  "entity_id": "PRODUCT-X-V2",
  "predicate": "commercial_warranty_months",
  "value": 12,
  "unit": "month",
  "qualifiers": {
    "market": "M1",
    "channel_scope": "direct",
    "valid_from": "2026-01-01",
    "valid_to_exclusive": "2027-01-01"
  },
  "required_parts": ["entity", "predicate", "unit", "value", "market", "channel_scope", "interval"],
  "status": "verified",
  "publication_status": "approved",
  "disclosable": true
}
```

A production system should additionally retain `recorded_at` and `recorded_to_exclusive` to query historical knowledge and later corrections using the bitemporal semantics of Part IV. The example uses day-granularity half-open validity intervals with known endpoints. `next_review_at` triggers review; it is not the real-world expiration date. Document versions, abstracts, or content hashes help detect changes but do not establish that the contents are true.

## 5. Evidence mapping: from source counts to joint sufficiency

### 5.1 Bind evidence to a claim version

The review unit is the relation between a specific `claim_id@version` and a precise evidence location, not a credibility score assigned to an entire website. Review the source's competence to establish the proposition, validity period, market and model match, coverage of qualifiers, and permission for use separately.

Building on earlier articles, distinguish support, partial support, contradiction, indeterminacy, and reviewed evidence providing no support. Suggested internal values are `supports`, `partial`, `no_support`, `refutes`, and `unknown`. They correspond to the E2, E1, E0, E-1, and EU relation labels in the [citation and recommendation study](../../retrieval-and-recommendation/01/ai-citations-and-recommendations.en.md); EN (no visible attribution) is an answer-level condition, not an actual evidence pair. That study's E relation labels and the source categories E1 (official or primary material), E2 (academic research), E3 (author testing or verifiable cases), and E4 (third-party research or observations) occupy different namespaces. Store them separately. Source categories are not an absolute credibility ranking.

| Evidence dimension | Review question |
| --- | --- |
| Source and locator | Can a reviewer identify the exact passage, table, or record? |
| Scope and time | Does it match entity, model, market, period and test conditions? |
| Support relation | Full, partial, contradiction, no support, or unknown? |
| Evidential competence | Is the source capable of establishing this predicate? |
| Source dependency | Do documents originate in the same release, dataset or test? |
| Disclosure permission | May the claim and evidence be published, or used only internally? |

Twenty copies of one specification establish twenty distribution copies, not twenty independent evidence sources. Use `origin_group` to record known common origins; different groups do not establish statistical independence. Do not manufacture independent-source counts when dependencies are unknown.

### 5.2 Joint evidence and counter-verification

An atomic claim can require multiple documents. A results table may report a measured runtime of 10 hours for X V2, while a protocol describes the T1 environment, procedure, and scope. Each supports only part of the claim; if both can be linked to the same test, model, and scope, they may jointly support the proposition after review. Conversely, combining V1 test results with a V2 protocol is not sufficient, even if the resulting record appears to contain every required field.

Let $R(c)$ denote the required proof components for claim $c$, and $K(c,e)$ the components covered by evidence link $e$. For a reviewed, scope-matched, valid evidence set $S$, a necessary condition is:

```math
R(c)\subseteq\bigcup_{e\in S}K(c,e)
```

Coverage is necessary but not sufficient. An explicit joint-sufficiency decision must examine the connections among documents, inference validity, authorization, and unresolved counterevidence. Partial evidence cannot simply be added into complete support, nor must every individual citation establish an entire complex proposition. Internal verification and public verifiability may differ when adequate public evidence is unavailable. The synthetic case uses a conservative publication rule requiring a sufficient, public, locatable evidence set. Other businesses that permit publication based on internal materials should disclose access limitations, avoid presenting the material as publicly independent evidence, and apply risk-based review.

Verification should also seek counterevidence: substitute an adjacent model, replace M1 with M2, change the value, unit, negation, or validity date, and examine whether the evidence still supports the altered proposition. ACV [5] motivates perturbation testing; the cases proposed here are manually designed boundary tests, not a reproduction of ACV.

## 6. Conflict handling: determine whether assertions actually contradict

Neither textual similarity nor a single source score establishes a conflict. First align subject, predicate, units, market, channel, product version, time, and semantic qualifications. Then examine predicate exclusivity and incompatibility of values. Non-overlapping intervals, distinct markets, or legitimate multiple values do not automatically constitute a conflict. Unknown or partially overlapping scope requires review; unknown must not be treated as worldwide applicability.

| Situation | Fictional example | Suggested disposition |
| --- | --- | --- |
| Legitimate scope difference | M1 warranty 12 months; M2 24 months | Maintain separately; prohibit unconditional merging |
| Same-scope incompatibility | 12 and 24 months for the same M1 direct-sales policy interval | Register candidate conflict; hold new publication pending review |
| Temporal difference | New policy starts in 2027 | Retain the old interval and new version; avoid premature release |
| Unit or condition difference | 10 hours versus 600 minutes for the same measurement | Normalize and review; do not equate different tests |
| Insufficient evidence | Industry leadership with no comparison data | `unknown` or `pending`; do not publish as fact |
| Inappropriate source role | A reseller promotes a commercial warranty as a statutory right | Check the original policy and jurisdiction; do not expand rights on this basis |

Adjudication records should include the conflict scope, original evidence, owner, changes to facts or wording, rationale, and resolution time. A more recently published source is not necessarily stronger evidence for an earlier period. Commercial warranty terms cannot substitute for statutory consumer rights. This study makes no legal determination about a specific jurisdiction.

When credible counterevidence challenges a verified claim, mark it `conflicted` or open a conflict event and hold new publication according to risk. Existing content may need withdrawal or a pending-verification notice. Review may confirm the original value, revise the claim, split it by scope, or retain an unknown result. Preserve historical versions and adjudication records rather than deleting earlier records to conceal problems. If all evidence is insufficient, the correct action may be to decline a definite answer.

## 7. From claims to content: the cross-channel expression contract

### 7.1 Expression may vary, but factual strength must not expand

The Claim Matrix should constrain factual expression rather than replace creative brand work. A channel expression contract specifies eligible claim versions, mandatory conditions, evidence-link requirements, expressions requiring separate approval, and how to degrade gracefully when information is incomplete. Language, order, examples, and tone may vary; subject, value, polarity, modality, comparator, scope, and essential conditions must be preserved.

Publication objects retain `claim_id@version`, template version, `content_id@content_version`, channel, language, content location, and approval record. Content across channels derives from a common knowledge snapshot without needing to be word-for-word identical. Generate an expression only when channel and query scope are known, the claim is current, evidence is sufficient, disclosure and approval checks pass, and necessary conditions survive in the actual expression. LLM-generated text requires semantic verification and appropriate human review. The presence of template fields does not establish that the resulting language is semantically correct.

| Channel | Permitted transformation | Required check |
| --- | --- | --- |
| Brand website | Embed facts within narrative | Do not turn aspirations into accomplished outcomes |
| Product pages and structured data | Parameterized expression | Consistent model, units, scope, and visible page content |
| FAQ | Rewrite around a user query | Clarify missing market or answer by market |
| Short video | Narration, subtitles and visual illustration | Essential conditions perceptible with the claim, not only hidden notes |
| Authorized third-party content | Appropriate editing and attribution | Authorization, versions, sources, and correction contact |

For short video, the [Multimodal GEO and MFC study](../../retrieval-and-recommendation/02/doubao-multimodal-geo.en.md) already treats consistency across modalities as a fact-level evaluation problem. The contract here supplies the governed claim versions and mandatory conditions against which narration, subtitles, and visual information may be reviewed; it does not redefine MFC or its metrics.

Google Search's official generative-AI optimization guide states that fundamental SEO remains relevant and that generative search does not require special schema.org markup [11]. The JSON in this study is therefore an internal enterprise data contract, not a special markup requirement of public search engines. This design neither mandates ClaimReview nor requires publishing the full matrix. Enterprises may expose appropriate structured data for genuine product attributes under platform rules; marketing assertions should not masquerade as independent fact checks.

### 7.2 Template and query examples

A practical template binds named slots to a reviewed claim version rather than letting an editor supply arbitrary values. For example, a warranty FAQ template can be versioned as `TPL-WARRANTY-FAQ@1`; its inputs are `entity_id` (resolved to the canonical display name), `predicate` (rendered as commercial warranty), `value`, `unit`, `qualifiers.market`, `qualifiers.channel_scope`, `qualifiers.valid_from`, and `qualifiers.valid_to_exclusive`. The channel expression records the selected claim version and template version; if any essential slot is unavailable, it returns clarification or a hold rather than an incomplete factual assertion. The following is a specification excerpt, not executable template code.

```yaml
template_id: TPL-WARRANTY-FAQ
template_version: 1
claim_ref: CL-01@1
channel_id: faq
predicate: commercial_warranty_months
required_parts: [entity, predicate, unit, value, market, channel_scope, interval]
missing_required_part: hold_or_clarify
zh: "{entity} 在 {market} {channel_scope} 渠道的商业保修为 {value} {unit}，政策适用期 {valid_from} 至 {valid_to_exclusive}（不含终点）。"
en: "{entity} has a commercial warranty of {value} {unit} for {channel_scope} sales in {market}, under the policy from {valid_from} to {valid_to_exclusive} (exclusive)."
```

For CL-01, a website could say: “X V2 carries a 12-month commercial warranty for direct sales in M1, under the policy effective from January 1, 2026, to January 1, 2027 (exclusive).” An FAQ may answer “How long is the warranty if I purchase X V2 directly in M1?” using the same fact. A video could say “For direct sales in M1, X V2 carries a 12-month commercial warranty under the 2026 policy.” The same perceptible video frame or narration should also show the applicable interval from 2026-01-01 to 2027-01-01 (exclusive). All are simulated expressions, not actual service policies.

CL-03 could be expressed as “Within the M1 direct-sales applicability scope, X V2 was measured to run for 10 hours under T1 (record applicable from 2026-01-01 to 2027-01-01, exclusive).” It must not become “10 hours of runtime under any conditions.” If the necessary limitations cannot be communicated fully in a short format, choose a different claim that can be expressed completely or omit the assertion rather than trying to repair a misleading meaning through a hidden link.

For “How long is the X V2 warranty?” the user's language does not establish the sales market. Ask for clarification or distinguish M1 direct sales (12 months) from M2 direct sales (24 months), with corresponding policy intervals. Do not select the longer warranty by default as a brand advantage. Map evidence to each answer claim, then evaluate factual accuracy, core claim recall, and citation support using [Part II](../02/geo-evaluation-framework.en.md); do not confuse enterprise publication coverage with model recall.

## 8. Lifecycle management and publication acceptance

### 8.1 Version dependencies and change impact

When a claim version changes, trace the reverse dependencies from `claim_id@version → content_id@content_version`. Distinguish factual corrections, changes in real-world validity, evidence withdrawal, approval revocation, and wording changes. A wording-only change may create a new content version; a change in claim meaning must not inherit old evidence decisions. A Trace ID can link changes, adjudication, publication, and observation events but cannot replace claim and content identifiers.

For updates, first freeze affected new releases, then create or revise the claim version and reassess evidence and channel expressions. Review regenerated content and replace or withdraw controlled old content. Immutable revisions, uniqueness constraints, transactions, and version-bound approvals can prevent race conditions in which new versions are used for generation but old ones are referenced at submission. Retain necessary history subject to lawful retention and privacy obligations. Corrections to third-party copies can only be requested under lawful authorization; search indexes and generated answers cannot be guaranteed to update immediately.

```mermaid
graph TD
    A["Evidence or Claim Change"] --> B["Freeze Affected Release"]
    B --> C["Review Scope and Conflict"]
    C --> D{"Approved Revision"}
    D -->|No| E["Hold or Withdraw"]
    D -->|Yes| F["Resolve Version Dependencies"]
    F --> G["Regenerate and Review Content"]
    G --> H["Publish or Replace"]
    H --> I["Verify Controlled Content"]
    I --> J["Observe External Answers"]
    J --> K["Record Residual Issues"]
    K --> C
```

*Figure 2. Change-impact and correction workflow. External observation provides feedback, not a guarantee of synchronization.*

### 8.2 Process metrics and hard gates

The knowledge-governance layer may use the following disaggregated metrics. They must not be conflated with the six-dimensional external GEO evaluation in Part II, nor should an aggregate score obscure critical factual errors.

| Metric | Numerator | Denominator |
| --- | --- | --- |
| Evidence coverage | In-use claim versions with reviewed, sufficient, valid evidence | All in-use claim versions |
| Qualifier completeness | Reviewed expression instances retaining all required qualifiers | All publication expression instances requiring review |
| Publication dependency traceability | Publication dependencies resolving to the precise claim version | All publication dependencies that should exist |
| CorrectionCoverage | Controlled dependencies corrected or withdrawn and reviewed | Controlled dependencies due for correction by the deadline |

Qualifier completeness counts a claim's specific occurrence within a content version; two appearances of one claim require separate review. Establish the dependency denominator through an independent content inventory and claim extraction, rather than counting only links already registered in the system, which would inflate coverage when links are missing. Report unreviewed and unknown counts. The ratios use all items requiring review as their denominator; unknowns are not successes, are reported separately, and are not automatically factual errors. A zero denominator is N/A. CorrectionCoverage retains the definition from Part IV, with content-to-claim-version associations as the unit; updating one page does not establish that every dependency has been corrected. Report unresolved conflicts, overdue reviews, and correction time separately.

For high-risk claims awaiting publication, a proposed hard gate blocks assertions with missing essential qualifiers, unresolved entities, unadjudicated same-scope conflicts, insufficient evidence, missing authorization, or expired approvals. This is an internal acceptance-policy recommendation, not an external platform requirement. Where complete verification is necessary, the design target may be full compliance; actual coverage targets and thresholds depend on business risk, samples, and cost. No universal industry-optimal threshold is claimed. If an important fact remains unknown, an explicitly uncertain answer and a verification path are preferable to concealing the problem in an average score.

## 9. Synthetic case: warranties, measurements, and channel changes

All elements of this case are fictional. M1/M2 are abstract markets, X V2 a fictional product, and T1 an abstract test condition. Dates demonstrate rules. Research status: Simulation.

| Claim version | Content | Review status |
| --- | --- | --- |
| CL-01 v1 | M1 direct-sales commercial warranty, 12 months, 2026 | Verified and approved (simulated) |
| CL-02 v1 | M2 direct-sales commercial warranty, 24 months, 2026 | Verified and approved (simulated) |
| CL-03 v1 | M1 direct-sales applicability scope, 10 hours measured under T1, 2026 | Verified and approved (simulated) |
| CL-04 v1 | First in the M1 market | Unverified draft (simulated) |

The first three share a half-open validity interval from 2026-01-01 to 2027-01-01 and a review deadline of 2026-12-20. The ranking candidate has a time interval but lacks a comparison population, measurement method, and evidence, so it cannot be approved.

| Claim version | Evidence set | Interpretation |
| --- | --- | --- |
| CL-01 v1 | EV-01; EV-05 is a syndicated copy | EV-01 simulates sufficient support; the copy adds no known origin group |
| CL-02 v1 | EV-02 | M2 policy cannot replace M1 policy |
| CL-03 v1 | EV-03 + EV-04 | Joint review of the results and matching test protocol |
| CL-04 v1 | None | Not eligible for publication as fact |

Executable assets: [synthetic JSON data](claim-matrix.synthetic.json) · [Python validation program](validate_claim_matrix.py). Run in the same directory:

```bash
python validate_claim_matrix.py
```

The program uses the Python 3 standard library and accesses no real business data, language models, or commercial platforms. The input fields `scope_match`, `covers`, and `jointly_sufficient` represent stipulated human judgments, not semantic conclusions proven automatically. `channel_fields` describes annotated mandatory fields in the expression under review; it is not automated natural-language analysis. The program demonstrates exact scope matching, temporal gates, joint evidence, conflict blocking, and reverse dependencies for a current knowledge snapshot. It does not replace Part IV's bitemporal resolution or production-grade authorization controls.

| Synthetic test | Expected and observed outcome |
| --- | --- |
| Correct M1 / M2 warranty and CL-03 joint evidence | Allow |
| Wrong or unknown market, wrong sales channel | Reject scope match |
| CL-04 lacks approval | Disallow |
| Remove T1 condition, unit, or subject | Missing required information |
| Revoke joint sufficiency, make protocol internal, unavailable, expired or scope-mismatched | Insufficient public evidence |
| Inject open conflict or contradictory link | Hold or require review |
| Reach review deadline or exclusive validity endpoint | Review due or no longer current |
| Change CL-01 to v2 without new evidence links | Insufficient public evidence |
| Two supportive original/copy links for CL-01 | One known common-origin group |
| Find CL-01 v1 publication dependencies | FAQ-M1 v1, WEB-M1 v1 |
| Alter a value without a new version, use an unregistered version, or duplicate a version key | Invalid claim version |
| Omit predicate, value, or measured modality | Required information missing |
| Revoke disclosure, remove required evidence coverage, or omit the evidence locator | Not approved or insufficient public evidence |

All 33 synthetic assertions passed in the executed run. An additional integrity gate rejects unregistered or duplicated version keys and supplied records that differ from their registered version; it does not establish immutability of the underlying storage. The program also verifies that 3 of the 4 candidate claims in the baseline snapshot pass the simulated publication gate. This 3/4 describes only the selected fixture's candidate-claim pass fraction; it is not in-use claim evidence coverage and cannot estimate a real enterprise or platform's pass rate. CL-01 v2 is unpublished and exists only as a test of non-inheritance of v1 evidence approval.

## 10. Proposed validation: can factual quality improve external answer quality?

Synthetic tests establish only that the program behaves as specified, not that a Claim Matrix improves GEO visibility. Two separate research tasks should evaluate practical value rather than combining internal rule compliance and external platform outcomes into one measure.

| Item | Controlled internal experiment | External generative-engine observation or experiment |
| --- | --- | --- |
| Question | Can qualifier retention and evidence mapping reduce erroneous publication? | Does governed content improve observable factual answer quality? |
| Control | Same approved evidence, document-based manual editing vs claim-contract editing | Match topics or product groups; stagger updates of existing genuine content and retain controls |
| Main outcomes | Critical errors, missing qualifiers, dependency completeness, review time | Part II's FA, core claim recall, CSR, ECC; report mentions and recommendations separately |
| Conditions | Fixed source materials, tasks, languages, editor permissions; random or crossover allocation by content block | Fixed queries, regions, languages, known model modes, and times; record observable indexing and competitor changes |
| Limitations | Editor familiarity, reviewer differences, cost | No direct control of external retrieval, versions, caches, or generation |

**Protocol (not yet executed):** Start with 30 independent tasks as an exploratory internal pilot, stratified by risk and language and covering identity, specification, policy, comparison, and causal claims. Two independent reviewers blindly assess extraction and publication results against original narratives and evidence; retain and adjudicate disagreements. Control input facts and available evidence and record time, critical errors, unknowns, rework, and unregistered dependencies in both groups. Thirty is a proposed pilot size, not a power-calculated requirement; a formal study must determine sample size using pilot data, expected effects, and clustering structure. Do not improve scores simply by splitting more easy claims: use a fixed independently reviewed target-proposition set and separately count omissions and introduced errors.

External research should use a fixed Gold Snapshot, query variants, and repeated observations. Distinguish factual accuracy from citation support in advance, retain failed and indeterminate outputs, and avoid selectively reporting correct screenshots. Cluster repeated runs by query or topic and report uncertainty. Compare the same query groups before and after publication or use staggered matched controls, while checking content changes, accessibility, temporal trends, and other interventions. Without defensible identification conditions, report associations and observations only, not causal incrementality. Citations, mentions, recommendations, and commercial outcomes remain distinct events.

A falsifiable hypothesis is that, under identical approved facts and working conditions, claim-contract editing reduces critical qualifier omissions and version errors. If blinded review finds no improvement, increases in error, or maintenance costs exceeding acceptable business limits, revise atomization rules and governance investment. External answer improvement is a separate hypothesis: it may fail because the external information environment has not updated even if the internal experiment supports the design.

## 11. Enterprise implementation and applicability

A minimal implementation requires neither a graph database nor a large knowledge platform. Begin with high-impact product specifications, corporate relationships, credentials, and service policies. Extract claims from approved documents and establish stable IDs, essential qualifiers, evidence locations, owners, review dates, and publication dependencies. A controlled multi-table system can support initial governance. Relational queries, bitemporal databases, graph models, or automation become more relevant when multiple markets, versions, sources, and frequent updates create sufficient complexity.

Business Fact Owners should adjudicate facts and evidence; the brand team should manage narratives and expression; legal or compliance personnel should review authorization and wording as appropriate to risk; and engineering and content teams should maintain version dependencies and publication gates. Complete one exercise involving evidence withdrawal, policy change, and conflict resolution before extending scope. For high-risk assertions without clear evidence or applicability, prioritize governance over broader distribution. Base maintenance investment on error impact, update frequency, and actual use, not the largest possible claim count.

Four main limitations apply. Atomization requires semantic judgment; sources may be wrong or missing; synthetic checks cannot determine real-language entailment, detect all real-world conflicts, or authenticate documents; and external channels cannot be guaranteed to correct content. The public reference design is also not a production-grade authorization, auditing, legal compliance, or data-retention solution. No real enterprise cost, external-answer improvement, incremental recommendation, or commercial return data are available; the study cannot serve as an effectiveness guarantee.

## 12. Conclusion

Entity governance asks who or what is being discussed. Claim governance asks which assertions about that object hold, and under what conditions. The Claim Matrix connects brand narrative, factual evidence, user questions, channel content, and change records. It is not a replacement for brand strategy or a means of manufacturing more crawlable text.

Qualifier-preserving atomization, joint evidence review, channel expression contracts, and version dependencies refine the preceding engineering architecture. The synthetic example verifies specific deterministic controls. Real-text extraction, human-review burden, multilingual quality, and external generative-search outcomes still require measurement. A more reliable enterprise GEO system should state clear facts when evidence exists, correct them when conditions change, and acknowledge uncertainty when evidence is missing. That capability deserves independent evaluation even when external visibility does not immediately change.

## References

[1] Aggarwal, P., et al. (2024). GEO: Generative Engine Optimization. *KDD 2024*. [arXiv](https://arxiv.org/abs/2311.09735) · [Full text](https://arxiv.org/html/2311.09735v3).

[2] Min, S., et al. (2023). FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation. *EMNLP 2023*, 12076–12100. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.741/) · [Full HTML text](https://arxiv.org/html/2305.14251).

[3] Wei, J., et al. (2024). Long-form factuality in large language models. *NeurIPS 2024*. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/937ae0e83eb08d2cb8627fe1def8c751-Abstract-Conference.html) · [Full text](https://arxiv.org/html/2403.18802).

[4] Hu, Q., Long, Q., & Wang, W. (2025). Decomposition Dilemmas: Does Claim Decomposition Boost or Burden Fact-Checking Performance? *NAACL 2025*, 6313–6336. [ACL Anthology](https://aclanthology.org/2025.naacl-long.320/) · [Full HTML text](https://arxiv.org/html/2411.02400).

[5] Kim, H.-G., Jun, T.-S., & Lee, T. (2026). Atomic Contrastive Verification: Fine-Grained Fact-Checking via Claim Decomposition and Knowledge Graph-Grounded Contrastive Reasoning. *Mathematics*, 14(10), 1769. [Publisher full text](https://www.mdpi.com/2227-7390/14/10/1769).

[6] 何富威、张仕斌、卢嘉中、李晓瑜 (2025). 融合大语言模型和证据抽取的事实核查模型 [Fact Verification Model Integrating on Large Language Model and Evidence Extraction Modules]. *Journal of Wuhan University (Natural Science Edition)*, 71(4), 485–494. [Bibliographic record and abstract](https://www.sinomed.ac.cn/article.do?ui=2025494912).

[7] Xu, R., Li, G., & Sheng, V. S. (2026). GAVEL: Evidence-Contract Debate with Mechanized Scrutiny for Provenance-Grounded Fact-Checking. *Findings of ACL 2026*, 35907–35920. [ACL Anthology](https://aclanthology.org/2026.findings-acl.1789/).

[8] Liao, J., & Wang, Y. (2026). Retrieve Few, Verify Many: Segment-Level Evidence Reuse for Long-Form Factuality Assessment. *Findings of EMNLP 2026*, 33740–33753. [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1584/).

[9] W3C (2013). PROV-O: The PROV Ontology. W3C Recommendation. [Specification](https://www.w3.org/TR/prov-o/).

[10] W3C (2017). Shapes Constraint Language (SHACL). W3C Recommendation. [Specification](https://www.w3.org/TR/shacl/).

[11] Google Search Central. Google’s guide to optimizing for generative AI features on Google Search. [Official documentation](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Accessed 2026-12-08.

## Subsequent open-source implementation (2026-12-10)

[Claim Matrix v0.1.0](https://github.com/QiujingQuinn/claim-matrix/releases/tag/v0.1.0) has been released as standalone software building on this study's reference implementation. The [software repository](https://github.com/QiujingQuinn/claim-matrix) provides local claim and evidence governance, publication-rule checks and version/dependency queries. See the versioned release for verification scope, limitations and separate licensing. This update does not change the original synthetic validation or the status of the proposed empirical research.

## About the author

秋鲸 Quinn is an independent researcher focused on generative AI, GEO, AEO, Personal Agents, Agentic Commerce, and enterprise brand strategy. Combining technical research with enterprise practice, Quinn explores information distribution, commercial ecosystems, and intelligent growth in the agent era.

[GitHub](https://github.com/QiujingQuinn)

[Series index](../README.md) · [Research Collection](../../../README.md) · [Copyright Notice](../../../COPYRIGHT.md)
