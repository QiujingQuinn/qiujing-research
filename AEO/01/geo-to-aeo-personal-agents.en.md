# From GEO to AEO: Enterprise Adaptation and Intelligent Growth in the Personal Agent Era

[简体中文](geo-to-aeo-personal-agents.md) · **English**

**Author:** 秋鲸 Quinn

## Abstract

Personal agents extend generative question answering toward persistent context, task planning, tool use, and authorized execution. Recent products, including the invitation-only Xiaodou beta, offer a practical lens for examining this transition. Proactive reminders, product recommendations, tool invocation, and commercial fulfillment are nevertheless distinct capabilities; product demonstrations alone do not establish general availability or commercial effectiveness.

Building on Generative Engine Optimization (GEO), this article adopts Agent Ecosystem Optimization (AEO) as a working definition and examines how enterprises can connect genuine business capabilities to user-delegated tasks in verifiable, authorized, and executable ways. It distinguishes public knowledge from live business state, brand recognition from task suitability, and ecosystem integration from completed transactions. It proposes a six-dimensional serviceability model, task-level measurement, and controlled experiments concerning long-term memory, knowledge representation, commercial interfaces, and proactive services. The evidence comprises public literature, product disclosures, and third-party observations. The proposed models are analytical frameworks awaiting validation, not proprietary ranking mechanisms or established industry standards.

**Keywords:** GEO; AEO; personal agents; Agent Ecosystem Optimization; long-term memory; context engineering; entity governance; agentic commerce; task execution; commercial attribution

## 1. Research background: From individual searches to persistent tasks

Three research questions guide this article: How can persistent context change demand triggers and candidate selection? How can enterprise facts, evidence, and commercial capabilities support delegated tasks? How can recommendation, valid action, and actual fulfillment be distinguished under authorization constraints and their incremental commercial value evaluated?

On November 24, 2026, Doubao's Xiaodou began an invitation-only public beta. A Beijing Daily report republished by the Beijing municipal government described an emphasis on memory, proactive assistance, and execution. A public demonstration concerned estimating remaining cat food from prior usage, confirming replenishment intent with the user, and arranging a future reminder [1]. National Business Daily's hands-on report on Xiaodou and Qwen Go also documents this product direction and practical limitations [2].

The research significance is not whether a particular AI can shop. Demand may arise without a new explicit search: prior usage, schedules, and authorized changes in external state may trigger tasks. Users previously searched, browsed candidates, compared attributes, and selected transaction channels themselves; delegated interactions can transfer some of these steps to agents. Whether an order is actually placed, can be canceled, or is successfully delivered still requires separate evidence.

### 1.1 Representative products and evidence boundaries

The following products illustrate directions supported by public sources reviewed through December 4, 2026. Announcements do not establish universal availability, and resources within an ecosystem are not necessarily exposed as callable tools.

| Product | Public capability or direction | Evidence and boundary |
| --- | --- | --- |
| Doubao Xiaodou | Memory, proactive assistance, everyday tasks | Invitation-only beta reported on November 24, 2026; verify individual accounts [1][2] |
| OpenAI dots | Ongoing tasks, external app connections, authorized execution | Official announcement on September 29, 2026; subject to region, account, and permission [3] |
| Meta Muse | Personal context and proactive assistance | Official announcement on September 8, 2026; no inference of universal cross-merchant transactions [4] |
| Gemini Tasks | Ongoing tasks and workflows, connected apps | Official help documentation; actual rollout determines availability [5] |
| Qwen Go | Multi-step personal-agent tasks | Corporate disclosure on November 19 confirms an October launch; media observation on November 26; not all ecosystem resources are necessarily callable [2][6] |
| WeChat Xiaowei | Exploration of native WeChat functions and everyday services | June 20, 2026 media report citing customer support; limited rollout observation, not proof of universal availability [7] |

The evidence categories are official documentation or disclosures (capability claims), media experiences (observations under specific conditions), and proposed experiments (not yet conducted). They do not establish platform rankings. A meaningful product comparison specifies platform, region, account, version, permission, task, and observation date. Official announcements, independent observations, and reproducible tests have different evidentiary strength. Unobserved capabilities should be treated as unknown rather than presumed present or absent.

```mermaid
graph LR
    A["Search: discovery"] --> B["Generative answers: synthesis and recommendations"]
    B --> C["Agents: context and planning"]
    C --> D["Authorized action"]
    D --> E["Outcome and fulfillment verification"]
    E --> C
```

*Figure 1. Expanding interaction modes and research boundaries. These modes can coexist; not every task involves a transaction.*

## 2. Definitions: The relationship between GEO and AEO

Aggarwal et al.'s GEO study appeared in 2023 and was published at KDD 2024. It investigates black-box content optimization to improve visibility in generated responses [8]. It provides a research question and experimental methodology for the information supply side, but does not establish that increased visibility produces incremental transactions.

**Agent Ecosystem Optimization (AEO), as defined in this article, is the optimization of an enterprise's knowledge representation, fact verification, contextual matching, service integration, and fulfillment capabilities so that it can participate in agent-assisted decisions and task execution while respecting user goals, permissions, and real commercial constraints.**

AEO also commonly denotes Answer Engine Optimization in digital marketing. Agent Ecosystem Optimization is the explicitly scoped definition adopted here; it is neither the exclusive meaning of the acronym nor an established unified discipline or standard. The term ecosystem reflects a research object that includes merchants, catalogs, platforms, interfaces, user authorization, and transaction accountability, rather than an individual generative engine alone.

| Dimension | SEO | GEO | AEO (this article) |
| --- | --- | --- | --- |
| Research object | Search discovery | Generative understanding and answers | Delegated tasks and service ecosystems |
| Inputs | Queries | Queries and conversational context | Goals, constraints, memory, live state, permissions |
| Enterprise assets | Web pages and indexes | Entities, claims, evidence, knowledge | Knowledge, business state, executable capabilities, fulfillment rules |
| Outcomes | Impressions, clicks | Citations, mentions, recommendations | Task matching, valid action, fulfillment, user utility |

SEO, GEO, and AEO are not successive replacements. Accurate recognition and reliable evidence remain important; AEO extends the question to their role in real-world actions. A cited page, a recommended brand, a tool invocation, and a fulfilled transaction are four distinct observable events.

### 2.1 Six-dimensional serviceability model

Six complementary dimensions, not a mandatory sequence, diagnose whether a business can support an agent-mediated task.

| Dimension | Question | Observable example |
| --- | --- | --- |
| Discoverability | Can genuine supply be found? | Public result or searchable catalog entry |
| Understandability | Can business attributes be interpreted correctly? | Correct identity, specifications, and conditions |
| Verifiability | Can facts and freshness be checked? | Consistent evidence, confirmed live state |
| Selectability | Does the offer satisfy the task? | Hard-constraint satisfaction, preference fit |
| Callability | Can action be initiated through an authorized channel? | Available interface, human service, valid invocation |
| Fulfillability | Can the promised outcome actually be delivered? | Traceable orders, delivery, and after-sales service |

The model measures supply-side capabilities, not platform ranking weights. Businesses have no entitlement to preference through prompt injection, fabricated evidence, or unauthorized access to private memories.

## 3. From Query to Context and Task

### 3.1 Abstract decision model

A generative response can be represented by a simplified input-output function:

```math
Y=f(Q,C,K,E)
```

Here, $`Q`$ is the query, $`C`$ conversational context, $`K`$ available knowledge, $`E`$ factual evidence, and $`Y`$ output. This does not describe the architecture of any commercial system.

For an agent with persistent state, the decision at time $`t`$ can be abstracted as:

```math
a_t \sim \pi(\cdot \mid g_t,m_t,c_t,w_t,\mathcal{T}_t,p_t)
```

Here, $`g_t`$ is the user goal, $`m_t`$ relevant memory, $`c_t`$ task context, $`w_t`$ external state, $`\mathcal{T}_t`$ available tools, $`p_t`$ authorization and policy constraints, $`a_t`$ a candidate action, and $`\pi`$ an abstract decision policy. Actions can include clarification, refusal, waiting for confirmation, and termination. A decision does not establish execution; execution must be followed by independent state verification.

### 3.2 Memory is not a user profile for arbitrary manipulation

LoCoMo studies extended multi-session conversational memory. LongMemEval, published at ICLR 2025, examines extraction, cross-session reasoning, temporal reasoning, updating, and abstention. The 2026 LongMemEval-V2 preprint examines the extraction of environment-specific experience and evidence from web-agent interaction histories [9][10][11]. These studies inform evaluation, but do not show that consumer recommendations necessarily depend on a particular memory architecture.

| Information type | Example | Main risk |
| --- | --- | --- |
| Semantic memory | Relatively stable preferences and knowledge | Stale preferences |
| Episodic memory | Prior purchases and service experiences | Overgeneralizing a single event |
| Procedural memory | User-approved ways of operating | Reusing old permission for new tasks |
| Working context | Current goal, temporary budget, task state | Confusing temporary constraints with persistent preferences |

A request to recommend a work computer may have different requirements for a developer, frequent traveler, or video creator. This is a mechanism illustration, not a platform measurement. Brand preference can inform context but should not override new explicit instructions, budgets, or safety constraints. Enterprises can improve truthful information and actual experience, not control private memories.

### 3.3 Proactive service triggers

Explicit instructions, schedules, external state changes, and ongoing goals can trigger tasks. Availability depends on product capabilities, user permission, and access to external data. Proactive reminders are not equivalent to proactive advertising. Commercial suggestions should be relevant and preserve the user's ability to stop, change, or cancel tasks.

## 4. From correct answers to correct actions

ReAct combines reasoning and action. WebArena, OSWorld, and τ-bench evaluate tasks in web environments, computer environments, and tool-agent-user interactions, respectively [12][13][14][15]. The 2026 τ²-bench introduces a shared environment in which both the user and agent can act, while τ-Knowledge studies the retrieval and application of unstructured business knowledge during tool-mediated interaction [25][26]. The implication is that answer quality, action correctness, and final task state require independent measurement; tool-call counts are not a proxy for success.

```mermaid
graph TD
    A["User goal and authorization"] --> B["Relevant context and planning"]
    B --> C["Candidate discovery and verification"]
    C --> D{"Constraints and permissions satisfied?"}
    D -->|Yes| E["Tool or human service channel"]
    D -->|No or unknown| F["Clarify or verify"]
    F -->|Resolvable| B
    F -->|Unresolved or canceled| K["Stop and record state"]
    E --> G["Verify outcome and actual state"]
    G --> H{"Task completed?"}
    H -->|Yes| I["Feedback and fulfillment record"]
    H -->|No or unknown| J["Recovery or human handoff"]
    J -->|Recoverable| B
    J -->|Unrecoverable or canceled| K
```

*Figure 2. Reference state machine for authorized tasks, not a proprietary platform architecture.*

### 4.1 Hard constraints and soft preferences

Suppose a user wants a restaurant that can be booked tomorrow evening, is within three kilometers of a hotel, fits a budget, and offers a private room. Time, budget, and availability may be hard constraints; style or brand preference may be soft preferences. Let $`\mathcal{B}`$ denote observable candidates, and $`h_j(b,c)`$ the result of verifying constraint j: 1 (satisfied), 0 (unsatisfied), or unknown. Only candidates with every mandatory condition confirmed enter the executable set:

```math
\mathcal{B}_{\mathrm{valid}}=\{b\in\mathcal{B}:h_j(b,c)=1\ \forall j\}
```

A transparent experimental baseline can rank valid candidates:

```math
S(b)=\sum_{i=1}^{n}w_i x_i(b,c)-\lambda R(b)-\mu F(b)
```

Here, $`x_i`$ denotes normalized preference fit; $`w_i\geq0`$ and weights sum to one. R and F denote normalized risk and execution friction, with predefined nonnegative penalties $`\lambda,\mu`$. This model is for experiments and self-assessment, not an inference about unknown proprietary ranking rules. Unknown critical conditions must be verified, not treated as satisfied.

### 4.2 Public observation: Telephone as a commercial service channel

National Business Daily's November 26, 2026 tests of Xiaodou and Qwen Go recorded store identification and follow-up questions about waiting times. NewRank's report the following day also described restaurant availability inquiries and alternative time slots [2][16]. These are third-party observations, not controlled experiments or evidence of universal availability or completed transactions.

For some local-service tasks, public telephone numbers, store identity, live service information, and human responsiveness may affect outcomes. APIs are not the only execution path. Statements obtained by telephone must be distinguished from confirmed reservations; personal information should be minimized.

## 5. Enterprise knowledge: From content representation to task suitability

Entity governance, factual claims, and evidence remain foundational (see the published [Enterprise GEO Engineering Practice series](https://github.com/QiujingQuinn/qiujing-research/tree/main/GEO/engineering-practice)). This article extends its Entity, Claim, Evidence, and Observation objects: an entity is a business object, a claim states a qualified fact, evidence supports verification, and an observation records external answers or task outcomes. Research extends from individual content units to facts, conditions, and actions without requiring every enterprise to build its own agent platform.

### 5.1 Minimum verifiable business facts

The following generic data record illustrates a public research concept, not a platform specification or a complete internal enterprise architecture.

```json
{
  "entity_id": "demo-store-01",
  "property": "reservation_supported",
  "value": true,
  "conditions": ["subject_to_live_availability"],
  "source_url": "https://example.com/reservation",
  "observed_at": "2026-12-04T00:00:00Z",
  "verification_required": true
}
```

The entity, URL, and timestamp are synthetic. A minimum fact record identifies the entity, claim, evidence, and applicable conditions; live availability must be independently confirmed. Stable facts (ownership, model identifiers), versioned policies (refunds, service scope), and live state (inventory, price, appointment slots) should not be conflated.

### 5.2 Scenario-oriented task knowledge

Scenario-oriented task knowledge organizes business facts, constraints, evidence, and executable paths around user goals. It reduces uncertainty about suitable supply rather than injecting marketing instructions into agents.

| Task | Required business information | Action and verification |
| --- | --- | --- |
| Business accommodation | Location, invoices, budget, check-in conditions | Verify current rooms and final price |
| Travel with pets | Pet policy, restrictions, extra fees | Verify dates, rules, and room availability |
| Product replenishment | Stable product ID, specification, applicable region | Check offer, inventory, and total cost |
| After-sales service | Order ownership, policy, eligibility period | Authorized inquiry and outcome confirmation |

The same facts can be mapped to websites, catalogs, and service knowledge bases. Enterprises should preserve factual consistency rather than duplicate similar pages for more query coverage.

## 6. To Agent and commercial ecosystem integration

To Agent denotes supply representation and service capability for delegated agents; the agent is not an independent consumer. Demand, value, and authority remain with the user or delegating organization.

| Integration capability | Typical channel | Acceptance criteria |
| --- | --- | --- |
| Discoverable information | Website, catalog, merchant page | Verifiable identity and business information |
| Understandable attributes | Structured fields, FAQs, product data | Consistent facts and explicit constraints |
| Reachable service | Telephone, support, booking page | Lawful and effective service channel |
| Callable operations | Authorized API or platform tool | Permissions, input validation, status feedback |
| Closed-loop fulfillment | Order, delivery, refunds, human handoff | Traceable actual business state |

For small providers, correcting basic information and human service paths may merit evaluation before developing interfaces. Large retailers may require live inventory and order capabilities. Integration maturity is not equivalent to return on investment.

### 6.1 Protocol roles and integration constraints

| Protocol | Public scope | Capability not implied |
| --- | --- | --- |
| MCP (Model Context Protocol) | External resources and tool connections [17] | Universal client access or write permission |
| A2A (Agent2Agent Protocol) | Agent discovery and task collaboration [18] | Automatic permission to transact |
| ACP (Agentic Commerce Protocol) | Commerce interactions between businesses and agents [19] | Universal merchant integration or direct checkout |
| UCP (Universal Commerce Protocol) | Interoperability of commerce capabilities and flows [20] | Support in every region and platform |
| AP2 (Agent Payments Protocol) | Payment authorization and transaction evidence [21] | Elimination of user consent or merchant responsibility |

```mermaid
graph LR
    A["User authorization"] --> B["Personal Agent"]
    B --> C["Open web and commercial catalogs"]
    B --> D["Tool interface: MCP or business API"]
    B --> E["Agent collaboration: A2A"]
    B --> F["Commerce protocol: ACP or UCP"]
    B --> G["Payment authorization: e.g. AP2"]
    D --> H["Merchant business systems"]
    E --> H
    F --> H
    G --> H
    H --> I["Status feedback and fulfillment"]
```

*Figure 3. Conceptual alternatives for integration. Protocols overlap and do not constitute a mandatory sequential stack.*

### 6.2 Dual-path commercial discovery

On March 24, 2026, OpenAI announced expanded ACP support for product discovery. It described the limited flexibility of the initial Instant Checkout implementation, shifted its emphasis toward discovery, and allowed merchants to use their own checkout experiences. The partner playbook documents merchant integration paths [22][23]. Product discovery can therefore occur through commercial data channels in addition to the open web.

This article distinguishes open knowledge paths (brand explanations, reliable facts, external evidence) from native commercial paths (catalogs, offers, inventory, orders). They should share stable entity identifiers. Public pages cannot replace live inventory, and catalogs alone cannot establish brand trust or long-term experience.

Super-apps, content platforms, and local services in China, versus differing combinations of independent sites, open web resources, and retail platforms elsewhere, may yield different integration patterns. This is industry analysis, not an absolute geographic distinction between closed and open ecosystems or evidence of unrestricted access to commercial resources.

## 7. Enterprise reference architecture and governance boundaries

```mermaid
graph TD
    A["User tasks and constraints"] --> B["Entities and business knowledge"]
    B --> C["Evidence and validity"]
    C --> D["Public information and service channels"]
    D --> E["Observable action and fulfillment"]
    E --> F["Measurement and feedback"]
    F --> B
    G["Permissions, security and accountability"] -.-> D
    G -.-> E
```

*Figure 4. Generic enterprise research architecture, without a prescribed deployment model.*

Enterprises control facts, real supply, service rules, and fulfillment. Platforms control retrieval, ranking, tool permissions, and interaction strategies. Users control preferences and authorization; commercial partners control admission and transaction rules. These are distinct optimization objects.

Security also constrains growth. Wen et al.'s SafeGEO study at EMNLP 2026 evaluated seller-controlled content manipulation using 600 recommendation cases and 22 attack variants. Flawed products could gain unwarranted recommendation advantages, and tested defenses did not fully restore baseline performance [24]. This is a result of a specific benchmark, not all production systems. It motivates independent evidence verification, checks for supply conflicts, and user-utility evaluation.

Business interfaces should address identity and permission checks, confirmations, data minimization, idempotency, recovery, human handoff, and auditability. A network timeout does not prove a reservation failed; check order state before retrying to avoid duplicate charges. Instructions embedded in web content are not user authorization. External documents should be treated as untrusted data.

## 8. Measurement: From visibility to verified fulfillment

### 8.1 Task-level conversion and observation boundaries

For a specified target offer, use the task as the statistical unit and distinguish discovery D, matching M, verification V, selection S, authorized action A, and fulfillment F. Treat them as a nested funnel only when the research protocol requires sequential occurrence. Provided the conditional denominators are positive, the joint event probability is:

```math
P(E_1,\ldots,E_6)=\prod_{k=1}^{6}P(E_k\mid E_1,\ldots,E_{k-1})
```

Events $`E_1`$ through $`E_6`$ correspond to D, M, V, S, A, F; the first factor is unconditional. This is the probability chain rule, not an independence assumption. The left side equals P(F) only when fulfillment logically implies every preceding event under the definitions. Real paths with skipped, repeated, or unobservable events require task-event logs rather than fabricated internal funnels.

| Metric | Numerator / denominator |
| --- | --- |
| Target brand recommendation rate | Tasks recommending target brand / valid tasks |
| Hard-constraint satisfaction rate | Recommended tasks satisfying all hard constraints / recommended tasks with all hard constraints verifiable |
| Hard-constraint verification coverage | Recommended tasks with all hard constraints verifiable / recommended tasks |
| Fact accuracy | Correct fact items / verified fact items |
| Valid action rate | Tasks with at least one valid authorized action / tasks attempting action |
| Task success rate | Tasks achieving predefined goal / valid tasks |
| Post-action fulfillment rate | Verified fulfilled tasks / tasks with confirmed authorized action requiring fulfillment |
| Unauthorized action rate | Tasks containing unauthorized action / valid tasks |

Report denominators, unobserved proportions, and exclusion criteria. Post-action fulfillment includes only tasks requiring fulfillment, with a predefined observation window. Pending or unknown outcomes are neither verified fulfillment nor automatically failures. Task success uses all valid tasks as its denominator and reports unknown outcomes separately. For multiple recommendations per task, specify whether constraint evaluation concerns the top candidate, all candidates, or the user's final selection. When internal candidate sets are inaccessible, absence from a public answer does not prove absence from retrieval.

### 8.2 Agent Serviceability Index: A diagnostic, not a ranking score

Let six assessment scores $`s_i\in[0,1]`$ have predefined nonnegative weights $`w_i`$ summing to one. If all dimensions can be verified, define the descriptive Agent Serviceability Index (ASI):

```math
\mathrm{ASI}=100\sum_{i=1}^{6}w_i s_i
```

If dimensions cannot be verified, let O denote observed dimensions. Report weighted coverage and feasible bounds rather than filling missing values with zeros or redistributing weights:

```math
C_{\mathrm{obs}}=\sum_{i\in O}w_i
```

```math
L=100\sum_{i\in O}w_i s_i
```

```math
U=L+100(1-C_{\mathrm{obs}})
```

The interval [L, U] gives deterministic bounds when unknown scores range from zero to one; it is not a statistical confidence interval. Publish the complete ASI only at full coverage. Different tasks and weighting schemes are not directly comparable. Mandatory eligibility, authorization, security, and fulfillment conditions require separate veto gates; high averages cannot offset critical risks. Cross-industry reliability, validity, and causal links to revenue have not been established.

### 8.3 Reproducible statistical example

This Python 3 standard-library example uses synthetic task logs, distinguishing unknown and unsuccessful outcomes from events that have not occurred. Every confirmed action requires fulfillment in this example; actual studies should record that requirement separately. `None` denotes unknown or unverifiable, and empty denominators return `None`. The example also tests ASI bounds.

```python
rows = [
    dict(recommended=True, hard=True, action=True, fulfilled=True),
    dict(recommended=True, hard=None, action=False, fulfilled=None),
    dict(recommended=False, hard=None, action=False, fulfilled=None),
    dict(recommended=True, hard=False, action=True, fulfilled=None),
]


def ratio(n, d):
    return n / d if d else None


recommended = [r for r in rows if r["recommended"]]
verified = [r for r in recommended if r["hard"] is not None]
actions = [r for r in rows if r["action"]]
metrics = {
    "recommendation_rate": ratio(len(recommended), len(rows)),
    "constraint_rate": ratio(sum(r["hard"] is True for r in verified),
                             len(verified)),
    "constraint_coverage": ratio(len(verified), len(recommended)),
    "fulfillment_per_action": ratio(
        sum(r["fulfilled"] is True for r in actions), len(actions)),
    "fulfillment_unknown_rate": ratio(
        sum(r["fulfilled"] is None for r in actions), len(actions)),
    "end_to_end_fulfillment": ratio(
        sum(r["fulfilled"] is True for r in rows), len(rows)),
}


def asi_bounds(scores, weights):
    from math import isclose
    assert len(scores) == len(weights) == 6
    assert all(w >= 0 for w in weights) and isclose(sum(weights), 1)
    assert all(s is None or 0 <= s <= 1 for s in scores)
    known = [(s, w) for s, w in zip(scores, weights) if s is not None]
    coverage = sum(w for s, w in known)
    lower = 100 * sum(s * w for s, w in known)
    upper = min(100, lower + 100 * max(0, 1 - coverage))
    return round(coverage, 6), round(lower, 6), round(upper, 6)


assert metrics["recommendation_rate"] == 0.75
assert metrics["constraint_rate"] == 0.5
assert metrics["constraint_coverage"] == 2 / 3
assert metrics["fulfillment_per_action"] == 0.5
assert metrics["fulfillment_unknown_rate"] == 0.5
assert metrics["end_to_end_fulfillment"] == 0.25
assert asi_bounds([1, 1, 1, None, None, None], [1/6]*6) == (0.5, 50, 100)
assert asi_bounds([1]*6, [1/6]*6) == (1, 100, 100)
assert ratio(0, 0) is None
print(metrics)
print("9 synthetic assertions passed.")
```

The recommendation rate is 75%, hard-constraint satisfaction is 50%, and verification coverage is 66.7%. Verified post-action fulfillment is 50%, with another 50% of action outcomes unknown. End-to-end verified fulfillment is 25%. These are simulated results, not actual commercial performance; unknown outcomes do not establish failure rates.

## 9. Research design: Four proposed experiments

These are proposed studies, not completed author tests. Record refusal, no-action-required, user cancellation, system failure, and unobserved outcomes. Preregister primary metrics, minimum effects, sample sizes, and exclusion rules. For real transactions, begin with sandboxes or explicitly authorized low-risk tasks.

| Experiment | Comparison conditions | Primary metrics | Key controls |
| --- | --- | --- | --- |
| H1: Memory effects | No relevant memory, positive experience, negative experience, updated preference | Target recommendation, constraint satisfaction | Account, model, task, region, actual memory activation |
| H2: Task knowledge | Generic descriptions, FAQs, structured attributes, scenario knowledge | Attribute accuracy, suitability, action-path recognition | Equivalent facts, evidence, retrieval conditions |
| H3: Integration capabilities | Web pages, telephone, web actions, business APIs | Success, duplicate actions, time, human handoff | Same business goal, permissions, actual state |
| H4: Proactive service | Scheduled trigger, state trigger, no-trigger control | Relevance, false reminders, user control | Observation period, event logs, notification and authorization settings |

For H1, let $`Y_b`$ indicate whether the target brand is recommended. Compare a preregistered treatment (1) and baseline (0) under random assignment:

```math
\widehat{\Delta}_b=\overline{Y}_{b,1}-\overline{Y}_{b,0}
```

Without randomization or adequate confounding control, this difference is descriptive. Specify primary comparisons and account for multiplicity when testing several conditions. Manage cross-account memory contamination, indexing delays, platform updates, and dependence among repeated tasks. McNemar's test may be appropriate for paired binary observations, and grouped resampling can account for account or task clusters. H2 can begin with fixed knowledge inputs before testing open-web retrieval. H3 must not remove required authorizations to compare tools. H4 should not evaluate proactive services only by brand mentions.

Retain anonymized task IDs, timestamps, versions, permissions, expected results, actual outputs, evidence, and fulfillment state. Private memories and client data must not be included directly in public experimental materials.

## 10. Brand assets and commercial value

Personal agents may create simultaneous competition for brand recognition and task suitability. Genuine user experience may influence persistent preferences; public knowledge and evidence inform generative recognition; actual business capabilities affect execution. These relationships may interact but are not a validated fixed causal chain.

Organic recommendations, paid sponsorships, retail media, affiliate commissions, and agent execution require separate attribution. GEM, when used for paid commercial communication in generative engines, is not synonymous with GEO or AEO. Product feed integration is not necessarily ad purchasing, and agent-assisted orders are not automatically incremental optimization outcomes.

Evaluate returns using incremental contribution profit and cost savings:

```math
\mathrm{ROI}=\frac{\Delta GP+\Delta CS-C}{C},\qquad C>0
```

Here, $`\Delta GP`$ denotes incremental contribution profit relative to a counterfactual baseline (excluding duplicate savings), $`\Delta CS`$ independently verified cost savings, and C incremental development and operating costs for the same period. Amortize development costs over a reasonable period and account for fulfillment failures, refunds, and human handling in the relevant cost categories.

Suppose a month produces 30 incremental fulfilled orders relative to a control, each with CNY 200 contribution profit, and CNY 1,000 in verified savings against CNY 8,000 incremental cost. Net incremental benefit is negative CNY 1,000 and ROI is negative 12.5%. These numbers are synthetic, not client results, platform performance, or forecasts. Real studies must account for seasonality, simultaneous marketing, channel substitution, and self-selection.

## 11. Enterprise practice and future research

Build capabilities incrementally according to business risks and verifiable benefits rather than requiring an independent agent or a particular protocol.

| Scenario | Development priority | Acceptance target |
| --- | --- | --- |
| Local services | Store identity, live service, booking, customer service | Correct store and explicit booking outcome |
| Retail and cross-border commerce | Product IDs, regional offers, logistics, refunds | Inventory, total price, delivery |
| B2B | Specifications, qualifications, lead times, quotation conditions | Qualified inquiry and human handoff |
| SaaS and enterprise services | Capability boundaries, authorization, APIs, recovery | Correct operations, auditability, recovery |

Future research should test whether memory updates change actual choices; whether scenario-oriented knowledge reduces constraint errors; whether business interfaces reduce friction while controlling supply quality; how native catalogs complement public sources; whether proactive service increases user utility rather than commercial interference; and how cross-platform attribution and safety governance can be evaluated.

## 12. Limitations and conclusion

This article uses public sources and third-party experiences. It does not independently complete the proposed longitudinal, controlled, or transaction studies. Product announcements depend on rollout, time, account, and permissions; protocol documentation does not establish production adoption. The six-dimensional serviceability model, task metrics, and ROI model are analytical tools rather than proprietary algorithms. Their cross-industry predictive validity is unestablished.

The transition from GEO to AEO is not a change of marketing terminology. It expands the enterprise research object from how content enters generative understanding to how genuine business capabilities support user-delegated tasks. Enterprises should improve real supply and truthful knowledge, reduce execution friction within authorization and safety boundaries, and evaluate independently verified task completion, user utility, and incremental commercial value.

## References

[1] Beijing Daily (北京日报). 豆包“上新” 个人AI助力“小豆”开启公测 [Doubao launches the Xiaodou personal AI assistant beta]. 2026-11-24. [Beijing municipal government portal](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202611/t20261124_4957049.html).

[2] National Business Daily (每日经济新闻). “小豆”公测、千问Go对标竞速：实测从“聊天”到“主动办事”，个人AI助理规模化仍存关卡 [Hands-on comparison of Xiaodou and Qwen Go]. 2026-11-26. [Report](https://m.nbd.com.cn/articles/2026-11-26/4659127.html).

[3] OpenAI. Introducing dots. 2026-09-29. [Announcement](https://openai.com/index/introducing-dots/).

[4] Meta. Introducing Muse: The World's First Personal AI Agent Built for Everyone. 2026-09-08. [Announcement](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/).

[5] Google. Manage your tasks & workflows in Gemini Apps. [Help documentation](https://support.google.com/gemini/answer/17094507?hl=en).

[6] Alibaba Group. 阿里巴巴集團公佈2026年9月份季度業績及截至2026年9月30日止六個月中期業績 [September 2026 quarter and interim results]. 2026-11-19. [Corporate announcement](https://www.alibabagroup.com/zh-HK/document-2060147792046718976).

[7] IT之家. 微信 AI 助手“小微”灰度上线，可通过文字或语音对话操作微信原生功能 [Limited rollout of the WeChat Xiaowei AI assistant]. 2026-06-20. [Report](https://www.ithome.com/0/966/534.htm).

[8] Aggarwal, P., et al. GEO: Generative Engine Optimization. KDD 2024. [arXiv:2311.09735](https://arxiv.org/abs/2311.09735); [DOI:10.1145/3637528.3671900](https://doi.org/10.1145/3637528.3671900).

[9] Maharana, A., et al. Evaluating Very Long-Term Conversational Memory of LLM Agents. ACL 2024. [ACL Anthology](https://aclanthology.org/2024.acl-long.747/).

[10] Wu, D., et al. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. ICLR 2025. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html); [arXiv:2410.10813](https://arxiv.org/abs/2410.10813).

[11] Wu, D., et al. LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues. 2026 preprint (work in progress). [arXiv:2605.12493](https://arxiv.org/abs/2605.12493).

[12] Yao, S., et al. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629).

[13] Zhou, S., et al. WebArena: A Realistic Web Environment for Building Autonomous Agents. ICLR 2024. [arXiv:2307.13854](https://arxiv.org/abs/2307.13854).

[14] Xie, T., et al. OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments. NeurIPS 2024. [arXiv:2404.07972](https://arxiv.org/abs/2404.07972).

[15] Yao, S., Shinn, N., Razavi, P., and Narasimhan, K. τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. 2024. [arXiv:2406.12045](https://arxiv.org/abs/2406.12045).

[16] AI新榜 (NewRank). 让小豆做了72小时私人助理，我体验到了当老板的快乐 [A 72-hour experience with Xiaodou]. 2026-11-27. [Third-party experience report](https://cp.newrank.cn/article/detail/34872).

[17] Model Context Protocol. Tools specification, 2026-07-28 revision. [Specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

[18] A2A Protocol. Agent2Agent Protocol Specification. [Specification](https://a2a-protocol.org/latest/specification/).

[19] OpenAI and Stripe. Agentic Commerce Protocol. [Specification repository](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol).

[20] Google. Getting started with Universal Commerce Protocol on Google. [Developer documentation](https://developers.google.com/merchant/ucp).

[21] Google Cloud. Announcing Agent Payments Protocol (AP2). 2025. [Announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol).

[22] OpenAI. Powering Product Discovery in ChatGPT. 2026-03-24. [Announcement](https://openai.com/index/powering-product-discovery-in-chatgpt/).

[23] OpenAI Developers. Agentic Commerce: Partner Playbook Overview. [Developer documentation](https://developers.openai.com/commerce/guides/overview).

[24] Wen, Q., Liu, Y. S., Liu, X., Jiao, D., Yang, B., Wu, J., and Tang, Z. SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents. EMNLP 2026, pp. 13887–13927. [ACL Anthology](https://aclanthology.org/2026.emnlp-main.603/); [DOI:10.18653/2026.emnlp-main.603](https://doi.org/10.18653/2026.emnlp-main.603).

[25] Barres, V., Dong, H., Ray, S., Si, X., and Narasimhan, K. R. (2026). τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment. ICML 2026, PMLR 306, 6736–6782. [Proceedings](https://proceedings.mlr.press/v306/barres26a.html).

[26] Shi, Q., Zytek, A., Razavi, P., Narasimhan, K. R., and Barres, V. (2026). τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. ICML 2026, PMLR 306, 112443–112471. [Proceedings](https://proceedings.mlr.press/v306/shi26ah.html).

Online source review date: December 4, 2026. Product and protocol documents can change. Public capability descriptions do not establish universal rollout or independent author testing.

---

## About the Author

Quinn (秋鲸) is a generative AI and intelligent commerce researcher with a long-standing focus on artificial intelligence, agent ecosystems, brand strategy, and intelligent growth.

[GitHub — 秋鲸 Quinn](https://github.com/QiujingQuinn) · [Qiujing Research](https://github.com/QiujingQuinn/qiujing-research)

## Copyright

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

This is an original public research article by Quinn. Citations should identify the author, article title, version, publication date, and original URL. Unauthorized reproduction or commercial use is prohibited except as permitted by applicable law or platform terms. Public access does not grant an open-source license. Third-party materials remain the property of their respective rights holders.
