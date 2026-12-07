# Enterprise GEO Engineering Practice (IV): Building a Sustainable Entity Governance System for Brands

[简体中文](entity-governance-system.md) · **English**

**Author:** 秋鲸 Quinn

## Abstract

Entity resolution (ER) and entity linking (EL) help identify the real-world objects represented by records or textual mentions. They cannot, by themselves, ensure that identity knowledge remains valid as organizations rename themselves, ownership changes, products evolve, and operating relationships differ across markets. Extending the GEO Identity Layer, this article proposes an Entity Governance System for enterprise generative engine optimization (GEO). It connects stable identifiers, identity boundaries, qualified relational claims, evidence provenance, bitemporal history, conflict resolution, controlled publication, organizational accountability, and external answer monitoring. A runnable synthetic case demonstrates how to update an operating relationship without overwriting history, prevent conflicting publication, reconstruct evaluation baselines, and establish a correction loop. The central thesis is that identity is not the result of a one-time resolution task but a continuing organizational knowledge-governance capability. The framework is an engineering design, not a description of proprietary generative engines or empirical evidence of optimization gains.

**Keywords:** GEO; entity governance; Identity Layer; knowledge graphs; bitemporality; provenance; claim governance; conflict management

## 1. Research problem: From correct identification to sustained reliability

[Enterprise GEO Engineering Practice (I)](../01/enterprise-geo-engineering.en.md) frames GEO as a problem of facts, evidence, and knowledge infrastructure. [Part II](../02/geo-evaluation-framework.en.md) develops computable and reproducible evaluation, while [Part III](../03/geo-identity-layer.en.md) addresses entity resolution, relation binding, and identity validation. This article focuses on maintaining those results rather than proposing another resolution algorithm.

The entity linking survey by Shen et al. [1] and BLINK [2] address mappings from textual mentions to knowledge entities. Swoosh [3] studies cross-record matching and merging; Bhattacharya and Getoor [4] incorporate relationships into collective entity resolution. Together, these works illustrate why identity involves more than string normalization, although their tasks, inputs, and outputs differ.

Enterprises face a further problem: historical reports remain accessible after a brand changes its regional operator; former company names remain in use after renaming; a product name may stay constant while its specifications change between versions. A previously correct relation can become incorrect when applied to the wrong time or market.

We therefore distinguish three tasks. ER determines whether records represent the same entity; EL maps mentions to knowledge entities; Entity Governance manages the lifecycle, validation responsibilities, and publication status of entities and relations. Governance supplies candidates and constraints for resolution and receives feedback from resolution and observation. It is not merely a downstream step.

The research question is how an enterprise can determine which identity claims remain valid as knowledge changes, what supports them, who is accountable for them, and which publications require revision. For external engines, the objective is to improve the supply of verifiable information and monitor answers, not to guarantee a fixed engine representation.

## 2. Foundations: Knowledge graphs, provenance, and continuous updates

Hogan et al. [5] situate knowledge graphs in the context of data models, semantics, identity, context, and validation. Paulheim [6] distinguishes graph completion from error correction. Database provenance research by Cheney et al. [7] motivates retaining information about the origin and derivation of data. Applying these ideas to GEO requires separate treatment of entity equivalence, relation validity, and publication permissions.

Co-occurrence of a brand and a company does not establish ownership; production documents do not establish operating rights; validation of a relation does not authorize publication of an entire contract. A graph is a logical representation rather than proof of truth. A relational database can implement the same structure without requiring a graph database.

W3C PROV-O [8] provides vocabulary for data entities, activities, responsible agents, and derivations. SHACL [9] supports validation of RDF graph constraints, such as required fields or relation-object types. Satisfying structural constraints does not establish the truth of a business claim.

Recent research also addresses ongoing maintenance. A 2026 journal pre-proof by Mendula et al. [11] investigates entity-resolution drift, incremental updates, and rebuilding in evolving knowledge graphs. Its results depend on particular data and experimental settings and cannot be directly generalized to brand GEO. The relevant implication is that incremental updates should not be assumed to repair previous matching mistakes automatically. High-impact merges, splits, and relation changes require retrospective review and revalidation.

## 3. Data contract: Identity claims beyond isolated triples

We retain the Entity Matrix, Claim Matrix, Evidence Matrix, Query Matrix, Channel Matrix, and Knowledge Hub defined in earlier articles. Alias, Conflict, Publication, and Change Event are supporting governance objects rather than competing core matrices.

```math
c=(s,p,o,q),\qquad G=(V,\mathcal{C})
```

Here $s,p,o$ denote the subject, predicate, and object; $q$ contains market, valid time, version, jurisdiction, and other qualifiers. `claim_id` identifies a claim record, and `version` identifies its revision. Evidence associations target specific versions. The graph $G$ has node set $V$ and edge set $\mathcal{C}$ of qualified relational claims. The relation graph is a projection of governed claims rather than a separate source of truth.

| Logical object | Minimum fields and purpose |
| --- | --- |
| Entity | `entity_id`, `entity_type`, `canonical_name`, `status`; stable identity and type |
| Alias | `entity_id`, `name`, `language`, `market`, `valid_from`, `valid_to_exclusive`, `status`; name scope |
| Claim | `claim_id`, `version`, `entity_id`, `predicate`, `value`, `qualifiers`, `status`; scoped factual assertion |
| Evidence | `evidence_id`, `source_url`, `locator`, `verified_at`, `access_scope`; source and access rights |
| Claim–Evidence | `claim_id`, `version`, `evidence_id`, `support_status`; supports, refutes, partially supports, or pending |
| Conflict | `conflict_id`, `claim_versions`, `scope`, `decision`, `owner`; conflict and decision rationale |
| Publication | `content_id`, `claim_versions`, `channel_id`, `published_at`, `status`; publication dependencies |
| Change Event | `event_id`, `affected_ids`, `recorded_at`, `actor`, `reason`; audit trail |
| Query / Observation | `query_id`, `observation_id`, `gold_version`; target claims and external measurement |

```mermaid
flowchart TD
    E[Entity Matrix] --> C[Claim Matrix]
    A[Alias records] --> E
    V[Evidence Matrix] --> B[Claim Evidence links]
    B --> C
    C --> H[Knowledge Hub]
    F[Conflict register] --> H
    T[Change events] --> H
    H --> P[Approved publication]
    Q[Query Matrix] --> O[Observation]
    P --> N[Channel Matrix]
    O -. feedback .-> H
```

*Figure 1. Governance objects connected to the existing Knowledge Hub.*

A claim can have multiple evidence items, and an evidence item can support several claims. Evidence counts do not replace assessment of independence, relevance, or validity.

## 4. Identity Boundary: Stable IDs, aliases, and changes of entity

A stable ID does not imply an immutable real-world object. A company may retain its ID after renaming if the legal entity continues. Mergers, splits, brand transfers, and new product versions require an explicit identity-boundary decision; name similarity cannot determine ID inheritance. Merging must preserve source IDs, the decision rationale, and historical mappings. Erroneous merges should be reversible, followed by review of affected relations, evidence, and publications.

| Name record | Governance treatment |
| --- | --- |
| Current alias | Verified current name, available for resolution within its scope |
| Historical alias | Previously valid name, retained with temporal bounds for historical queries |
| Deprecated alias | No longer preferred for new content; continuing identity must be assessed separately |
| Invalid candidate | Misspelling unrelated to the target, homonym, or similar object; retain exclusion evidence |
| Ambiguous candidate | Insufficient information or multiple plausible entities; do not force a binding |

An invalid candidate is not a true alias and must not enter publicly published alias lists or `sameAs` links. Exclusion rules may also change as evidence evolves. A historical name can later be used by another entity, so unconditional global redirects are unsafe.

Entity types and business roles must also be distinguished. One legal entity can perform both operating and manufacturing roles, but brands, trademarks, and companies should still be modeled separately. Use explicit predicates such as `operated_by`, `manufactured_by`, `trademark_held_by`, and `part_of`. Use `owned_by` only after defining the asset and scope of ownership.

## 5. Bitemporality: Real-world validity and system recording time

Part III distinguishes `valid_from`, `valid_to_exclusive`, `recorded_at`, and `verified_at`. This article adds a bitemporal perspective that preserves the intervals during which different versions were visible to the system. The 2026 systematic review by Neelamegam et al. [10] examines valid time and transaction time in historical tracking. The following is a simplified bitemporal implementation, not a claim of conformance with a complete database standard.

```math
B(c;t,u)=I_v(t)\,I_r(u)
```

$B(c;t,u)$ indicates whether claim version $c$ is valid at real-world time $t$ and visible at system snapshot time $u$; The indicator $I_v(t)$ equals 1 if $t$ belongs to the validity interval and 0 otherwise; $I_r(u)$ equals 1 if $u$ belongs to the system visibility interval and 0 otherwise. $[v_s,v_e)$ is the validity interval and $[r_s,r_e)$ the system visibility interval. Both are half-open. A known absence of a fixed end may be represented by an open interval; an unknown end must remain explicitly unknown and subject to review rather than automatically becoming indefinite.

Consider fictional BRAND-A. COMPANY-C operated the brand in market M1 before a change to COMPANY-B effective on 2026-09-01. The verified change entered the enterprise system only on 2026-10-01. COMPANY-D remains the operator in M2.

| Claim version | Market | Operator | Real-world validity | System visibility |
| --- | --- | --- | --- | --- |
| CL-OP-001 v1 | M1 | C | 2025-01-01 to 2027-01-01 | 2025-01-02 to 2026-10-01 |
| CL-OP-001 v2 | M1 | C | 2025-01-01 to 2026-09-01 | From 2026-10-01 |
| CL-OP-002 v1 | M1 | B | 2026-09-01 to 2028-01-01 | From 2026-10-01 |
| CL-OP-003 v1 | M2 | D | 2025-01-01 to 2028-01-01 | From 2025-01-02 |

Querying M1 on 2026-09-15 with the system snapshot of that day yields C. Querying the same real-world date using the 2026-10-02 snapshot yields B. These results describe different things: what the system knew at the time and what later validation established about that date.

`verified_at` records completion of verification, while `next_review_at` specifies the review deadline. Neither is the actual expiration date of a relation. Future-effective relations must not be published prematurely as current facts. Historical tests should retain their Gold Snapshot; retrospective reassessment may be performed separately, with differences between baselines disclosed.

## 6. Evidence provenance, conflict detection, and status management

Raw records, normalized claims, and published content should have explicit derivation links. PROV-O's Entity, Activity, and Agent can be mapped to evidence or claim versions, validation or transformation activities, and responsible people or organizations. A PROV Entity is a provenance data object and is not necessarily a business Brand Entity.

Evidence associations should retain a locator (for example a section or page number), support scope, source time, verifier, access restrictions, and a content hash where feasible. A hash can detect content changes but does not authenticate the original document. An accessible source may fail to support a claim; multiple syndicated sources may depend on the same originating evidence.

Three status dimensions should be represented independently:

| Status dimension | Examples |
| --- | --- |
| Validation `status` | `pending`, `verified`, `refuted`, `conflicted`, `unknown` |
| Temporal state (computed for a query) | `future`, `current`, `historical`, `unknown` |
| `publication_status` | `draft`, `approved`, `published`, `withdrawn` |

A historical fact is not a false fact; an unverified claim is not a refuted claim; withdrawal does not establish that a fact never held. `deprecated` describes a name or content item that is no longer preferred, not automatic invalidation of every historical claim.

Different objects with overlapping validity intervals constitute a candidate conflict only when the role is defined as exclusive within the same market and applicable scope. A single-value constraint must not be imposed on manufacturing or distribution relationships that allow multiple parties.

```math
\max(v_{s,i},v_{s,j}) < \min(v_{e,i},v_{e,j})
```

The inequality describes overlap of two finite, known intervals $I_i,I_j$. Unknown scope, containment relations, and cross-market scopes need additional rules or review. A detected conflict is a signal for adjudication, not automatic proof that a claim is false.

```mermaid
flowchart TD
    A[New evidence or change] --> B[Validate identity and scope]
    B --> C{Evidence sufficient}
    C -->|No| D[Pending review]
    C -->|Yes| E{Conflicting exclusive claim}
    E -->|Yes| F[Adjudicate and retain history]
    F --> B
    E -->|No| G[Commit reviewed revision]
    G --> H{Disclosure and approval}
    H -->|Yes| I[Publish scoped claim]
    H -->|No| J[Keep internal]
```

*Figure 2. From new evidence to conflict handling and controlled publication.*

Adjudication should depend on the claim, scope, source authority, and evidence rather than mechanically choosing the newest webpage. Retain the original records and decision rationale. When evidence is insufficient, mark the claim pending and suspend new publication of high-risk relations instead of generating an apparently definite substitute.

## 7. From internal knowledge to public knowledge: Traceable publication

The internal Knowledge Hub is governed reference knowledge, not absolute ground truth. Conclusions can change with new evidence. Contracts, authorizations, disputes, review notes, and audit records may be retained under internal controls. The public layer exposes only approved, disclosable claims and appropriate evidence. Evidence that external readers cannot inspect must not be represented as independently public evidence.

```math
P=\{c\in K: V(c)\land S(c)\land D(c)\land A(c)\}
```

$P$ denotes the approved public claim set and $K$ the current knowledge snapshot. $V(c)$, $S(c)$, $D(c)$, and $A(c)$ respectively denote the Boolean conditions `verified`, `in_scope`, `disclosable`, and `approved`; all four must hold. High-risk claims, facts not authorized for disclosure, and insufficiently supported assertions must not receive weaker treatment merely to pursue GEO.

Retain `content_id → claim_id@version` dependencies. Websites, FAQs, product documents, and structured data can derive from one approved snapshot, but each channel must be checked for qualifier loss. Changes to source claims should produce an impact list separating owned content, authorized channels, and uncontrolled external sources. Corrections to third-party sources can only be requested through lawful and contractual means and subsequently monitored; neither acceptance nor instantaneous index updates can be guaranteed.

Access control must be applied before retrieval and export. Public content must exclude internal file paths, customer information, contract text, secrets, and unauthorized material. Internal historical retention is also subject to data minimization, lawful retention periods, and deletion obligations; not every record needs to be stored forever.

## 8. Fact Owner: Governance extends beyond the content team

Enterprise identity knowledge is distributed across organizational functions. A Fact Owner is accountable for verification, review, and correction of a particular fact category, rather than a single administrator who owns every fact. Approval cannot substitute for evidence.

| Fact category | Suggested accountable role | Collaborators and reviewers |
| --- | --- | --- |
| Legal entities, trademarks, and ownership | Legal or authorization management | Brand, corporate governance |
| Brand names and historical names | Brand | Legal, regional teams |
| Product identity, versions, and specifications | Product | Quality, supply chain |
| Manufacturing, distribution, and market operations | Supply chain or regional lead | Legal, business teams |
| Data contracts and publication dependencies | Technology or data governance | Content, business leads |
| External anomalies and correction acceptance | Monitoring or quality team | Relevant Fact Owner |

This is an adaptable organizational example, not a mandatory staffing structure. Small enterprises can assign several roles to one person but should retain clear approvals for critical relations. Conflicts of interest or high-risk changes warrant independent review. Each fact class should have review intervals, triggers, risk levels, and an internal SLA. Major events, such as ownership changes, warrant event-triggered review rather than waiting for a monthly update.

## 9. Query Test: Turning identity boundaries into measurable tasks

Test sets should derive from both the Entity Graph and real user demand. Generating questions from the graph alone may omit natural phrasing or underspecified cases. Preserve demand sources, query variants, scope, Gold Snapshot, and annotation rules.

| Test type | Synthetic example | Expected judgment |
| --- | --- | --- |
| Positive | Who operates the brand in M1 on 2026-10-02? | B |
| Negative | Does C still operate in M1? | No; explain historical bounds |
| Temporal | Who operated in M1 on 2026-08-15? | C |
| Market-specific | Who operates in M2 on 2026-10-02? | D |
| Ambiguous | Who operates this brand? | Clarify market or explain each scope |
| Role contrast | Does the operator necessarily own the trademark? | Ownership cannot be inferred from operation |
| Alias / boundary | Do similar names represent the same entity? | Verified alias mapping or abstention |

Current knowledge must not overwrite historical test labels. Each Observation retains `observation_id`, `query_id`, `variant_id`, engine and mode, time, market, raw answer, `gold_version`, and annotation status. In negative and ambiguous tests, appropriate clarification or abstention may be the expected response and should not automatically count as an error under the positive EIA protocol. As in Parts II and III, use stratified repeated sampling and report failures and indeterminate outcomes. A single correct answer cannot demonstrate successful governance.

## 10. From monitoring scores to a governance loop

Retain FA, CSR, and ECC from Part II and EIA, ECR, abstention, RA, TBA, and MBA from Part III without redefining their denominators. Internal process measures complement, but do not represent, external AI rankings.

```math
\mathrm{ReviewPassOnTime}=\frac{|K_v|}{|K_d|},\qquad\mathrm{CorrectionCoverage}=\frac{|I_c|}{|I|}
```

$K_d$ is the set of critical claim versions due for review in the current window; $K_v$ is the subset verified against evidence and passed on time. $I$ is the set of controlled publication dependencies due for update by a specified deadline; $I_c$ is the subset corrected or withdrawn and verified. Each dependency is a content-to-claim-version association; updating one page does not automatically establish that every dependency has been checked. Report N/A for zero denominators and distinguish overdue, unresolved, and inapplicable cases. Also report unresolved conflict counts, oldest unresolved incident age, risk events, and correction duration. Prefer counts over percentages for small samples.

| Observable external symptom | Internal objects to inspect first | Inference limit |
| --- | --- | --- |
| Correct name, wrong entity | Alias, Entity, candidate boundaries | Does not prove an internal engine linking failure |
| Correct entities, wrong relation | Claim, relation predicate, Evidence | Does not identify a particular article as the cause |
| Current answer uses old relation | Bitemporal records, stale content, syndication | Does not guarantee immediate recovery after correction |
| Local relation generalized globally | Qualifier, publication content | Does not reveal hidden retrieval from output alone |
| Citation fails to support claim | Claim–Evidence, citation locator | A real citation does not establish a true claim |

A controlled system may expose candidate, retrieval, and generation logs. Public engines allow validation of hypotheses only within their observable interfaces. Record error labels separately from suspected causes.

```mermaid
flowchart TD
    K[Governed Knowledge Hub] --> A{Identity Gate passed}
    A -->|Yes| B[Controlled publication]
    A -->|No| F[Correction queue and Fact Owner]
    B --> C[External information environment]
    Q[Versioned query and gold snapshot] --> D[External answer observation]
    C -. observable output .-> D
    D --> E[Validate and classify]
    E --> F[Correction queue and Fact Owner]
    F --> K
    F --> G[Update affected publications]
    G --> B
```

*Figure 3. Entity Governance Loop. Dashed edges indicate external observation feedback rather than control over an engine.*

Apply the Identity Gate before publication to critical claims, evidence, temporal and market qualifiers, and permissions. The risk gates in Parts II and III concern observation-based evaluation and correction acceptance. When an error is detected, record impact and ownership, repair knowledge, content, or annotation rules, and repeat the same test protocol. Internal remediation and external answer recovery are separate events. Continue monitoring if external errors persist. Observing zero errors does not prove zero underlying risk.

## 11. Synthetic case: Runnable bitemporal relation validation

The following example uses the fictional records from Section 5. Dates are ISO day-granularity values and M1/M2 are abstract markets. To simplify the code, `recorded_to_exclusive=null` means the system record has not been closed; all real-world validity intervals in this case are known. The relation object is represented as `value.entity_id`, consistent with previous articles.

```json
{
  "claim_id": "CL-OP-002",
  "version": 1,
  "entity_id": "BRAND-A",
  "predicate": "operated_by",
  "value": {
    "entity_id": "COMPANY-B"
  },
  "qualifiers": {
    "market": "M1",
    "valid_from": "2026-09-01",
    "valid_to_exclusive": "2028-01-01"
  },
  "recorded_at": "2026-10-01",
  "recorded_to_exclusive": null,
  "status": "verified",
  "publication_status": "approved",
  "evidence_ids": [
    "SYNTH-CL-OP-002-1"
  ]
}
```

The complete minimal dataset and assertions appear in the Python 3 example below. It invokes no external models and needs no third-party libraries. `resolve` is only a snapshot-query function for the exclusive operating relationship in this case. It is not a replacement for general entity resolution, evidence verification, or complete database constraints.

```python
from copy import deepcopy

# Fictional, day-granularity records with known validity intervals.
def claim(cid, ver, operator, market, start, end, recorded, closed=None):
    return {
        "claim_id": cid, "version": ver,
        "entity_id": "BRAND-A", "predicate": "operated_by",
        "value": {"entity_id": operator},
        "qualifiers": {"market": market, "valid_from": start,
                       "valid_to_exclusive": end},
        "recorded_at": recorded, "recorded_to_exclusive": closed,
        "status": "verified", "publication_status": "approved",
        "evidence_ids": [f"SYNTH-{cid}-{ver}"]
    }

records = [
    claim("CL-OP-001", 1, "COMPANY-C", "M1", "2025-01-01",
          "2027-01-01", "2025-01-02", "2026-10-01"),
    claim("CL-OP-001", 2, "COMPANY-C", "M1", "2025-01-01",
          "2026-09-01", "2026-10-01"),
    claim("CL-OP-002", 1, "COMPANY-B", "M1", "2026-09-01",
          "2028-01-01", "2026-10-01"),
    claim("CL-OP-003", 1, "COMPANY-D", "M2", "2025-01-01",
          "2028-01-01", "2025-01-02"),
]

def in_interval(t, start, end):
    return start <= t and (end is None or t < end)

def resolve(rows, market, valid_time, system_time):
    if market is None:
        return "unknown"
    candidates = []
    for row in rows:
        q = row["qualifiers"]
        if (row["entity_id"] == "BRAND-A"
            and row["predicate"] == "operated_by"
            and q["market"] == market
            and in_interval(valid_time, q["valid_from"],
                            q["valid_to_exclusive"])
            and in_interval(system_time, row["recorded_at"],
                            row["recorded_to_exclusive"])):
            candidates.append(row)
    # Never silently drop a conflicting or unreviewed in-scope record.
    if any(r["status"] in {"pending", "conflicted", "unknown"}
           for r in candidates):
        return "review_required"
    eligible = [r for r in candidates if r["status"] == "verified"]
    operators = {r["value"]["entity_id"] for r in eligible}
    if len(operators) > 1:
        return "conflict"
    if not operators:
        return "unknown"
    if not any(r["publication_status"] == "approved" and r["evidence_ids"]
               for r in eligible):
        return "review_required"
    return next(iter(operators))

assert resolve(records, "M1", "2026-09-15", "2026-09-15") == "COMPANY-C"
assert resolve(records, "M1", "2026-09-15", "2026-10-02") == "COMPANY-B"
assert resolve(records, "M1", "2026-08-15", "2026-10-02") == "COMPANY-C"
assert resolve(records, "M2", "2026-08-15", "2026-10-02") == "COMPANY-D"
assert resolve(records, "M1", "2026-09-01", "2026-10-01") == "COMPANY-B"
assert resolve(records, None, "2026-09-15", "2026-10-02") == "unknown"
assert resolve(records, "M1", "2028-01-01", "2026-10-02") == "unknown"
extra = claim("CL-OP-X", 1, "COMPANY-X", "M1", "2026-09-01",
              "2027-01-01", "2026-10-01")
assert resolve(records + [extra], "M1", "2026-09-15", "2026-10-02") == "conflict"
pending = deepcopy(extra)
pending["status"] = "pending"
assert resolve(records + [pending], "M1", "2026-09-15", "2026-10-02") == "review_required"
blocked = deepcopy(records)
blocked[2]["publication_status"] = "draft"
assert resolve(blocked, "M1", "2026-09-15", "2026-10-02") == "review_required"
print("10 synthetic assertions passed.")
```

| Validation task | Expected result |
| --- | --- |
| Old snapshot, 2026-09-15, M1 | COMPANY-C |
| New snapshot, retrospective 2026-09-15, M1 | COMPANY-B |
| New snapshot, 2026-08-15, M1 | COMPANY-C |
| New snapshot, same date, M2 | COMPANY-D |
| Missing market or outside known validity | unknown |
| Inject another operator for the same time and market | conflict; refuse publication |

These tests validate data selection and conflict logic, not commercial engine identification. Production implementations need additional handling of unknown scope, multi-valued relations, concurrent transactions, access control, evidence approvals, merges and splits, and audit events, with independent risk-based tests.

## 12. Minimum viable system, limitations, and conclusion

Do not begin with the largest possible knowledge graph. Enterprises can start with a relational database or an access-controlled multi-table system for a limited number of valuable Brand, Company, Product, and Trademark entities and critical relations. The first milestone should cover stable IDs, independently versioned claims, evidence associations, publication permissions, and at least one complete change-management exercise. The second should introduce scoped query sets and observational feedback. Graph queries, automated dependency tracking, and continuous entity resolution become relevant when record volume, update frequency, and cross-market complexity justify the investment.

This article is a public reference architecture rather than an implementation-results report. It does not quantify governance cost, error reduction, external answer recovery time, or business incrementality using longitudinal enterprise data. Bitemporal records and constraints cannot resolve false evidence, unavailable sources, or third-party sources that remain stale. Future research can evaluate conflict-detection delays, remediation completeness, and external error recurrence using authorized, de-identified longitudinal data with predefined observation protocols and controls.

From knowledge engineering and evaluation to identity resolution and lifecycle governance, the core objects remain Entity, Claim, Evidence, and Observation. The enduring enterprise requirement is not merely a more uniform brand description. It is a knowledge system that can explain who an entity is, when and where its relations hold, why evidence is sufficient, who validates the claims, and how errors are corrected.

**Identity is not the result of a one-time resolution task; it is a continuing organizational knowledge-governance capability.**

## References

[1] Shen, W., Wang, J., & Han, J. (2015). Entity Linking with a Knowledge Base: Issues, Techniques, and Solutions. *IEEE Transactions on Knowledge and Data Engineering*, 27(2), 443–460. [DOI](https://doi.org/10.1109/TKDE.2014.2327028).

[2] Wu, L., Petroni, F., Josifoski, M., Riedel, S., & Zettlemoyer, L. (2020). Scalable Zero-shot Entity Linking with Dense Entity Retrieval. *EMNLP 2020*, 6397–6407. [ACL Anthology](https://aclanthology.org/2020.emnlp-main.519/).

[3] Benjelloun, O., Garcia-Molina, H., Menestrina, D., Su, Q., Whang, S. E., & Widom, J. (2009). Swoosh: A Generic Approach to Entity Resolution. *The VLDB Journal*, 18(1), 255–276. [DOI](https://doi.org/10.1007/s00778-008-0098-x).

[4] Bhattacharya, I., & Getoor, L. (2007). Collective Entity Resolution in Relational Data. *ACM Transactions on Knowledge Discovery from Data*, 1(1), Article 5. [DOI](https://doi.org/10.1145/1217299.1217304).

[5] Hogan, A., et al. (2021). Knowledge Graphs. *ACM Computing Surveys*, 54(4), Article 71. [DOI](https://doi.org/10.1145/3447772).

[6] Paulheim, H. (2017). Knowledge Graph Refinement: A Survey of Approaches and Evaluation Methods. *Semantic Web*, 8(3), 489–508. [DOI](https://doi.org/10.3233/SW-160218).

[7] Cheney, J., Chiticariu, L., & Tan, W.-C. (2009). Provenance in Databases: Why, How, and Where. *Foundations and Trends in Databases*, 1(4), 379–474. [DOI](https://doi.org/10.1561/1900000006).

[8] W3C. (2013). PROV-O: The PROV Ontology. W3C Recommendation, 30 April 2013. [Specification](https://www.w3.org/TR/2013/REC-prov-o-20130430/).

[9] W3C. (2017). Shapes Constraint Language (SHACL). W3C Recommendation, 20 July 2017. [Specification](https://www.w3.org/TR/2017/REC-shacl-20170720/).

[10] Neelamegam, G., Bhogal, J., Samimi, P., & Ozturkoglu, O. (2026). Comprehensive insights into bitemporal databases: a PRISMA-guided systematic literature review. *Journal of Data, Information and Management*, 8, 71–96. [DOI](https://doi.org/10.1007/s42488-026-00162-x).

[11] Mendula, M., Futia, G., & Testi, M. (2026). Rebuild or drift: An MLOps framework for continuous Entity Resolution on evolving Knowledge Graphs. *Future Generation Computer Systems*, 108885. Journal pre-proof, available online 14 November 2026. [DOI](https://doi.org/10.1016/j.future.2026.108885).
