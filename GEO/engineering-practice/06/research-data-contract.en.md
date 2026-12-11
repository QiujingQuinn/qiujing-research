# Enterprise GEO Engineering Practice (VI): Research Data Versioning, Evidence Provenance, and Reproducible Publication — A Data Contract and Validator

**Author:** 秋鲸 Quinn

[简体中文](research-data-contract.md) · [Research artifacts and recomputation guide](repro/README.md)

## Abstract

Generative Engine Optimization (GEO) studies generative search systems that are continuously changing. Even for the same question, answers, citations, recommendations and accessible evidence may vary with sessions, time, region, personalization and platform updates. Screenshots, mention counts or published formulas alone are insufficient to let another researcher recompute a result, let alone distinguish changes caused by platforms, enterprise facts, annotation rules or sample composition.

Building on enterprise GEO fact governance and the six-dimensional evaluation framework, this study proposes a minimal research data contract for black-box observations: registered planned slots constrain within-bundle record completeness; versioned facts and evidence snapshots fix the objects being checked; explicit failure states and annotation versions preserve denominators and evaluation rules; and a byte-level manifest and deterministic program form a recomputable publication unit. The contract separates inputs, observations, facts, citations, human adjudication and analytical outputs so that citation presence, evidential sufficiency, computational correctness and real-world validity are not conflated.

The accompanying assets include JSON Schema, a fixed protocol, synthetic data, a Python validator, a SHA-256 manifest and recomputation tests. Actual recomputation of eight fictional planned slots matched the fixed expectations, and 39 automated positive and negative tests passed. Verification covers only the specified structural, relational, byte-integrity and computational behavior of the reference implementation. No new real-platform data were collected, and no GEO effect or causal uplift is reported. The contribution is an auditable data foundation for measurement across platforms and collection methods, not an inference about their hidden retrieval mechanisms.

**Keywords:** GEO; research data contract; data provenance; version governance; recomputation; citation audit; generative search

## 1. Research question: Why can a seemingly complete GEO report still be impossible to recompute?

When an enterprise reports a 60% brand mention rate in AI answers, at least five questions need to be answered. What question set was used? Which engines, versions and session conditions? Does the denominator include refusals and failures? Which entity is the target brand? Which version of the facts informed annotation? An identical percentage does not describe the same research object when these conditions differ.

Suppose ten planned tasks yield seven answers and three timeouts, with four of the seven answers mentioning the target. Reporting 4/7 (57.14%) among successful answers and reporting 4/10 (40%) observed mentions among planned tasks answer different questions. The latter does not classify timeouts as non-mentions; the three timeouts must be reported separately, rather than treating unknown answer content as a negative outcome. More seriously, once failures are selectively discarded, another researcher usually cannot reconstruct the omissions from the successful-answer list alone.

Earlier studies in this series establish the semantic foundations:

| Prior study | Inherited concept | New problem addressed here |
| --- | --- | --- |
| [Engineering Practice (I)](../01/enterprise-geo-engineering.en.md) | Claims, evidence, queries and citation monitoring | Freeze observations and analytical inputs as exchangeable assets |
| [Engineering Practice (II)](../02/geo-evaluation-framework.en.md) | Six dimensions: Visibility, Accuracy, Citation, Coverage, Stability and Freshness | Fix the underlying units, denominators, annotations and missingness rules |
| [Engineering Practice (III)](../03/geo-identity-layer.en.md) | Canonical entities and qualified facts | Prevent name confusion through stable entity identifiers |
| [Engineering Practice (IV)](../04/entity-governance-system.en.md) | Real-world validity time and system record time | Pin the fact snapshot used for historical observations |
| [Engineering Practice (V)](../05/brand-story-to-claim-matrix.en.md) | Claim versions, joint evidence and publication gates | Consume governance outputs as research inputs rather than duplicate the governance system |
| [AI Citations Are Not AI Recommendations](../../retrieval-and-recommendation/01/ai-citations-and-recommendations.en.md) | Separate citation, absorption, mention and recommendation | Record observable events and evidential relationships without inferring a hidden causal chain |
| [Enterprise GEO Execution: Baseline Diagnosis](../../enterprise-execution/01/enterprise-geo-baseline-diagnosis.en.md) | Fixed queries and baseline retesting | Preserve comparable version chains for baselines and subsequent observations |

This study neither redefines the six dimensions nor introduces data conformity as a seventh GEO outcome metric. Its research question is: **When a researcher cannot control all the internal states of an external generative engine, how can the report remain recomputable, the observation process auditable, and the scope of the findings identifiable?**

The contribution is a GEO-specific composition of data-contract design and runnable reference code, not the invention of hashing, JSON Schema or provenance theory. It can be tested against explicit counterexamples: removing a planned task's terminal record, replacing raw text, referencing the wrong evidence version or using an expired fact should cause the reference implementation to reject the bundle. Conversely, when semantically false content is structurally valid, the program must not claim that it has established factual truth.

## 2. Related work: From reproducibility principles to enforceable research constraints

### 2.1 Scientific data stewardship and computational reproducibility

The 2019 National Academies report distinguishes consistent results obtained with the same data and computational procedures from independent testing with new data [1]. The FAIR principles address findability, accessibility, interoperability and reusability, extending beyond data files to algorithms and workflows [2]. Accessibility does not require unconditional disclosure of every original record: access controls and permissions may remain necessary.

W3C PROV-O describes how digital assets are generated and derived through entities, activities, agents and their relationships [3]. A PROV entity is an object in a provenance graph, not necessarily the same concept as a brand entity in enterprise GEO. Applied to GEO, a reported metric should be traceable through analytical, annotation and collection activities, rather than merely to a webpage address.

China's current recommended national standard GB/T 43707-2025, *Scientific data provenance metadata*, was issued and implemented on January 24, 2025 [4]. A June 2026 expert commentary published by the National Data Administration likewise emphasizes observational conditions, domain semantics, quality control and reproducibility in scientific datasets [5]. This study verifies the official registry information for the standard but does not map its full clauses or claim conformance or certification.

### 2.2 Challenges specific to generative systems

| Research source | Direct implication for this study | Evidence boundary |
| --- | --- | --- |
| Schulte et al. (2026) [6] | GEO visibility should be measured repeatedly and its variability described as a distribution | Preprint abstract; no reported effect size or sample size is transferred here |
| Pattnayak and Bhatia (2026) [7] | LLM pipeline evaluation needs artifacts such as prompts, judge configurations, retrieval snapshots and intermediate traces; the abstract reports that, in their audit of 55 studies, 75% lacked randomness-control information and 61% lacked intermediate execution traces | Authors' report in an ACL short paper, not GEO-specific industry prevalence; the audit was not recomputed here |
| Baltes et al. (published online in 2026; 2027 volume) [8] | Record visible models, configurations, dates and interaction traces; hosted services cannot be fully frozen | Peer-reviewed methodological guidelines, Section 5.2; a random seed is not a guarantee of determinism |
| Li et al. (2026) [9] | Chinese GEO needs setting-specific datasets and evaluation, considering platforms, domains, strategies and source positions | *Journal of Software* abstract; no transfer of effect estimates from English-language evaluations |
| Kong et al. (2026) [10] | Distinguish directly supplied text, controlled retrieval and live-web access | LIVE-GEO preprint abstract; findings on fictional brands do not establish real enterprise growth |
| Zhang (2026) [11] | An HTTP success status does not establish that meaningful main content was retrieved | Preprint abstract; reported acquisition results are not a universal failure-rate estimate |
| Shyr et al. (2026) [12] | Agreement under repeated conditions and stability across changed conditions should be measured separately and do not replace accuracy | Statistical framework in medical research; its terminology differs from this collection's recomputation convention, and its clinical metrics are not transplanted |

Existing research addresses evaluation transparency, statistical stability, Chinese-language settings, live-web evaluation and source accessibility from different angles. The open-source HELM evaluation framework [13] also exemplifies the value of common scenarios and transparent evaluation. This study does not claim that existing approaches lack data contracts. Instead, it brings these issues together in a minimal, exchangeable and mechanically checkable publication object under the particular constraints of enterprise GEO. Tool capabilities were reviewed through public documentation; no independent comparative performance experiment was conducted.

## 3. Recomputation, rerunning a protocol, and independent replication

Disciplines use reproducibility, replicability and repeatability differently. Following the operational convention of this research collection, and distinguishing it from [1] and [12]:

| Level | Operational definition in this study | Success criterion |
| --- | --- | --- |
| Recomputation | Hold published inputs, annotations, code and analytical conditions fixed | Recalculated results match within the stated precision or tolerance |
| Reproduction | Execute collection and analysis again according to the documented protocol | The workflow can be rerun, with actual environmental differences and deviations reported |
| Replication | Collect new samples independently and test the original findings | Findings are assessed against prespecified statistical or substantive criteria |

With hosted generative models, researchers may be unable to recover historical indexes, model routing, personalization states or even precise build identifiers. Rerunning a study at a later date should therefore not be expected to produce word-for-word identical answers. Recomputing fixed data and measuring the stability of an external engine are distinct tasks. The latter requires repeated-measurement design, dependence structures, temporal drift and uncertainty to be documented; deterministic script tests cannot substitute for it.

This study completes synthetic recomputation at the first level. It supplies part of the protocol structure needed for the second, without rerunning a real-platform experiment. Independent replication has not been performed. Empirical studies require additional collection, authorization and statistical design.

## 4. The research data contract: From observation logs to verifiable analytical units

### 4.1 Data objects and relationships

A research bundle comprises three connected components: an ex-ante research plan, observed outcomes and adjudication, and version-fixed computation and publication. This is an agreement about what researchers record, not an assumption about platform APIs.

```mermaid
flowchart TD
    Q["Query and condition versions"] --> P["Preplanned slots"]
    P --> R["Terminal states and raw text"]
    G["Pinned gold snapshots"] --> P
    R --> C["Displayed citations and source snapshots"]
    R --> A["Frozen human annotations"]
    C --> A
    G --> A
    A --> M["Metric computation and report"]
    R --> M
    P --> M
    M --> B["Versioned publication bundle"]
    B --> V["Manifest verification and recomputation"]
```

*Figure 1. Recording, evaluation and publication dependencies in GEO research. Arrows denote research data dependencies, not causal mechanisms inside a model.*

The study uses JSON Schema Draft 2020-12 [14] for structural constraints and a separate program for cross-object rules. The accompanying [schema](repro/schema/dataset.schema.json) is a minimal text exchange profile; it does not attempt to cover multimodal interactions, transactions or an entire enterprise knowledge graph.

| Data object | Unique or versioned key | Essential fields and relationships |
| --- | --- | --- |
| Study snapshot | `study_id`, `data_version` | Protocol, schema, annotation and analysis versions; observation window, evidence kind, disclosure scope and licensing note |
| Query | `query_id`, `query_version` | Exact question, intent, language and target entity ID |
| Condition | `condition_id` | Platform, mode, visible version, region, pseudonymous account, session, memory, authorization and native interface or API |
| Planned slot | `slot_id` | Query version, condition, replicate number and pinned gold snapshots; unique composite key |
| Run | `run_id` | Slot, terminal state, timestamp, raw path and failure reason |
| Gold snapshot | `gold_snapshot_id` | Claim ID and version, entity, predicate, value, qualifiers and validity interval |
| Source snapshot | `evidence_id`, `evidence_version` | Source URL, retrieval time, locator, source type, origin group, optional text, access and disclosure permissions |
| Citation | `citation_id` | Answer run, displayed URL and optional evidence-version key |
| Annotation | `annotation_id` | Adjudicated target mention on a successful answer, reviewer, version and rationale |
| Claim–Evidence link | `link_id` | Run, citation, raw text span, matching gold, evidence version and relationship label |

See the [data dictionary and protocol](repro/protocol.md) for the complete field types, null rules and collection instructions. A citation URL is a displayed event; an evidence URL is the source actually examined by the researcher. They may differ after permitted redirects or resolution, and both should be retained. Complete claim recall beyond target claims, fine-grained span disambiguation and joint evidential sufficiency require extensions; the minimal implementation cannot compute them directly.

### 4.2 Preplanned slots: Preventing failed samples from disappearing

A saved answer is not evidence that other tasks did not occur. Establish an enumerable plan first, with a unique combination of query version, condition and replicate number, then record a terminal state for every slot. Large studies may freeze a stratified sampling or scheduling table rather than use a fully crossed design.

Let $P$ be the planned-slot set, $R$ the set of terminal records, and $s(r)$ the slot referenced by record $r$. Require:

$$
\sum_{r \in R} I(s(r)=p)=1,\qquad p\in P
$$

Here $I$ is an indicator function. Each terminal record must also reference a slot in $P$. This checks **record completeness**, not the experiment's completion rate. Unattempted slots must be explicit. The reference implementation supports a single terminal record per slot and does not allow retries to overwrite it. If real studies use multiple attempts, extend the contract with an Attempt event table, or predefine separate slots in a new protocol revision, preserving every attempt.

| State | Operational definition | Raw text requirement |
| --- | --- | --- |
| `success` | A substantive answer was obtained; factual correctness is not implied | Required |
| `zero_result` | Explicit empty-result state, not simply the absence of the target from an answer | Visible empty-result information required |
| `refusal` | Explicit refusal | Refusal information required |
| `timeout` | Prespecified waiting limit exceeded | Nullable; reason required |
| `error` | Technical or execution error | Nullable; reason required |
| `inaccessible` | Attempt made, but access unavailable within permitted scope | Nullable; reason required |
| `not_run` | Planned but not attempted | Null timestamp and raw path; reason required |

**Counterexample and independent plan anchoring.** If an unattempted slot and its terminal record are both deleted and the manifest regenerated, within-bundle validation may still pass. The equation therefore applies only to the registered plan; it cannot prove that the plan was frozen before collection. In real studies, independently retain a digest of queries, conditions, slots, gold snapshots, protocol and window before collection, with trustworthy timing and custody records. Retain the original digest and reasons for any plan revision. The validator optionally compares `--expected-plan-sha256` against an independently supplied digest; without it, only within-bundle checks apply. A matching digest alone establishes neither registration time, authorization nor representativeness.

Technical failure, failure to satisfy a user's need, absence of an entity and inability to adjudicate are different events. An answer that explicitly states a brand is unsuitable is not a technical failure. Prespecify which states enter the denominator of each GEO metric, and report missing counts alongside it. Filtering to successful cases after inspecting outcomes generally cannot represent all real user interactions.

### 4.3 Observation environment: Record visible state, not invented internal settings

A native client and an API displaying the same model name may differ in system prompts, retrieval and personalization. Treat `interface` as an explicit condition field, and record visible version, mode, region, language, session state, memory state and authorization. Use `null` for an undisclosed model version, `unknown` for an unknown memory state, and `not_applicable` where the corresponding enumeration permits it; unknown is not equivalent to off.

Use offset-aware timestamps. This implementation adopts a restricted RFC 3339 [15] format and a half-open observation window. Real studies should also retain task-relevant exposed settings, prompt context, latency and interface changes. Research on long-term memory or multi-turn tasks needs a session event chain rather than just the final answer. Pseudonymous account IDs are for within-study matching; real account names, login credentials and re-identifiable profiles must not enter public files.

## 5. Data versioning and evidence provenance: Protect historical reports from today's facts

### 5.1 Versioning is a set of independent change axes

| Change axis | Example | Governance rule |
| --- | --- | --- |
| Schema | A field type or constraint changes | New structural version and migration rules; no silent mutation under an old version |
| Protocol | Target, sampling, control condition or stopping rule changes | New protocol version with reasons for revision |
| Data | New observations, transcription corrections or redacted exports | New snapshot; retain history or authorized tombstone records |
| Query / Claim / Evidence | Text, fact scope or source content changes | Independently versioned objects; old observations remain bound to old snapshots |
| Annotation | Guidelines, adjudication or semantic judging configuration changes | New annotation version; do not overwrite earlier annotations |
| Analysis | Denominator, weight, threshold or implementation changes | Pin code and dependencies; recompute the same data and explain differences when needed |

A report is identified by a vector of versions rather than a single file date. At minimum, fix the data snapshot, protocol, schema, annotation, analytical code and dependency environment, and anchor them to a commit or archival identifier. The reference implementation demonstrates this using separate version fields and fixed expected results; it cannot track cross-version history automatically or enforce an organization's immutable-storage policy.

Suppose an enterprise changes a warranty policy in June, and May's answers are annotated again in July. Two different questions arise: whether historical answers match the facts effective in May, and whether current retesting reflects the new policy after June. The former must not overwrite May's snapshot with July's current facts. Following the fourth study's bitemporal design, a production system should record both real-world validity time and system record time. The minimal gold snapshot checks only `valid_from` and `valid_to` against observation time and uses the data version to preserve the fact set adopted in the study. Full bitemporal querying and historical revision ledgers are not implemented.

### 5.2 Evidence provenance does not establish model reliance

Distinguish three evidential relationships:

- The platform displayed a citation in a particular answer: an observable event.
- The researcher accessed and recorded a source's content and location at a particular time, allowing human assessment of support for a claim.
- Whether the model actually relied on that source when generating the answer: generally unidentifiable from an external answer and visible citations alone.

Identical URLs do not guarantee identical page contents. A shared domain does not establish independence, and different domains may republish the same material. `origin_group` supports subsequent human assessment of independence; a recorded value does not establish it. Source snapshots should retain retrieval time, location and source type. Failed acquisition, empty application shells, restricted access and subsequent source changes must be disclosed. Evidence obtained later establishes what was available at retrieval time, not necessarily the content at generation time.

The reference implementation requires the target fact version to be pinned to the slot and the claim text span to exist in the raw answer; it binds the citation to the same run and source version. Relationship labels are `supports`, `partially_supports`, `contradicts`, `unrelated` and `unknown`. These are human annotation labels in this exchange profile; richer claim-level categories can extend it in line with the earlier CAMR study. Without an accessible archived source, only an `unknown` support relationship is allowed in this profile. Even when a file exists, the program cannot automatically establish evidential sufficiency, common-origin attribution or data authenticity.

## 6. Reproducible publication: Structural validity, byte integrity and semantic trust are not interchangeable

### 6.1 Three types of verification and publication responsibilities

| Level | What can be checked | What cannot be checked |
| --- | --- | --- |
| Structure and relationships | Field types, keys, references, terminal states, validity and version consistency | Whether facts are true in the real world |
| Byte integrity | Whether specified files match byte digests in a trusted reference manifest | Source identity, authentic collection, legal rights or the truth of historical timestamps |
| Research and rights review | Human review of evidence relationships, sampling bias, permissions and conclusion scope | Cannot be completed by an automated validator alone |

Compute SHA-256 digests over original bytes using the algorithm specified in NIST FIPS 180-4 [16]. The manifest design draws on the path and checksum ideas of BagIt RFC 8493 [17], but the bundle is not a complete BagIt implementation. For file $f_i$, define:

$$
h_i=\mathrm{SHA256}(b_i)
$$

where $b_i$ denotes the original bytes. The validator compares computed digests with manifest expectations and requires the core files and referenced raw files to match the manifest inventory. It does not regenerate the manifest before validation, as that would treat the object under test as its own trusted reference.

If an attacker changes both data and manifest, their digests can still agree. Anchor the manifest or full snapshot to a trusted commit, signature or independent archive; where identity or time must be established, use an appropriate signature and trusted-time mechanism. A file digest is neither a digital signature nor authentication of data truth. Changes to line endings, encoding or serialization also change byte digests. Preserve original files and normalize only in a derived layer, not implicitly during verification.

### 6.2 Data layers and research rights

Real projects should distinguish a private raw layer (append-only or preserved as non-overwritten snapshots), a cleaning and redaction layer, a frozen annotation layer, and an analysis and public-release layer. Each transformation should record input and output identifiers, actor or software version, time, reason and permission. PROV-O can inform this design, but the supplied JSON implementation is neither a full PROV-O serialization nor a certification.

Public research artifacts need not disclose all sensitive enterprise data. With appropriate authorization, publish permissible subsets, dictionaries, synthetic fixtures and computational code, explaining how restrictions limit external recomputation. Do not publish unauthorized consumer conversation histories, client knowledge bases, account identities, credentials or full third-party content. Hashes can themselves leak matching information for low-entropy sensitive values; ordinary hashes of personal identifiers are not adequate anonymization.

For data subject to privacy deletion duties, retain suitable non-identifying change or deletion records and delete the original material as required. Reproducibility is not a justification for indefinite retention of personal information. Permission to access a third-party page, permission to redistribute its full text, and permission to cite it are also distinct.

## 7. Minimal runnable implementation and synthetic verification

### 7.1 Implementation scope

The [reference implementation](repro/README.md) contains a structural schema, research protocol, fixed synthetic data, raw text, validator, expected results, dependency versions and tests. JSON Schema checks fields, types, enumerations and basic structure. Python explicitly checks the restricted date-time and HTTP(S) URL formats, as well as composite keys, references, conditional state requirements, observation windows, gold validity, annotation versions, raw spans and manifest consistency. Validation rejection exits with code 1; success exits with code 0. The program reads local files only and makes no network or model calls; dependency installation separately requires an authorized package source.

```text
repro/
├── README.md
├── protocol.md
├── dataset.json
├── raw/
├── schema/dataset.schema.json
├── validate.py
├── expected-summary.json
├── requirements.txt
├── tests/test_contract.py
└── manifest.sha256
```

Core invocation (see the accompanying README for detailed installation):

```bash
cd repro
python -m pip install -r requirements.txt
python validate.py --check-expected
python -m unittest discover -s tests -v
```

The validator rejects specified counterexamples, including duplicate JSON members, path traversal, symbolic links, hash mismatches and missing or duplicate slots. It uses code and schema in a trusted local directory and is not a security sandbox for malicious files. Arbitrarily large or untrusted inputs, remote schemas, filesystem races, sophisticated attacks and cross-platform compatibility require further security engineering.

### 7.2 Fixed synthetic protocol and results

The target is a fictional desk lamp, `LAMP-A`. The fixture has one question, one fictional condition and eight planned slots. All dates, answers and annotations are constructed; no AI engine was run. The two-year warranty statement in successful answer R1 has a fictional evidence source, but omits its market qualifier, so it is manually labeled partially supported. This tests whether the data can express citation presence without full evidential support, not model capability.

| Terminal state | Count |
| --- | ---: |
| `success` | 4 |
| `zero_result` | 1 |
| `refusal` | 1 |
| `timeout` | 1 |
| `error` | 0 |
| `inaccessible` | 0 |
| `not_run` | 1 |
| Total planned slots | 8 |

Two successful answers are labeled as mentioning the target, one as not mentioning it, and one as indeterminate. Let $N$ denote the planned count, $U$ the unattempted count, $S$ the success count, and $Y$, $B$ and $K$ the yes, no and unknown counts among successful answers, respectively; $S=Y+B+K$. Define three **data and annotation diagnostics** for the fixture:

$$
C_{attempt}=\frac{N-U}{N}
$$

$$
C_{label}=\frac{Y+B}{S}
$$

$$
M_{known}=\frac{Y}{Y+B}
$$

A zero denominator produces `null` (not applicable), not 0%. `M_known` is a conditional mention rate among successful, adjudicable answers; it is not the formal GEO mention rate defined in the second study or the mention probability over all planned tasks. Real reports must establish eligibility by metric in the research protocol, separately reporting failures and unknowns.

| Recomputed item | Fixed expectation | Actual program result |
| --- | --- | --- |
| Attempt coverage | 7/8 | 87.5% |
| Known-label coverage of successful answers | 3/4 | 75.0% |
| Conditional mention rate of adjudicable successful answers | 2/3 | 66.67% (rounded) |
| Displayed citation records | 1 | 1 |
| Claim–evidence relationship records | 1 | 1 |

Treating all indeterminate answers as non-mentions or all as mentions gives simple missingness sensitivity bounds of 2/4 to 3/4, or 50%–75%, within the four successful answers. These are not confidence intervals or population estimates over all attempts. They illustrate why reporting 66.67% while hiding unknowns would mislead readers. The small fixture is not used to estimate variance, significance or causal effects.

### 7.3 Engineering verification and counterexamples

In a Linux environment running Python 3.13.5, the fixed example passed byte-manifest, JSON Schema, cross-record and recomputation-consistency checks. All 39 automated tests passed. They include successful recomputation, zero denominators, tampering, omitted manifest entries, duplicate JSON members, duplicate record relationships, invalid timestamps and URLs, path traversal, symbolic links, missing terminal records, duplicated replicate numbers, out-of-window observations, invalid states, missing answers, annotation errors, citation mismatches, expired gold snapshots, labels on inaccessible evidence and command exit codes.

Three additional tests establish the boundary: jointly deleting an unattempted slot and its terminal record and regenerating the manifest passes without an external anchor (planned count drops from 8 to 7); the original external plan digest causes rejection; an unchanged plan passes. This distinguishes internal consistency from an independent plan commitment.

These tests establish only that the program exhibits the specified behavior for the tested inputs and environment. Expected values are independently specified from the fixture's explicit counts, rather than copied from the output under test. Third parties may run the code and fixture within applicable permissions. No independent recomputation report has been obtained, and neither other operating-system/Python combinations nor real native-platform data imports have been verified.

## 8. Enterprise implementation: Trace measurement back to facts, versions and processing decisions

Data stewardship in GEO engineering should precede monitoring rather than be an after-the-fact archiving exercise. An enterprise can begin with a target fact version, query set, test conditions and observation window for a defined business scope, then freeze raw observations and adjudicate them using consistent annotation guidelines. For critical claims, independent dual annotation and disagreement adjudication are advisable. An LLM judge requires documentation of the model, prompt, rules, calibration set and human checks. Model judgment is assistance, not a sole source of truth.

| Enterprise scenario | Objects to pin | Question that can be addressed |
| --- | --- | --- |
| Brand identity anomaly | Canonical entity, historical claim and evidence versions | Which identity scope and observation window contain the error? |
| Product policy change | Fact validity, region and SKU, publication version | Were historical answers outdated, and have current retests corrected them? |
| Declining citation quality | Same query, raw answer, source content and retrieval time | Can displayed citations be checked, and do they support the target claim? |
| Pre/post intervention comparison | Fixed sampling, conditions, denominators, annotations and analysis versions | Are observed changes comparable? Causal interpretation still requires a controlled design. |

In cross-platform monitoring, treat different languages, modes, regions, memory states and windows as distinct conditions for the same research question. Do not pool API and native-interface observations by default, or guess hidden settings. For repeated observations, design statistical analysis around query, account and time clusters; the number of runs is not the number of independent users.

Two further hypotheses remain to be tested: preplanned slots and explicit terminal states reduce denominator inconsistency caused by missing records, and version-fixed gold and evidence snapshots reduce historical annotation drift caused by fact changes. A real test could compare conventional dispersed logs with contract-based records in a prespecified two-group or crossover task, measuring traceable omissions, recomputation agreement, review time and error-location ability while controlling materials, annotation guidance and task complexity. Use an exploratory pilot to inform sample size and primary outcomes, independently review omissions, and retain negative results. The protocol has not been executed and does not establish enterprise benefits.

## 9. Limitations and conclusion

The minimal contract cannot restore the hidden retrieval, routing or model states of a closed platform. Text files cannot fully represent multimodal interactions, cross-session memory, transaction events or all citation evidence. The reference implementation does not include full attempt-event histories, joint evidence sufficiency, cross-version migrations, source authenticity verification, statistical inference or automated collection. Version fields and local hashes provide useful audit anchors only under trusted management. Real platform integration, collection quality, annotation agreement and actual enterprise outcomes remain unverified.

The long-term value of GEO research should not be reduced to brand appearances or ranks in individual answers. Traceable inputs and verifiable computation are prerequisites for comparing findings fairly across times, platforms and researchers. Fact governance addresses what trustworthy information an enterprise should provide. The evaluation framework addresses how outcomes should be measured. The research data contract addresses how those measurements can be tied to a particular set of records and judgments. These three concerns are related but not interchangeable.

A research bundle need not recreate inaccessible internal states, but it must faithfully express uncertainty. Research infrastructure should prioritize record completeness relative to the registered plan, explicit unknowns and failures, fixed fact versions and recomputation. Independent plan anchoring, acquisition authenticity and semantic review must be addressed by the corresponding governance and research procedures.

## References

[1] National Academies of Sciences, Engineering, and Medicine. (2019). *Reproducibility and Replicability in Science*, Chapter 3. [DOI: 10.17226/25303](https://www.nationalacademies.org/read/25303/chapter/6).

[2] Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018. [DOI: 10.1038/sdata.2016.18](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792175/).

[3] W3C. (2013). PROV-O: The PROV Ontology. W3C Recommendation. [Specification](https://www.w3.org/TR/prov-o/).

[4] 国家市场监督管理总局、国家标准化管理委员会 / SAMR and SAC. (2025). GB/T 43707-2025 科学数据溯源元数据 (Scientific data provenance metadata). [Official registry](https://std.samr.gov.cn/gb/search/gbDetailed?id=2D5D2D0FF6EE31E0E06397BE0A0A126F).

[5] 孙胜利 / Sun, S. (2026-06-12). 建设高质量科学数据集 推动科学研究范式创新 (Building high-quality scientific datasets to advance scientific research paradigms). [National Data Administration expert commentary](https://www.nda.gov.cn/sjj/zwgk/zjjd/0612/20260612130421574712806_pc.html).

[6] Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't Measure Once: Measuring Visibility in AI Search (GEO). Preprint. [arXiv:2604.07585](https://arxiv.org/abs/2604.07585).

[7] Pattnayak, P., & Bhatia, A. (2026). ReproEvalCard: A Reporting Standard for Reproducible Evaluation of LLM Pipelines. *ACL 2026, Volume 2: Short Papers*, 238–249. [ACL Anthology](https://aclanthology.org/2026.acl-short.22/).

[8] Baltes, S., Angermeir, F., Arora, C., et al. (2027; online 2026-11-03). Guidelines for empirical studies in software engineering involving large language models. *Empirical Software Engineering*, 32, 64. [DOI: 10.1007/s10664-026-10922-3](https://link.springer.com/article/10.1007/s10664-026-10922-3).

[9] 李彤，吴荣榜，李清昊，贾贵，高翔宇，范举，徐恪 / Li et al. (2026). 中文生成式引擎优化 (Chinese Generative Engine Optimization). *软件学报 / Journal of Software*, 37(12), 4351–4376. [DOI: 10.13328/j.cnki.jos.007771](https://rjxb.alljournals.cn/jos/article/abstract/7771).

[10] Kong, R., Jin, H., Yu, X., Wang, X., Zeng, H., & Wang, H. (2026). Do GEO Gains Survive the Live Web? Evaluating In-the-Wild Visibility Gains of Generative Engine Optimization via LIVE-GEO. Preprint. [arXiv:2611.01126](https://arxiv.org/abs/2611.01126).

[11] Zhang, S. (2026). When 200 OK Is Not an Answer: Silent Fetch Failures in Agentic Web Content Acquisition. Preprint. [arXiv:2611.00884](https://arxiv.org/abs/2611.00884).

[12] Shyr, C., et al. (2026). A statistical framework for evaluating the repeatability and reproducibility of large language models. *Journal of the American Medical Informatics Association*. [DOI: 10.1093/jamia/ocag186](https://academic.oup.com/jamia/advance-article/doi/10.1093/jamia/ocag186/9013683).

[13] Liang, P., et al. (2022; revised 2023). Holistic Evaluation of Language Models. [arXiv:2211.09110](https://arxiv.org/abs/2211.09110); [HELM implementation](https://github.com/stanford-crfm/helm).

[14] Wright, A., Andrews, H., Hutton, B., & Dennis, G. (2022). JSON Schema Draft 2020-12. [Specification](https://json-schema.org/draft/2020-12).

[15] Klyne, G., & Newman, C. (2002). Date and Time on the Internet: Timestamps. RFC 3339. [RFC Editor](https://www.rfc-editor.org/rfc/rfc3339).

[16] NIST. (2015). Secure Hash Standard (SHS). FIPS 180-4. [DOI: 10.6028/NIST.FIPS.180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final).

[17] Kunze, J., et al. (2018). The BagIt File Packaging Format (V1.0). RFC 8493. [RFC Editor](https://www.rfc-editor.org/rfc/rfc8493).

Online sources checked on December 11, 2026.

## About the author

秋鲸 Quinn is an independent researcher focused on generative AI, GEO, AEO, Personal Agents, Agentic Commerce, and enterprise brand strategy. Combining technical research with enterprise practice, Quinn explores information distribution, commercial ecosystems, and intelligent growth in the agent era.

[GitHub](https://github.com/QiujingQuinn)

[Series index](../README.md) · [Research Collection](../../../README.md) · [Copyright Notice](../../../COPYRIGHT.md)
