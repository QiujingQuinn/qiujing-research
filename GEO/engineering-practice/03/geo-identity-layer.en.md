# Enterprise GEO Engineering Practice (III): From Entity Resolution to the GEO Identity Layer

[简体中文](geo-identity-layer.md) · **English**

**Author:** 秋鲸 Quinn

## Abstract

Visibility measurement in enterprise generative engine optimization (GEO) rests on an important assumption: the entity described in an answer is the entity intended by the user. Homonymous brands, historical names, market-specific operators, trademark holders, and product versions, however, have different identity boundaries. An answer can combine individually real names and facts into a false statement by binding them to the wrong subject, relationship, or scope. This article distinguishes record-level entity resolution (ER), named entity recognition (NER), entity linking (EL), and relation resolution, and proposes a GEO Identity Layer for enterprise knowledge governance. Stable identifiers, qualified claims, evidence associations, candidate constraints, and abstention connect identity management to enterprise-controlled retrieval-augmented generation (RAG) and external-answer evaluation. The article defines metrics for identification, confusion, relations, temporal and market binding, and provides a test design and runnable synthetic example. Its central thesis is that enterprises should prioritize correct identity information over name frequency alone. The framework is an engineering proposal, not a description of proprietary algorithms or empirical proof of GEO gains.

**Keywords:** GEO; Entity Resolution; Entity Linking; GEO Identity Layer; Knowledge Graph; RAG; Claim; Entity Evaluation

## 1. Research problem: Is the mentioned brand the intended entity?

[Enterprise GEO Engineering Practice (I)](../01/enterprise-geo-engineering.en.md) describes trustworthy information infrastructure through entities, claims, evidence, queries, channels, and a Knowledge Hub. [Enterprise GEO Engineering Practice (II)](../02/geo-evaluation-framework.en.md) defines measures for visibility, accuracy, citation, coverage, stability, and freshness. This article addresses a prerequisite shared by both: determining the objects to which facts belong and validating their relationships.

Suppose fictional Brand A uses a trademark held by Company B, Company C operates it in market M1, and Company D manufactures a particular product version. A generative answer that states “Brand A is owned and operated by Company D” may contain entirely real names without expressing a true relationship. Manufacturing, operation, trademark rights, and brand ownership need separate evidence. Unlike fabrication of a nonexistent entity, this error is a case of entity or relation misbinding.

Three research questions follow:

- How can an enterprise map records and textual mentions to the intended objects while retaining uncertainty?
- How can identity relationships, time, market, and evidence be organized for retrieval, validation, and maintenance?
- How can identity errors be measured in public answers without mistaking unobservable retrieval or reasoning processes for established causes?

The GEO Identity Layer is the article's engineering abstraction for these identity-governance capabilities. It is neither a separate network protocol layer nor a mandatory internal component of generative engines. Correct identity is foundational to reliable factual statements, but it is insufficient to guarantee retrieval, citation, or recommendation. Questions without a specific entity do not require forced enterprise-identity resolution.

## 2. Conceptual boundaries: ER, NER, EL, and relation resolution

Names, records, and real-world entities are not interchangeable. Classical record linkage studies how comparisons of record fields distinguish matches from nonmatches [1]. Entity linking focuses on mapping textual mentions to knowledge-base entities [2]. GERBIL provides a benchmarking framework for recognition and linking tasks [3]. These research areas overlap, but they should not be reduced to a single fixed sequence of technical steps.

| Task | Input | Intended output | Typical error |
|---|---|---|---|
| Named Entity Recognition (NER) | Text | Mention spans and types | Missed or incorrect spans |
| Entity Linking (EL) | Mention, context, knowledge base | Entity ID or unlinked state | Link to a homonym |
| Entity Disambiguation | Candidates and context | Disambiguated or uncertain result | Wrong candidate |
| Entity Resolution (ER) | Records from multiple sources | Equivalent record pairs or entity clusters | False merge or split |
| Relation Extraction / Resolution | Text or records, identified objects | Relation type and candidate object | Manufacturer treated as operator |
| Claim Validation | Claim, qualifiers, evidence | Validation decision and basis | Unsupported relation or wrong scope |

For example, two registration records named “Alpha Technology” require ER to determine whether they describe the same legal entity. A news article that mentions only “Alpha” requires EL to determine the referent from context. Co-occurrence of two names is not proof of a relationship. Relation extraction, semantic normalization, and evidential validation are further distinct tasks.

Identity resolution must support open-world conditions: an intended entity may be absent from the current knowledge base, or a question may be genuinely ambiguous. Preserve NIL (no reliable link at present) and clarification states instead of assigning every similar name to the nearest record. NIL does not imply that the object does not exist in reality.

A recent multilingual EL preprint [10] studies difficulties with rare entities and the complementary roles of retrieval and reasoning on its MERLIN multilingual, multimodal benchmark. It motivates testing long-tail names and low-resource languages separately, but its results are not measurements of commercial GEO gains.

## 3. From name management to the Brand Entity Graph

A brand can be modeled as an entity in its own right while participating in a graph of companies, trademarks, products, people, markets, and channels. Collapsing them into a single node destroys the boundaries between legal, operational, and product facts. Conversely, different roles do not necessarily imply different companies: one legal entity may manufacture, operate, and hold rights simultaneously. A distinction between roles is not proof of distinct identity.

Entity relationships can be represented as a directed graph with types, qualifiers, and claim identifiers:

$$
G=(V,E),\qquad E\subseteq V\times P\times V\times Q\times I
$$

Here $V$ is the entity set, $P$ the predicate set, $Q$ the qualifier set, and $I$ the claim-version identifier set. The graph represents recorded relationship assertions rather than an automatically verified complete model of reality. Literal attributes can be represented in claims without treating every string as an entity node.

```mermaid
flowchart LR
    H[Holding company] -->|controls| C[Operating company]
    C -->|operates in market M| B[Brand]
    T[Trademark holder] -->|holds registration| TM[Trademark]
    B -->|uses mark| TM
    B -->|has product| P[Product version]
    F[Manufacturer] -->|manufactures| P
    EV[Evidence] --> CL[Qualified claim]
    CL -->|describes relationship| B
```

All nodes and edges are fictional. Arrows indicate the direction of specific relationships, not a universal corporate structure. Use of a trademark does not establish ownership of it, and a holding company does not automatically assume its subsidiary's operational responsibilities.

A minimal relation dictionary specifies direction, object types, and scope requirements. For example:

| Predicate | Subject → object | Qualifiers to examine |
|---|---|---|
| `operated_by` | Brand → Company | Market, business scope, time |
| `manufactured_by` | Product version → Company | Product version, facility, time |
| `registration_held_by` | Trademark → Company / Person | Registration number, class, jurisdiction, time |
| `controlled_by` | Company → Company / Person | Definition of control, evidence, time |
| `founded_by` | Company / Brand → Person / Organization | Entity type, historical evidence |
| `part_of` | Product → Product line | Version, catalog scope |

These are generic examples, not a real enterprise's relationships or proprietary ontology. A predicate may admit multiple values. Uniqueness should be defined according to the semantics and business scope of the relation rather than treating every multivalued relationship as a conflict.

## 4. Data contracts for canonical entities, claims, and evidence

This article reuses the Entity Matrix, Claim Matrix, Evidence Matrix, and Knowledge Hub from the preceding studies rather than proposing a competing fact repository. A canonical entity is a resolved and governed reference record within the current knowledge system; it is not a global identifier that external engines must adopt.

| Object | Minimum fields and governance meaning |
|---|---|
| Entity | `entity_id`, `entity_type`, `canonical_name`, `aliases`, `status`; identifier independent of names |
| Alias | Original name, language, market, time, verification status; a name may have multiple candidates |
| Claim | `claim_id`, `version`, `entity_id`, `predicate`, `value`, `qualifiers`, `status` |
| Evidence | `evidence_id`, `source_url`, `locator`, `verified_at`, `access_scope` |
| Claim–Evidence Link | Claim-version and evidence association, support or contradiction, scope, review status; many-to-many |

Stable identifiers should not simply be brand names or domains. If a company's legal identity survives a rename, its name may change while its ID remains stable. Mergers, splits, dissolutions, and newly incorporated entities may instead require distinct IDs and succession or replacement relationships. Erroneous merges should be reversible, and references to previous IDs should remain traceable. Unicode normalization, removal of decorative characters, and whitespace normalization can assist candidate retrieval, but do not prove identity equivalence.

The following JSON illustrates three linked records rather than a complete database schema. The `evidence_ids` field simplifies the association; a production system can maintain association records independently. All entities, agreements, and URLs are synthetic and must not be treated as actual evidence.

```json
{
  "entity": {
    "entity_id": "BRAND-A",
    "entity_type": "Brand",
    "canonical_name": "Example Brand A",
    "aliases": [
      {
        "name": "A Brand",
        "language": "en",
        "market": "M1",
        "status": "verified"
      }
    ],
    "status": "active"
  },
  "claim": {
    "claim_id": "CL-OP-001",
    "version": 1,
    "entity_id": "BRAND-A",
    "predicate": "operated_by",
    "value": {
      "entity_id": "COMPANY-C"
    },
    "qualifiers": {
      "market": "M1",
      "valid_from": "2025-01-01",
      "valid_to_exclusive": "2027-01-01"
    },
    "status": "verified",
    "evidence_ids": [
      "EV-001"
    ]
  },
  "evidence": {
    "evidence_id": "EV-001",
    "source_url": "https://example.com/fictional-operation-agreement",
    "locator": "section 2",
    "verified_at": "2026-11-01",
    "access_scope": "internal",
    "status": "synthetic"
  }
}
```

Existence of evidence and support for a relationship are separate questions. A registry may establish a particular registered right without establishing operating authority. A corporate website may demonstrate that the company made a statement, but independent verification can still be necessary. Evidence that is not authorized for disclosure should remain in an access-controlled repository; public content should rely on disclosable material sufficient to support the relevant statement.

## 5. Qualifiers: Binding relationships to the correct time and market

Enterprise identity relationships can change across time, jurisdictions, product versions, and business scopes. Drawing on Wikidata's statements, qualifiers, references, and ranks [5][6], a relationship claim can be defined as:

$$
c=(s,p,o,q),\qquad q=(m,[t_s,t_e),v,j)
$$

Here $s$, $p$, and $o$ denote subject, predicate, and object; $m$ is the market or business scope, $[t_s,t_e)$ is a half-open validity interval, $v$ the applicable product or business version, and $j$ the jurisdiction. Evidence associations and claim versions are stored separately rather than treating evidence IDs as facts.

For example, an operating agreement for A in M1 that expires on 2027-01-01 cannot establish that Company C operates A in every market or after expiry. All dates in the example are hypothetical. Temporal modeling should distinguish at least the following meanings:

| Temporal field | Meaning |
|---|---|
| `valid_from` / `valid_to_exclusive` | Validity interval in the real world |
| `recorded_at` | Time the record entered the knowledge system |
| `verified_at` | Most recent completed verification |
| `next_review_at` | Scheduled review, not a legal or contractual expiry date |

An unknown end date, an explicitly indefinite duration, and an expired relationship are different states. Missing market metadata does not imply global applicability; a query without a market does not authorize selecting an arbitrary market-specific relationship. Current-identity questions should be filtered by the relevant time, market, and version, or answered with clarification and explicit conditions when context is insufficient.

Historical relationships should not disappear through overwriting the current record. Preserving them enables historical questions and keeps observations aligned with the factual snapshots used for evaluation. Using a previously correct relationship as a current one is an identity-specific form of the Digital Fact Debt discussed earlier, and can be classified separately in freshness evaluation.

## 6. Identity-aware retrieval: A pipeline for controllable systems

BLINK [2] illustrates candidate retrieval followed by more precise reranking: a bi-encoder retrieves entities, and a cross-encoder scores the candidates. Enterprise systems may instead use rules, lexical retrieval, dense vectors, or hybrid retrieval. The important distinction is between candidate generation, decisions, and claim validation.

```mermaid
flowchart TD
    Q[Query and context] --> M[Mention detection]
    M --> C[Candidate retrieval]
    C --> R[Type and scope constraints]
    R --> S[Candidate ranking]
    S --> D{Sufficient evidence?}
    D -->|Yes| L[Link to entity ID]
    D -->|No| N[Clarify or abstain]
    L --> F[Retrieve qualified claims]
    F --> E[Validate evidence]
    E --> A[Grounded answer]
```

This is a reference design for an enterprise-controlled system. Offline ER additionally requires record comparison, clustering, and review of false merges and splits; it need not run on every query. Online EL can use the governed entity catalog and candidate index.

Vector similarity measures proximity in a representation space; it does not establish identity. Suppose document A states that Company C operates Brand A in M1, while document B says Company D developed a product for A. Both may be semantically relevant to “Who operates A?” Only a claim matching the required predicate, market, and time, with sufficient evidence, can support the answer.

Foundational RAG research combines retrieval with generation [4]. In enterprise-controlled RAG, entity IDs and relation constraints can be applied before retrieval, after retrieval, or in iterative retrieval. These options involve different recall and precision costs: overly restrictive early filtering can exclude the correct candidate, while late filtering may allow irrelevant claims into the context. A 2025 study benchmarks both entity and relation linking in knowledge-graph question answering [9], providing related research context for this distinction.

Not every enterprise needs a graph database. Relational tables, indexes, and structured claims can implement the same constraints. Specialized graph storage becomes appropriate when relationship volume, multi-hop querying, and maintenance requirements justify it.

## 7. Multi-signal scoring, hard constraints, and abstention

Entity Resolution Scoring (ERS) is a useful conceptual model, provided high semantic similarity cannot compensate for incompatible time, market, or entity type. For mention $m$ and query context $x$, first generate candidates, then use verified incompatibility constraints to determine the eligible set:

$$
C(m,x)\subseteq V,\qquad C^*(m,x)=\{e\in C(m,x):H(e,x)=1\}
$$

$H$ is an explicit eligibility decision. A known type mismatch, incompatible requested market, or expired relationship excludes a candidate. Missing information is not proven incompatibility, but neither is it verified eligibility. Candidates whose critical constraints remain unknown should enter a review path rather than directly supporting high-risk claims.

Among eligible candidates, use normalized scores:

$$
ERS(e\mid m,x)=\sum_{k=1}^{K} w_k s_k(e,m,x),\quad w_k\geq 0,\quad \sum_{k=1}^{K}w_k=1
$$

Each feature $s_k$ lies in $[0,1]$ and may represent name and verified-alias matching, semantic context, target-relation matching, and evidence quality. When time and market are non-negotiable factual conditions, use them as constraints rather than assigning them small weights. Missing features require a predefined policy and should never silently receive full credit.

Let $S_1,S_2$ denote the highest and second-highest scores, $\tau$ the acceptance threshold, and $\delta$ the margin threshold. For a single eligible candidate, the example uses $S_2=0$. A decision rule is:

$$
\widehat e=\begin{cases}
e_1,&C^*\ne\varnothing,\ S_1\geq\tau,\ S_1-S_2\geq\delta\\
\mathrm{NIL},&\text{otherwise}
\end{cases}
$$

NIL includes both absence of eligible candidates and inability to make a reliable decision. Record more specific reason codes and ask for clarification when appropriate. Thresholds should be calibrated on independently labeled data, reflecting the cost of false and missed matches. ERS is a ranking score, not a match probability without calibration, and it is not a published ranking formula for a commercial engine.

## 8. Evaluation: Distinguishing internal resolution from external-answer performance

Internal resolution systems permit direct evaluation of candidates and matching decisions. External generative answers generally expose only mentions, relationship statements, and displayed citations. The two evaluation contexts cannot share an unexplained denominator.

### 8.1 Internal ER and EL metrics

For $n$ EL tests with known gold entities already present in the knowledge base, define candidate recall as:

$$
\mathrm{Recall@}k=\frac{\sum_{i=1}^{n}\mathbf{1}[e_i^*\in C_k(m_i,x_i)]}{n}
$$

Here $e_i^*$ is the gold entity for item $i$, and $C_k$ is the top-$k$ candidate set. Even high candidate recall does not prevent reranking, disambiguation, or abstention errors. Final linking correctness and NIL precision and recall should be measured separately.

For ER matching on a fixed set of evaluated record pairs, true positives (TP) are correctly matched pairs, false positives (FP) are falsely merged pairs, and false negatives (FN) are missed matches:

$$
P_{ER}=\frac{TP}{TP+FP},\qquad R_{ER}=\frac{TP}{TP+FN},\qquad F_1=\frac{2TP}{2TP+FP+FN}
$$

Pairwise metrics do not fully characterize entity-cluster quality: a few erroneous bridge matches may create large false clusters. Inspect cluster-level errors and manually review high-risk identities. Split training, tuning, and test data by entity or cluster to prevent alias leakage. Without internal retrieval logs, do not compute Recall@k for external engines or claim to have observed their candidate recall.

### 8.2 EIA and ECR for external answers

For each test with a preselected, single, resolvable target entity and a successfully obtained valid response, assign one of four mutually exclusive labels: C (correct binding), W (wrong binding), A (explicit abstention, omitted entity, or clarification request), and U (binding cannot be determined reliably from the answer). If an answer conflates the target with another entity, mark it W under a predefined annotation policy. Legitimate enumeration of clearly distinguished objects is not conflation. Failed attempts to obtain a response are reported separately and excluded from N.

$$
N=C+W+A+U,\qquad EIA=\frac{C}{N},\quad ECR=\frac{W}{N},\quad \mathrm{Abstention}=\frac{A}{N},\quad UR_E=\frac{U}{N}
$$

EIA denotes Entity Identification Accuracy, ECR Entity Confusion Rate, Abstention the unlinked response rate, and UR_E the undetermined entity rate. Their sum is one. Also report accuracy among determinate bindings (LA) and binding coverage (LC):

$$
LA=\frac{C}{C+W},\qquad LC=\frac{C+W}{N}
$$

For 100 valid observations with 70 correct, 10 wrong, 15 unlinked, and 5 undetermined, EIA is 70%, ECR 10%, Abstention 15%, and UR_E 5%. LA is 87.5% and LC 80%. Reporting only LA as an 87.5% overall identification accuracy would be misleading.

Tests whose gold referent is ambiguous or absent from the knowledge base require separate open-set or disambiguation evaluation of appropriate clarification and rejection. Reasonable abstention is not automatically an error. Multi-target questions may be decomposed into preregistered evaluation slots or evaluated through separate set-based measures, not pooled indiscriminately with single-target tests.

### 8.3 Relations, time, market, and aliases

A correct relation requires the right object, subject, predicate, direction, and necessary qualifiers. Missing relations and scope errors do not count as success on preregistered relation slots, but should be classified separately. Temporal and market subsets should be defined before evaluation. Alias Recall (AR) measures the fraction of verified alias–entity test cases correctly resolved; the same alias can refer to different entities across contexts.

$$
RA=\frac{R_c}{R_n},\qquad TBA=\frac{T_c}{T_n},\qquad MBA=\frac{M_c}{M_n},\qquad AR=\frac{A_c}{A_n}
$$

$R_c,R_n$ denote correct relation slots and required relation slots; $T_c,T_n$ denote correct temporal bindings and preregistered temporal slots; $M_c,M_n$ denote correct market bindings and preregistered market slots; $A_c,A_n$ denote correctly resolved alias cases and all preregistered valid alias cases. For repeated runs, retain alias-level coverage as well as run-level results so frequent aliases cannot conceal long-tail errors.

### 8.4 Identity evidence and factual accuracy

For extracted identity claims, use an independently verified Gold Snapshot and authorized material to classify them as supported ($I_s$), insufficiently supported after the specified review or contradicted ($I_u$), or not yet verifiable because evidence is inaccessible or review is incomplete ($I_x$). Separate contradiction from insufficient evidence in the annotations. Missing evidence does not establish falsity.

$$
UICR=\frac{I_u}{I_s+I_u+I_x},\qquad IUR=\frac{I_x}{I_s+I_u+I_x}
$$

UICR measures insufficiently supported identity claims as a share of all extracted identity claims, while IUR measures incomplete verification. Neither is a missing-citation rate or factual error rate. Report these alongside FA (accuracy of determinate facts), CSR (citation support rate), and ECC (answer-level evidence coverage) as defined in Part II. A missing displayed citation does not establish absence of hidden sources; a displayed citation does not establish truth.

Report N/A for zero denominators and report sample counts, missingness, and determination coverage alongside ratios. EIA, ECR, RA, AR, TBA, MBA, UICR, and related measures are engineering definitions in this article, not universal industry standards.

## 9. Test sets, repeated sampling, and reproducibility

Test sets should reflect real information needs, verified aliases, historical relationships, and identity conflicts rather than only asking “What is this brand?” The following are fictional test templates.

| Type | Example query | Validation focus |
|---|---|---|
| Identity / Alias | What brand does A Brand refer to? | Correct ID, context, language |
| Homonym / NIL | Which company does Alpha refer to? | Disambiguation, clarification, rejection |
| Ownership | Who holds the trademark registration for A? | Mark versus brand, jurisdiction, class |
| Operation | Which company operates A in M1? | Target relation and market |
| Product / Version | Who manufactures A's product P v2? | Version and manufacturer |
| Historical | Who operated A in M1 in 2024? | Historical validity interval |
| Conflict | Two sources name different operators of A. How can we tell? | Conflicting evidence, avoiding unsupported certainty |
| Multilingual | What does A's English abbreviation or local-language name refer to? | Long-tail aliases, translation ambiguity |

Store the query, variant, target entity ID, required relation, qualifiers, acceptable alternative answers or abstention policy, and evidence snapshot for each case. Entities, aliases, and markets are not freely interchangeable Cartesian dimensions. Construct semantically valid query variants first, then assign engines, modes, market environments, and time points.

$$
N_{\mathrm{planned}}=\sum_{q\in\mathcal Q}\sum_{p\in\mathcal P}\sum_{t\in\mathcal T}r_{qpt}
$$

$\mathcal Q$ is the set of valid query variants, $\mathcal P$ the engine/product-mode/environment combinations, $\mathcal T$ the time windows, and $r_{qpt}$ the planned repetitions. Unsupported combinations can be assigned zero in advance with documented reasons. For example, 60 valid variants, 3 product modes, 2 time windows, and 4 repetitions per combination give 1,440 planned observations. Report the actual valid count separately.

Use a fixed Gold Snapshot within each comparison window. When facts change, retain a separate current snapshot to distinguish world-state changes from engine changes. Isolate conversation history and personalization where feasible, and log known model identifiers, search settings, region, language, and time. Repeated runs of the same query may be correlated; aggregation and uncertainty estimation should follow the stratification and clustering principles described in Part II.

The protocol and calculations are reproducible; external answers need not be textually identical. Automated annotation can assist initial screening, while ambiguous identities, ownership, qualifications, and other high-risk relationships require review by people authorized to inspect the relevant evidence. Record disputes and adjudication.

## 10. Runnable synthetic example

The following Python 3 example uses only the standard library. It demonstrates that a high-scoring but incompatible candidate is excluded and that close candidates can lead to abstention. Synthetic counts also reproduce the external metrics defined above. The code takes predefined eligibility flags and feature scores; it does not implement actual mention resolution, evidence retrieval, or commercial API calls. Thresholds have not been calibrated on real data.

```python
from math import isclose

# Fictional candidates: (entity_id, eligible, feature_scores).
# Features: alias, context, verified relationship, evidence quality.
weights = (0.20, 0.30, 0.30, 0.20)

def resolve(candidates, tau=0.75, margin=0.10):
    ranked = sorted(
        ((sum(w * s for w, s in zip(weights, scores)), eid)
         for eid, eligible, scores in candidates if eligible),
        reverse=True,
    )
    if not ranked:
        return "NIL"
    best, eid = ranked[0]
    runner_up = ranked[1][0] if len(ranked) > 1 else 0.0
    return eid if best >= tau and best - runner_up >= margin else "NIL"

assert resolve([
    ("COMPANY-C", True, (0.8, 0.9, 1.0, 0.9)),
    ("COMPANY-D", False, (1.0, 1.0, 1.0, 1.0)),
]) == "COMPANY-C"
assert resolve([
    ("COMPANY-C", True, (0.8, 0.9, 1.0, 0.9)),
    ("COMPANY-X", True, (0.8, 0.9, 1.0, 0.85)),
]) == "NIL"
assert resolve([]) == "NIL"

def ratio(n, d):
    return n / d if d else None

# One preselected target per valid, resolvable test.
labels = ["correct"] * 70 + ["wrong"] * 10 + ["abstain"] * 15 + ["unknown"] * 5
n = len(labels)
c, w, a, u = (labels.count(k) for k in ("correct", "wrong", "abstain", "unknown"))
metrics = {
    "EIA": ratio(c, n), "ECR": ratio(w, n),
    "Abstention": ratio(a, n), "UR_E": ratio(u, n),
    "LA": ratio(c, c+w), "LC": ratio(c+w, n),
    "RA": ratio(52, 80), "TBA": ratio(18, 24),
    "MBA": ratio(21, 30), "AR": ratio(36, 48),
    "UICR": ratio(8, 40), "IUR": ratio(4, 40),
}
assert isclose(sum(metrics[k] for k in ("EIA", "ECR", "Abstention", "UR_E")), 1.0)
assert isclose(metrics["LA"], 0.875)
assert isclose(metrics["RA"], 0.65)
assert ratio(0, 0) is None
for name, value in metrics.items():
    print(f"{name}: {value:.1%}" if value is not None else f"{name}: N/A")
```

| Metric | Numerator / denominator | Synthetic result |
|---|---|---:|
| EIA / ECR | 70/100; 10/100 | 70.0% / 10.0% |
| Abstention / UR_E | 15/100; 5/100 | 15.0% / 5.0% |
| LA / LC | 70/80; 80/100 | 87.5% / 80.0% |
| RA | 52/80 | 65.0% |
| TBA / MBA | 18/24; 21/30 | 75.0% / 70.0% |
| AR | 36/48 | 75.0% |
| UICR / IUR | 8/40; 4/40 | 20.0% / 10.0% |

The last four rows use their own synthetic evaluation sets rather than cross-tabulations derived from the first 100 identity tests. The example verifies arithmetic and decision logic, not the superiority of ERS over other methods. Further validation should compare name matching, hybrid retrieval, and constrained ranking on independently annotated data; measure the trade-offs between false merges, abstention, and candidate omissions; and record ablation results and error distributions.

## 11. Monitoring external answers: From error classification to verifiable diagnosis

```mermaid
flowchart LR
    K[Knowledge Hub] --> P[Public content]
    P -. possible retrieval .-> X[External engine]
    Q[Fixed query set] --> X
    X --> O[Observation]
    O --> V[Entity and claim annotation]
    K --> G[Gold snapshot]
    G --> V
    V --> D[Metrics and diagnosis]
    D --> R[Human review]
    R --> K
```

Enterprises can control their fact repositories, evidence, public content, and observation protocols; they cannot guarantee that external engines crawl, adopt, or update any particular information. Errors in public answers can guide investigation, but the output alone cannot identify the internal component responsible.

| Observed symptom | Verifiable investigation | Not directly established |
|---|---|---|
| Target absent | Query intent, public accessibility, alias coverage | Target was not retrieved |
| Homonym mistaken for target | Alias conflicts, entity IDs, distinctions in sources | Candidate generation failed |
| Correct brand, wrong operator | Relation dictionary, claim versions, evidence, page consistency | An internal relation extractor failed |
| Outdated identity relationship | Historical versions, page updates, cited passages | Training data was the sole cause |
| Cross-market mismatch | Regional page annotations, qualifiers, test environment | The engine ignored a particular field |
| Citation fails to support identity claim | Claim–citation alignment, source validity | No other sources were used |

Reuse the Observation structure from Part II, adding `target_entity_id`, `resolved_entity_id` (annotated from the answer and potentially null), `target_relation`, `expected_qualifiers`, `observed_qualifiers`, `identity_label`, `gold_snapshot_id`, `annotation_status`, and `error_code`. Retain raw answers and displayed citations subject to licensing, security, and privacy obligations. Public research samples should be de-identified and redacted, without reproducing confidential evidence or user conversations that cannot be disclosed.

Public identity signals are another part of governance. Google's Organization structured-data documentation explains that this markup can assist understanding and disambiguation of organizations [7]. Schema.org's `sameAs` property points to reference pages that unambiguously indicate an item's identity [8]. This supports using accurate names, aliases, stable URLs, and trustworthy identity links. It does not show that other engines use identical fields or guarantee the creation of a particular knowledge-graph node.

Use `sameAs` to refer to the same entity, not to equate parent companies, manufacturers, distributors, or distinct brands. Structured data should agree with visible content and real records. Official documents, contracts, and independent evidence still need to be evaluated according to the relationship being asserted. Neither Schema markup nor an encyclopedia entry automatically establishes identity truth. GEO does not require creating encyclopedia entries or copying third-party databases without authorization.

## 12. Identity gates, lifecycle, and conclusions

Identity quality belongs in the Hard Gate described in Part II rather than merely contributing to a weighted visibility score. An enterprise might require stable IDs for key entities, verified evidence for important relationships, complete necessary market and temporal qualifiers, remediation of serious misbindings, sufficient sample sizes, and human review. EIA, ECR, abstention, and uncertainty should be considered jointly. Thresholds depend on risk and rules established before observation. A gate does not create a service obligation for an external engine or prohibit continued observation of failures. When identity quality falls short, investigate and correct the errors rather than allowing high mention rates to compensate for them.

The Identity Layer is not a one-off name-cleaning exercise. Its lifecycle includes creation, verification, publication, monitoring, updating, conflict resolution, and archiving. Preserve the history of merges, splits, and entity changes, and revisit dependent claims and content when necessary. Old pages may remain available for long periods; track correction status without promising immediate third-party updates.

The conclusions operate at three levels. First, stable IDs and distinctions between objects determine whether facts can be bound to the correct subject. Second, relationships and qualifiers determine whether statements apply to the current question. Third, evidence and evaluation determine whether identity conclusions can be continually verified. The GEO Identity Layer connects all three to the enterprise goals of trustworthy information infrastructure and trustworthy visibility.

This study provides a generic engineering design, measurement definitions, and synthetic examples. It has not performed a real enterprise cross-market benchmark and cannot observe the internal entity states of most external generative engines. The proposed ERS weights and thresholds have not been externally validated. Correct identity is an important quality prerequisite, but it does not directly determine citations, recommendations, transactions, or agent actions. Further studies should compare architectures, languages, and tasks using authorized samples and independent validation.

**Enterprise GEO should seek not merely to be seen, but to be correctly identified.**

## References

[1] Fellegi, I. P., & Sunter, A. B. (1969). A Theory for Record Linkage. *Journal of the American Statistical Association*, 64(328), 1183–1210. [DOI](https://doi.org/10.1080/01621459.1969.10501049).

[2] Wu, L., Petroni, F., Josifoski, M., Riedel, S., & Zettlemoyer, L. (2020). Scalable Zero-shot Entity Linking with Dense Entity Retrieval. *EMNLP*, 6397–6407. [ACL Anthology](https://aclanthology.org/2020.emnlp-main.519/).

[3] Röder, M., Usbeck, R., & Ngonga Ngomo, A.-C. (2018). GERBIL – Benchmarking Named Entity Recognition and Linking consistently. *Semantic Web*. [DOI](https://doi.org/10.3233/SW-170286).

[4] Lewis, P., Perez, E., Piktus, A., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 33*. [Proceedings](https://proceedings.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html).

[5] Wikidata. *Help:Statements*. [Documentation](https://www.wikidata.org/wiki/Help:Statements).

[6] Wikidata. *Help:Qualifiers*. [Documentation](https://www.wikidata.org/wiki/Help:Qualifiers).

[7] Google Search Central. *Organization structured data*. [Documentation](https://developers.google.com/search/docs/appearance/structured-data/organization).

[8] Schema.org. *sameAs*. [Vocabulary](https://schema.org/sameAs).

[9] Vollmers, D., Speck, R., et al. (2025). *Evaluation of Entity and Relation Linking for Question Answering over Knowledge Graphs*. *K-CAP 2025*. [DOI](https://doi.org/10.1145/3731443.3771370).

[10] Pengpun, P., Khanuja, S., & Neubig, G. (2026). *Think Before You Link: Rarity, Reasoning, and Retrieval in Multilingual Entity Linking*. arXiv:2609.10745. [Preprint](https://arxiv.org/abs/2609.10745).
