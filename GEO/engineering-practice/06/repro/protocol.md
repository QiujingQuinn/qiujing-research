# Fixed synthetic protocol and acquisition contract / 固定合成协议与采集契约

## 1. Protocol / 协议

- Study `synthetic-geo-contract`; schema, protocol, data, annotation and analysis versions `1.0.0`; interval `[2026-12-01T00:00:00Z, 2026-12-02T00:00:00Z)` is fictional. No platform test, no recruitment, no inference or sample-size claim. / 全部日期为模拟，不涉及实测或统计推断。
- Target `LAMP-A`; one invented Query and condition, eight planned slots; one terminal record per slot. No retries are modeled; a new attempted retry must be a separately planned slot in a new protocol revision, or use an extension that preserves attempt histories. / 一个虚构意图、条件及八个计划槽位；每个槽位一条终态记录；本版本不折叠重试。
- Capture the exact text as displayed and explicit empty/refusal messages in UTF-8 text files. Timeout/error/inaccessible may have no artifact; log reason. In a real study define stop conditions before execution, e.g. fixed 90-second observation deadline if appropriate to the interface; this is a suggestion, not the fixture's actual measurement. / 原始文本原样保存，显式无结果及拒绝保存界面文本；失败可无原文但保留原因。真实研究预设终止规则。
- Success means a substantive response was obtained, not that it is correct. Zero result means an explicit empty-result state, not a response that omits the target. Refusal is distinct. `not_run` is planned but not attempted, with null timestamp. / success 表示获得实质性回答，不表示事实正确；zero_result 是明确空结果，不是未提及品牌；拒绝单列。
- Mention labels on successful runs: `yes` exact resolved target, `no` target absent, `unknown` ambiguous/unreviewable, each with reason; a single adjudicated label per success. No labels assigned to technical failures or unattempted slots. Citation relation is deliberately `partially_supports` because the example answer drops the market qualifier. All annotations invented. / 标注仅针对成功答复；单一裁决标签；引用例子因缺少市场限定为部分支持。
- Fixed independent expectations: 8 planned, 7 attempted, 4 success, 1 zero_result, 1 refusal, 1 timeout, 1 not_run, 0 error and inaccessible; 2 yes, 1 no, 1 unknown. Attempt coverage 7/8; known-label coverage 3/4; conditional mention rate 2/3. One displayed citation, one claim-evidence edge. No GEO uplift or recommendation inference. / 固定预期与文章一致，非真实效果。

## 2. Data dictionary / 数据字典

The normative machine-readable field list and types are in the linked [schema](schema/dataset.schema.json); all fields are required, nullable only where explicitly declared. JSON UTF-8; semantic version strings identify immutable snapshots by convention. Timestamps use a restricted offset-aware date-time profile (no leap seconds or unknown offset `-00:00`); the collection window is half-open. ID uniqueness is within the bundle, not global. / 字段及类型以 Schema 为准；空值仅用于允许字段；版本不可变为管理约定；时间带偏移，半开区间；ID 仅包内唯一。

| Object | Key / 主键 | Semantics / 含义与约束 |
| --- | --- | --- |
| Root | `study_id`, `data_version` | schema/protocol/annotation/analysis versions, evidence kind, disclosure scope, license note, window; version change requires new snapshot / 研究快照及授权 |
| Query | `query_id`, `query_version` | exact query text, intent, language, target entity; changed wording = new version / 固定文本及实体 |
| Condition | `condition_id` | visible platform, mode, nullable version, region, language, pseudonymous account, session, memory, authorization, interface, configuration note; unknown remains unknown / 可观察运行环境 |
| Slot | `slot_id` | query version, condition, positive replicate ID, pinned target gold snapshot IDs; unique composite key / 计划槽位 |
| Run | `run_id` | one per slot, status, nullable timestamp and raw path, failure reason; actual terminal record / 原始观测入口 |
| Gold | `gold_snapshot_id` | versioned claim and entity, predicate, value, qualifier, valid-from/to (null = open); effective at attempt / 对应事实版本 |
| Source | `evidence_id`, `evidence_version` | URL, retrieval timestamp, locator, source type, origin group, access/disclosure scopes, license note, optional raw file; null means not archived here / 证据快照 |
| Citation | `citation_id` | observed displayed URL, run, optional evidence ID+version pair; displayed URL and resolved URL may differ / 展示引用与证据分离 |
| Annotation | `annotation_id` | one adjudicated mention label per success; annotator alias, version, rationale / 单次裁决 |
| Claim-evidence link | `link_id` | successful run, exact answer text span, citation, pinned gold, source version, annotation version, reviewer, relation and reason / 主张级人工关系 |

The link profile only covers target claims pinned in the plan. It is not a complete fact-recall or citation audit. Multiple occurrences of identical spans are not distinguished in v1; use a span offset extension for disambiguation. Source retrieval can postdate the answer; do not imply source content was identical at answer time. An unavailable snapshot is labeled `unknown` for support. The code does not validate an origin-group attribution or semantic label. / 主张链接只支持目标事实；相同文本多次出现需扩展偏移；事后获取证据不能证明答复时网页内容；未归档证据支持关系为未知。

## 3. Actual data collection, not executed / 真实采集（未执行）

1. Approve scope, factual gold snapshot, collection window and platform terms; choose a research question, Query set, condition matrix and planned slots before observing output. / 先确认授权、事实版本、窗口及抽样。
   Independently retain the plan digest before collection, with the protocol, trusted time and custody record; use the optional external anchor during validation. / 采集前独立留存计划摘要及协议、可信时间和保管记录，校验时提供外部锚点。
2. Use allowed native interfaces or documented API and keep them as distinct conditions. Record visible model/mode, region, language, account alias, memory/session and exposed settings; write null for undisclosed version; do not guess internal settings. / 原生端与 API 分层，未知版本留空。
3. Record every planned slot including failures. Preserve original output privately where rights permit; redact and export a separately versioned public derivative, never silently edit a raw file. If faithful public text cannot be provided, use a restricted bundle or extend the schema for metadata-only publication; do not mark redacted text as original. / 原始层只追加；脱敏公开层另建版本，无法公开原文则限制访问。
4. Review entity identity and cite/source mapping independently where feasible; freeze adjudication, preserve disagreements in an external private audit log, and document any source change and limitations. / 人工复核、冻结裁决、保留分歧。
5. Run validation, compare with independent calculations, check publication permission and commit/hash anchoring. Report failures and eligibility alongside each metric. For actual statistical comparison, predefine estimand, clustering, sample size based on pilot variation, uncertainty and analysis exclusions. / 校验、复算、授权复核后发布；样本量与聚类等另行设计。

No real collection has been performed for this study. / 本研究未执行上述真实平台采集。
