# WeChat Xiaowei and AEO: From Super App to Agentic Life OS and Enterprise Intelligent Growth

**Author: Quinn (秋鲸)** · [简体中文](wechat-xiaowei-aeo.md)

## Abstract

As generative AI moves beyond information synthesis toward task planning, tool invocation, transactions, and ongoing services, personal agents (PAs) are emerging as a new interface for digital commerce. Unlike AI-native assistants such as Doubao's Xiaodou, WeChat Xiaowei is embedded in an established ecosystem of social relationships, Mini Programs, WeChat Pay, Official Accounts, Channels, WeCom, and public services. This makes it a useful case for studying ecosystem-native personal agents.

Drawing on the author's sustained use and testing of Xiaowei, this study takes the discovery and presentation of enterprise-owned Mini Program storefronts as its empirical motivation. It combines public product information, merchant documentation, third-party observations, academic research, and business analysis to examine the conditions under which ecosystem resources become usable agent capabilities.

The study proposes a six-level Ecosystem Capability Transformation (ECT) model, measures of decision-entry distribution in brand-owned customer channels, and a public engineering reference framework for Agent Ecosystem Optimization (AEO). It examines implications for brand discovery, consumer decisions, Agentic Commerce, Agentic CRM, group and team collaboration, urban services, and enterprise adaptation. It also specifies a reproducible experimental design and a framework for commercial evaluation.

Tencent’s formal disclosures provide strategic evidence for embedded agentic AI, the customized WeLM model, Mini Program tool enablement, and merchant-agent coordination. Expected revenue pathways include advertising, enterprise facilitation services, and payment-related activity. The study distinguishes these disclosures from product observations and extends its reference model to group tasks, separating existing resources, disclosed capabilities, and unverified target states [23][24].

WeChat's potential long-term advantage lies not merely in its user scale or payment network, but in connecting real social relationships, business services, and everyday contexts. The existence of these resources does not establish an agent's permission to access or execute them. Secure, verifiable, and sustainable task execution is the decisive condition for a transition from super app to an Agentic Life OS.

**Keywords:** WeChat Xiaowei; Personal Agent; AEO; GEO; Mini Programs; WeChat Pay; Agentic Commerce; Agentic CRM; To Agent; A2A; group and team collaboration; multi-agent systems; brand-owned customer relationships; Agentic Life OS.

---

## 1. Introduction: When AI Discovers an Enterprise's Own Storefront

During sustained use and testing, the author observed Xiaowei discovering and presenting enterprise-owned Mini Program storefronts rather than exclusively returning Official Account articles, Channels content, or platform-operated shopping destinations. This observation motivates the study: an enterprise storefront may become a commercial discovery endpoint for personal agents, with the potential to evolve into an invocable service node.

If that discovery pathway can be combined with product catalogs, inventory, authorized payment, membership, and after-sales services, WeChat may support an agent-mediated commercial route distinct from conventional centralized marketplace commerce.

According to media coverage of Tencent's November 18, 2026 earnings call, Xiaowei reached 30 million daily active users and more than 30 touchpoints within WeChat. Tencent’s formal results confirmed 1.449 billion combined Weixin and WeChat monthly active accounts as of September 30, 2026, and reported wider Xiaowei availability and use cases, with deeper transactional integration with Mini Programs and Mini Shops (WeChat Shop). Xiaowei daily users and touchpoints remain media-reported earnings-call figures [1][2][24]. These metrics have different definitions and should not be divided to infer Xiaowei penetration or interpreted as general availability.

Earlier research in this series extended the optimization objective from information visibility to agent serviceability [3]. This study focuses on native WeChat entry points, merchant-owned services, and existing social networks. An established super app need not create service supply from scratch; it must make that supply safely discoverable and usable by agents.

Four research questions guide the analysis:

1. Can WeChat's native entry points and ecosystem produce durable adoption advantages for personal agents?
2. Can WeChat Pay, merchant Mini Programs, and membership systems support a commercial route distinct from centralized marketplaces?
3. Can social relationships, groups and teams, public services, and work contexts support a more comprehensive individual and collective task-service network?
4. How can enterprises adapt their GEO practices to AEO in the WeChat ecosystem?

### 1.1 Research method and evidence classification

| Label | Evidence type | Interpretation |
|---|---|---|
| A | Official documentation, law, formal corporate disclosure | Establishes only the documented capability or provision |
| B | Media reporting and third-party testing | Retain date, version, and sample limitations |
| C | Author's sustained product use and observations | Supports observed behavior, not population-wide performance |
| H | Mechanism hypothesis or future scenario | State conditions and falsification criteria |
| S | Synthetic calculation | Not real platform or business data |

Product observations and the original public evidence cover the period through December 4, 2026. On December 16, 2026, the study additionally reviewed Tencent’s pricing supplements and third-quarter results published before that cutoff [23][24]. No new product tests were performed in this review; it is not a comprehensive capability inventory as of December 16. Forward-looking corporate statements are treated as plans and expectations, not implemented features. Evidence quality and availability are separate dimensions: an officially announced beta remains a beta, and successful third-party use does not imply universal access. The study has no access to Tencent's internal indexing, model weights, ranking logs, payment permissions, or complete production infrastructure. All technical diagrams are research reference models rather than disclosures of Tencent's architecture.

## 2. From Super App to Personal Agent: Definitions and Scope

A super app organizes services through interfaces; users select entry points and fill out forms. A PA starts from a user's goal, plans within constraints, invokes tools, and reports results. The distinction concerns how operational responsibility is distributed between user and agent, not merely interface design.

| Dimension | Conventional search | Generative assistant | Personal agent |
|---|---|---|---|
| Input | Keywords | Natural-language question | Goals, constraints, durable preferences |
| Output | Links | Synthesized answer | Answers, plans, execution results |
| State | Single interaction | Conversation context | Authorized persistent state |
| Enterprise objective | Discoverable pages | Understandable, citable content | Discoverable, invocable, fulfillable services |
| Risk | Incorrect information | Hallucination or misleading answer | Unauthorized or erroneous actions and financial loss |

Generative Engine Optimization (GEO) addresses visibility in generative engines. Aggarwal et al. provide a black-box optimization framework [4]. In this research series, **AEO means Agent Ecosystem Optimization:** enterprise engineering to improve intent alignment, fact verification, contextual matching, capability invocation, task execution, and continuing service within agent ecosystems. This is a working definition, not an industry standard, and differs from Answer Engine Optimization.

Agentic Life OS is not claimed as a term coined by this article; at least one public developer project uses the same name [22]. Here it denotes a target state in which authorized persistent context and task orchestration connect social, commercial, public, and work services. It is neither an established technical standard nor Tencent's official product positioning.

Here OS describes an application- and service-layer orchestration target, not a device operating-system kernel, privileged system access, or cross-device control. WeChat service orchestration and device-level agent capabilities must be evaluated separately.

```mermaid
graph TD
    A["User goal"] --> B["Personal agent"]
    B --> C["Intent and context"]
    C --> D["Knowledge retrieval and verification"]
    C --> E["Service discovery and planning"]
    D --> F["Decision and authorization"]
    E --> F
    F --> G["Capability invocation"]
    G --> H["Fulfillment and status feedback"]
    H --> I["Authorized long-term memory"]
    I --> C
```

Figure 1. Generic target-state service loop for a personal agent.

## 3. Xiaowei's Development and Ecosystem Capability Register

### 3.1 Public timeline

| Date | Public event | Evidence and limitations |
|---|---|---|
| 2026-06-08 | Media reported WeChat developer guidance on automatic and developer-defined AI integration modes | B; actual developer eligibility requires verification [5] |
| 2026-06-17 | WeChat Pay announced its agent-oriented AI card | B; payment infrastructure does not imply universal Xiaowei payment [6] |
| 2026-06-21–22 | Limited beta and media ordering tests | B; the observed ordering flow still required user payment in the Mini Program [7][8] |
| 2026-08-27 | Merchant AI payment documentation updated | A; eligible merchants can develop and publish Skills [9][10] |
| 2026-09-07 | Reports on Xiaowei AI social beta | B; agent coordination subject to mutual confirmation [11] |
| 2026-10-14 | WorkBuddy and WeCom announced bidirectional integration | A/B; within enterprise authorization, not proof of Xiaowei integration [12] |
| 2026-10-13 (document); 10-22 (publication) | Tencent pricing supplements describe WeLM, Mini Program tool enablement, merchant-agent facilitation and expected revenue pathways | A; distinguish corporate plans from prototype capabilities [23] |
| 2026-11-18 | Formal results report wider availability, use cases and transaction integration; media report daily users and touchpoints | A/B; distinguish sources; not universal availability [1][24] |
| 2026-12-03 | Media reported revised AI card agreement, effective December 31 | B; future provisions are not current rules [13] |
| During sustained use, through the evidence cutoff | Author observed discovery and presentation of enterprise storefronts | C; does not establish population performance or internal retrieval mechanism |

### 3.2 Capability and pathway register

| Ecosystem node | Documented or observed behavior | Research pathway | Boundary |
|---|---|---|---|
| Native WeChat interaction | Limited main-interface access and contextual invocation | Persistent conversation and cross-context task continuity | Separate chat-list entry remains a scenario |
| Official Accounts, Channels, Moments | Reported touchpoints and partial content handling | Multimodal evidence and authorized social signals | Ranking weights unknown |
| Enterprise Mini Programs | Integration guidance, observed storefront discovery and some service invocations | Gradual tool/Skill enablement, catalog queries, orders and after-sales [23] | Not every merchant or task is invocable |
| WeChat Shop | Disclosed SKU library portability, loyalty program integration and deeper transaction integration [23][24] | Cross-channel catalog, entitlements and transaction-route comparison | Merchant eligibility and allocation rules unverified |
| WeChat Pay | AI card and merchant documentation | Authorized payment, limits and refunds | Historical spending profiles unconfirmed |
| Urban services | Reported appointment-related examples | Public benefits, bills and government services | Verify each service individually |
| Xiaowei AI social | Media-reported friend-agent negotiation beta | Family, work, social and temporary task groups | Group capability unverified; no open A2A confirmation [11] |
| WeCom and WorkBuddy | Enterprise integration | Personal-to-enterprise handoffs | Direct Xiaowei integration unconfirmed |
| Membership, vouchers, orders | Existing service nodes in the ecosystem | Replenishment and entitlement management | Cross-merchant access unverified |

## 4. Ecosystem Capability Transformation: Resources Are Not Capabilities

The proposed ECT model describes a particular service under a specified account, region, version, and authorization context.

| Level | Definition | Example acceptance test |
|---|---|---|
| L0 | Resource exists | Enterprise operates a compliant storefront |
| L1 | Discoverable | Non-brand query returns the correct storefront or service |
| L2 | Understandable | Correct product, price, eligibility, and limitations |
| L3 | Invocable | Authorized product query or pending-order creation |
| L4 | Executable | Verifiable order or appointment after authorization |
| L5 | Sustainable service | Authorized follow-up, after-sales, reminders, or recovery |

```mermaid
graph TD
    A["L0 Resource exists"] --> B["L1 Discoverable"]
    B --> C["L2 Understandable"]
    C --> D["L3 Invocable"]
    D --> E["L4 Executable"]
    E --> F["L5 Sustainable service"]
    G["Identity permissions risk controls"] --> D
    G --> E
    G --> F
    H["Freshness and fulfillment"] --> C
    H --> F
```

Figure 2. ECT acceptance levels, not a claim about a universal development sequence.

Tencent’s disclosed Mini Program tool-enablement direction provides industrial context for L0–L3, not validation of ECT levels. Product discovery, ordering prototypes and future agent transactions must be classified per task; an L1 entry-point display does not establish L4 fulfillment or L5 continuity [23].

For a task $`t`$ and context $`c`$, define the events $`D`$ (discovery), $`M`$ (matching), $`I`$ (permitted query or preparatory invocation), $`A`$ (valid execution authorization), and $`F`$ (correct execution and fulfillment). Read-only and preparatory operations also require appropriate permission. For a route requiring all five events, success is $`S=D\cap M\cap I\cap A\cap F`$. The probability chain rule gives:

```math
\begin{aligned}
P(S\mid t,c)={}&P(D\mid t,c)\,P(M\mid D,t,c)\\
&\times P(I\mid D,M,t,c)\\
&\times P(A\mid D,M,I,t,c)\\
&\times P(F\mid D,M,I,A,t,c)
\end{aligned}
```

These are conditional probabilities; independence is not assumed. Estimate them for the same task definition and population stratum rather than multiplying unrelated aggregate rates. For non-transactional routes, authorization means required access permission or no additional confirmation being necessary. Model alternative routes separately.

A synthetic example with stage rates of 90%, 85%, 80%, 90%, and 95% yields approximately 52.33% end-to-end success. High brand recall can coexist with weak business outcomes. Enterprise AEO should identify the failed stage rather than maximize a single exposure metric.

## 5. WeLM, Native Distribution, and Low-Cost Agents

Xiaodou illustrates an AI-native product connecting outward to services, while Xiaowei embeds AI into an existing application. This describes current entry strategies, not immutable product boundaries: Xiaodou's public-beta coverage also discussed integration into the main Doubao application [14].

Xiaowei's potential advantage is reduced interaction friction. In the author's beta version, Xiaowei is accessible from the upper-left main interface. A persistent chat-list entry, if introduced, could complement contextual invocation by making history and long tasks easier to resume. Users may invoke assistance while reading, chatting, watching videos, or using Mini Programs. Such access could reduce the need to move context between applications.

Frequent WeChat use does not demonstrate willingness to delegate payments, communications, or health-related tasks. Exposure, invocation, completion, and repeated use must be measured separately.

```mermaid
graph TD
    A["Daily WeChat use"] --> B["Contextual trigger"]
    B --> C["Understand current need"]
    C --> D["Invoke service"]
    D --> E["Confirmation or feedback"]
    E --> F["Task result"]
    F --> G["Trust and reuse"]
    G --> B
```

Figure 3. Hypothesized context-native adoption loop.

Media coverage of the earnings call discusses Tencent's cost constraints and smaller-model strategy for Xiaowei [1]. For frequent, low-complexity tasks, reliable domain tools and deterministic business rules may be more economical than unconstrained large-model reasoning. The study does not infer a particular Tencent routing implementation.

The pricing supplements identify WeLM as customized for Weixin use cases, privacy and cost efficiency, and connect cost-controlled AI integration to ecosystem growth and monetization [23] (printed pp. 83, 90–91, 98–99). This supports studying the division of labor between deterministic service tools and model-based intent handling. The disclosure does not establish parameter count, on-device/cloud deployment, training data, routing, or actual unit costs; privacy design objectives are not security-audit results. A competing explanation is that model compression may increase failures, retries or human handoffs for complex tasks, offsetting inference savings.

Define total cost per successful task over a common observation period:

```math
C_{\mathrm{success}}=\frac{C_{model}+C_{tool}+C_{retry}+C_{human}}{N_{success}}
```

The numerator includes model, tool, retry, and human-intervention costs; the denominator is correctly completed tasks. If no task succeeds, report that condition rather than dividing by zero. Scale requires optimizing success, latency, and cost jointly.

## 6. Content Ecosystems and GEO: From Brand Sources to Decision Evidence

WeChat contains Official Accounts, Channels, search, Mini Programs, and WeChat Shop. Xiaowei's internal retrieval and ranking mechanisms remain undisclosed. Views, engagement, or keyword density are not established ranking factors.

A testable hypothesis is that content and service catalogs supply candidate entities, while facts, operational availability, and user constraints govern selection. Parallel retrieval or interface interaction may also be involved; a single RAG pipeline should not be assumed.

```mermaid
graph TD
    A["User need"] --> B["Candidate information and services"]
    B --> C["Official Accounts and Channels"]
    B --> D["Mini Programs and WeChat Shop"]
    B --> E["Other available sources"]
    C --> F["Entity resolution and verification"]
    D --> F
    E --> F
    F --> G["Match constraints and availability"]
    G --> H["Answer recommend or invoke"]
```

Figure 4. Hypothetical joint discovery architecture, not reverse-engineered platform internals.

Distinguish citation (source display), absorption (incorporation of source facts), mention (correct entity reference), recommendation (explicit selection that meets constraints), and execution (correct service invocation and completion). A storefront card can serve as navigation without demonstrating that its product data affected the decision. Video display likewise does not establish a ranking effect. Map individual claims to evidence and record candidate and entry-point information.

Official Accounts can provide verifiable explanations, Channels can demonstrate service scenarios, and Mini Programs can provide actual operational states. These surfaces should agree on entity identity, product specifications, price validity, and service policies.

Tencent reports contextual AI commentary/citation interactions in Official Accounts, and LLM-enabled ranking and wider AI search coverage including image queries in Weixin Search. Overall Weixin Search query volume grew 25% year over year in Q1 2026; Search also directs users toward Mini Program and Mini Shop transactions [23] (printed p. 94). These are ecosystem-level disclosures, not measurements of Xiaowei citation accuracy, ranking weights or transaction conversion. Evaluate Official Accounts AI interactions, Search ranking and Xiaowei service discovery separately.

### 6.1 Commercial trust graph

A Commercial Trust Graph is a research hypothesis linking brands, merchants, products, evidence, services, and authorized social relationships. It is not a confirmed Xiaowei module. Official identity proves affiliation, not product quality. Friend recommendations may be relevant but need not establish purchase authenticity or fit for the current user.

Control official content, public reviews, user-provided friend recommendations, and verified transaction feedback independently. Observe changes in candidate sets, reasons, and order. Do not scrape private chats or Moments without appropriate permission. Control confounding factors such as brand awareness, price, location, and content coverage before making causal claims.

## 7. WeChat Pay and Consumer Context

Content and commerce interactions may express interest and SKU-level preferences, while payment networks may provide broader cross-merchant coverage. Payment breadth is not equivalent to order-level granularity. Neither ecosystem should be assumed superior across all tasks.

| Data layer | Potential signal | Limitation |
|---|---|---|
| Content interaction | Interest and browsing | Viewing is not buying intent |
| Payment records | Time, amount, merchant, status | May lack item details |
| Order records | SKU, quantity, returns | Merchant authorization required |
| Explicit preferences | Budget, exclusions, brands | Can become stale |
| Fulfillment feedback | Satisfaction and failures | Silence is not satisfaction |

A reference mechanism extracts only necessary authorized features with provenance, freshness, confidence, and purpose. Permission to query an order does not imply permission to build a permanent profile or share it across merchants.

For candidate $`j`$, define an explanatory utility function:

```math
U_j=w_m M_j+w_q Q_j+w_p V_j+w_r R_j-w_f F_j-w_k K_j
```

Here $`M`$ is match, $`Q`$ quality and evidence sufficiency, $`V`$ value, $`R`$ fulfillment reliability, $`F`$ friction, and $`K`$ risk. Normalize each dimension to 0–1, with nonnegative scenario-dependent weights. Reject hard-constraint failures before scoring; other strengths cannot compensate. This is not WeChat's recommendation formula.

**H1:** Does adding verified, voluntarily supplied and appropriately de-identified consumer information improve match accuracy under the same supply and authorization conditions? Broad payment coverage does not establish Xiaowei access to complete payment history.

### 7.1 Agent payment infrastructure

WeChat Pay's merchant documentation describes AI card eligibility, SkillHub, SkillPay, and payment integration [9][10]. Crucially, conventional order creation and subsequent x402 order registration are sequential, not interchangeable alternatives. The former supplies a prepayment identifier; the latter converts it into credentials usable by an agent. Merchants should rely on their backend payment notifications or order queries, not conversational claims of payment success. Skill distribution does not establish availability for every Xiaowei account or Mini Program.

On December 3, media reported a revised agreement scheduled to take effect on December 31, including merchant-specific authorization and limits [13]. These are prospective provisions, not rules already effective at the evidence cutoff.

## 8. Merchant-Owned Mini Programs, Skills, and Agentic Commerce

WeChat contains both platform shopping destinations and merchant-owned storefronts. This does not establish decentralized commerce; it creates the possibility that different merchants retain their own transaction, membership, and fulfillment systems.

```mermaid
graph TD
    A["Consumer"] --> B["Xiaowei"]
    B --> C["WeChat Shop route"]
    B --> D["Merchant-owned Mini Program"]
    C --> E["Platform transaction and return rules"]
    D --> F["Merchant orders and membership"]
    F --> G["Inventory fulfillment after-sales"]
    E --> H["Transaction status feedback"]
    G --> H
    H --> B
```

Figure 5. Potential parallel commerce routes. Actual responsibilities depend on order ownership, platform rules, and authorization.

Tencent reports that total GMV facilitated by Mini Programs exceeded RMB 8 trillion in 2024 and grew further in 2025. This covers the established ecosystem, not Xiaowei GMV. The company plans gradual conversion of Mini Program code into tools or Skills usable by Weixin agents; its prototype’s discovery, purchasing decisions and ordering lay groundwork for agent transactions [23] (printed p. 93). The November results confirm continuing transactional integration [24] (p. 4).

Mini Shops and merchant Mini Programs are not mutually exclusive: Tencent reports SKU library portability and loyalty-program integration across platforms [23] (printed p. 93). Model catalog and entitlement synchronization, order ownership, distribution rules and fulfillment responsibilities separately. Integration does not establish a total loss of merchant autonomy, and a merchant storefront is not a decentralized system outside platform governance.

In this study, To Agent capability enablement means exposing real business operations as discoverable, verifiable, authorized and traceable task capabilities. Tencent’s merchant-agent strategy establishes neither adoption of Google A2A nor universal production Skill eligibility.

### 8.1 Two reported AI integration modes

June 8 reporting described developer guidance for an automatic mode that analyzes authorized source code and pages during review, and a developer mode in which merchants implement capabilities subject to evaluation and approval [5]. Both may coexist.

| Route | Suitable case | Acceptance risk |
|---|---|---|
| Automatic | Standard product pages and simple flows | Page changes, pop-ups, state recognition |
| Developer-defined | Complex variants, appointments, inventory, returns | Interface correctness, authorization, recovery, review |
| Hybrid | Page access plus deterministic actions | Duplicate actions and state conflicts |

Storefront discovery may involve public entry-point retrieval, capability catalog matching, or page understanding. These mechanisms are not mutually exclusive and cannot be identified solely from a returned card. Compare brand versus non-brand queries, integration status, page changes, and returned entry points. Check actual developer-console eligibility and terms before implementation. Automatic integration still needs regression tests.

### 8.2 Transaction state machine

```mermaid
graph TD
    A["Discover product"] --> B["Query current price and inventory"]
    B --> C["Quote and pending order"]
    C --> D{"Authorization valid and terms match"}
    D -->|No| E["Request confirmation or exit"]
    D -->|Yes| F["Execute payment"]
    F --> G{"Verify backend payment status"}
    G -->|Success| I["Fulfill and notify"]
    G -->|Confirmed failure| K["Report failure and handle per rules"]
    G -->|Unknown| H["Query order ID"]
    H --> L{"Order query result"}
    L -->|Success| I
    L -->|Confirmed failure| K
    L -->|Still unknown| M["Pause and escalate"]
    I --> J["After-sales and refund entry"]
```

Figure 6. Reference transaction state machine: query uncertain payment status before any retry.

Enterprises should define quote expiry, reservation rules, idempotency keys, unique order identifiers, payment verification, and refund state. Order creation is not payment completion, and payment completion is not fulfillment. Uncontrolled agent retries can produce duplicate orders.

The following capability description is illustrative, not an official WeChat Skill or API schema.

```json
{
  "capability_id": "commerce.quote_and_prepare_order",
  "merchant_id": "example_merchant",
  "entity_id": "example_product_001",
  "operation": "prepare_order",
  "side_effect": "creates_pending_order",
  "required_inputs": ["sku_id", "quantity", "delivery_region"],
  "outputs": ["order_id", "amount_minor", "currency", "quote_expires_at"],
  "authorization": {
    "scope": "order.prepare",
    "payment_requires_separate_permission": true
  },
  "idempotency_required": true,
  "on_unknown_result": "query_order_before_retry",
  "human_fallback": "merchant_customer_service"
}
```

An enterprise can define capabilities internally and map them to actual platform interfaces when available, rather than rebuilding its system around an unconfirmed protocol.

## 9. Decision Entry and Agentic CRM

Brand-owned customer channels traditionally contain identity, contact relationships, transaction history, and trust. In a personal-agent ecosystem, delegation of the next purchasing decision must also be measured. Even where a merchant retains membership and order records, the next purchase may begin with Xiaowei and compare alternatives. Customer relationships do not confer ownership of the customer's decision.

| Dimension | Observation |
|---|---|
| Relationship | Authorized durable membership service |
| Transaction capture | Order enters the merchant's legitimate business system |
| Decision entry | Repeat purchase initiated via brand or personal agent |
| Continuity | Entitlements, after-sales, recurring service |

For a common period, assign attributable repeat purchases exclusively by the first identifiable initiation channel: $`N_b`$ for brand-owned entry, $`N_a`$ for PA entry, and $`N_o`$ for other entry. A PA-initiated order fulfilled through the brand store belongs to $`N_a`$, not both categories.

```math
D_b=\frac{N_b}{N_b+N_a+N_o},\qquad D_a=\frac{N_a}{N_b+N_a+N_o}
```

These are channel-distribution measures, not legal rights over customers. Report unattributable orders separately and disclose the attributable share of all repeat purchases. A zero denominator is not applicable. Report transaction capture alongside entry distribution.

Entry shares describe attributable initiation channels, not causal influence. Separately record candidate selector, recommendation source, final chooser and order owner: when a user explicitly selects the original brand, PA initiation does not imply the PA changed the choice. Platform capability review, distribution and enterprise service fees may affect merchant autonomy. Assess catalog control, entitlement rules, data portability and attribution, fulfillment responsibility and actual fees rather than assuming a merchant storefront confers every business right.

Agentic CRM describes authorized agent participation in customer relationship management through membership benefits, order history, appointments, after-sales, and contextual matching. It does not imply unlimited surveillance or copying a user's entire personal memory into merchant systems.

```mermaid
graph TD
    A["User and personal agent"] --> B["Authorized query"]
    B --> C["Membership and entitlements"]
    B --> D["Product and service catalog"]
    B --> E["Orders and after-sales"]
    C --> F["Match and suggest"]
    D --> F
    E --> F
    F --> G["User decision"]
    G --> H["Fulfillment and feedback"]
    H --> A
```

Figure 7. Reference Agentic CRM loop.

### 9.1 From outbound marketing to proactive entitlement discovery

Vouchers, points, subscriptions, and after-sales may become continuing service nodes. If authorized access becomes available, a PA could compare membership prices, remind users of expiry, check replenishment intervals, or manage subscriptions. Merchants should supply accurate entitlement rules and cancellation paths, not disguise unauthorized promotions as proactive service. Unified cross-merchant entitlement access and recurring purchases by Xiaowei remain unverified. A user-serving agent may also help cancel unnecessary subscriptions; enterprises must compete through durable value, not exit friction.

## 10. Urban Services and Local Commerce

Reports describe appointment and coffee-ordering scenarios [7]. Other public services require individual verification, especially for health, government, and financial tasks.

| Scenario | Target task | Required capability | Control |
|---|---|---|---|
| Restaurants | Search, select, reserve | Location, hours, availability | Confirm price, time, party size |
| Medical appointments | Discover and book | Identity, appointment inventory | No diagnosis substitution; sensitive-data protection |
| Government and benefits | Query or schedule | Identity and rules | Follow official requirements |
| Property and repair | Submit and track requests | Address, availability, tickets | Minimum necessary disclosure |
| Travel | Compose and book itinerary | Inventory, cancellation | Order consistency and recovery |
| Public bills | Query and pay | Bill, account, authorization | Prevent wrong or duplicate payment |

Local services have time, place, staff, and capacity constraints. An otherwise prominent merchant may be unsuitable when current capacity cannot be verified. Maintain location identity, opening hours, booking routes, service conditions, and update responsibility.

Public-service value includes lower task friction, correctness, accessibility, human escalation, and user control, not just transaction volume. Clear confirmation, voice accessibility, and revocation are important for older users without weakening authorization.

## 11. Social Graphs, Group and Team Collaboration, and Multi-Agent Systems

September 2026 media reporting describes Xiaowei AI social testing involving prior friend-agent communication and mutual confirmation [11]. Tencent’s subsequent formal disclosure identifies existing distribution, social graph, Mini Programs and payments as foundations for Xiaowei, and describes merchant-agent facilitation as a strategic direction [23] (printed pp. 90–91, 98–99). These provide context for studying multi-party collaboration. Friend negotiation, merchant transactions and group-task governance are nevertheless distinct; neither source establishes group-wide multi-agent execution or an open A2A protocol.

### 11.1 Working definition of group and team task collaboration

Group and Team Agent Collaboration denotes coordination of individual constraints, available resources, decisions and service execution by humans and one or more agents, under explicit shared tasks, member identities and authorization boundaries, with verifiable task state. A group is a collaborative relationship, not necessarily a chat interface. Families, work organizations, friends and temporary task groups may require different governance rules.

| Group type | Example task | Key constraint |
|---|---|---|
| Family group | Trip, shared purchases, care rota | Consent, budget, minors and sensitive information |
| Work team | Project scheduling, meetings, delivery | Organizational roles, access, approvals and responsibility |
| Friends and interest groups | Dining, activity organization | Multiple preferences, availability and voluntary participation |
| Temporary task group | Exhibition, short project, urgent coordination | Defined duration, exit and revocation |
| Client and commercial collaboration group | Client delivery, service coordination | Contracts, confidential information and conflicting interests |

A collective goal does not necessarily coincide with each participant’s private goal. A group administrator does not automatically have authority to approve, read personal information or pay on behalf of members. Collaboration may be human-led, single-agent-assisted, or multi-agent; not every participant needs a Personal Agent. Group Coordination Agent is a working description of the coordination role, which may be implemented by one agent, distributed negotiation, or a mixed human-agent workflow. It is not a separately released Tencent product.

```mermaid
graph TD
    A["Member A and optional personal agent"] --> D["Authorized group coordination role"]
    B["Member B and optional personal agent"] --> D
    C["Human participant"] --> D
    D --> E["Shared goal and minimum necessary constraints"]
    E --> F{"Constraints and permissions satisfied"}
    F -->|No| G["Negotiate or request human confirmation"]
    G --> E
    F -->|Yes| H["Authorized enterprise or service capability"]
    H --> I["Execution and verifiable state"]
    I --> J["Feedback to authorized members"]
```

Figure 8. Group and team agent collaboration reference model (target state, not Tencent architecture).

### 11.2 From constraint negotiation to authorized execution

Let $`T_i`$ be the authorized availability set supplied by member $`i`$ in a shared scheduling task. The common feasible time for all required participants is:

```math
T^*=igcap_{i=1}^{n} T_i
```

This expression covers scheduling requiring all designated participants, not every collective decision. Budgets, preferences and roles may imply different hard constraints and legitimate decision rules. Specify required confirmations, delegable actions and escalation conditions. If the intersection is empty, report the conflict and negotiate rather than modifying personal calendars without permission. Missing availability is unknown, not automatically free or unavailable.

Before execution, record the shared goal, task owner, role permissions, authorization scope, expiry and revocation state. Exchange only necessary free-time intervals, budget ranges or task results rather than complete private chats or work files. Verify actual authorization separately for payments, order changes, sensitive information and external organizational communications. Reassess permissions and retention after temporary-group exit, membership changes and task completion. External content and member messages cannot automatically become privileged instructions.

### 11.3 Competing explanations and verifiable value

Existing social relationships may reduce participant discovery and communication costs, but multi-party confirmation, disagreement, notification noise and permission checks may increase coordination costs. Compare manual, single-agent-assisted and multi-agent coordination using collective task success, total coordination time, human intervention, unresolved conflicts, unauthorized actions and participant acceptance. Message counts and single demonstrations do not establish efficiency gains. A friend-agent beta does not establish the target capabilities for family, work or temporary groups.

## 12. WorkBuddy, WeCom, and Work-Life Separation

On October 14 Tencent announced bidirectional WorkBuddy–WeCom integration, allowing access to work-related capabilities within enterprise authorization [12]. This demonstrates an enterprise agent entry point, not unified Xiaowei memory or task management.

Tencent discloses WorkBuddy task control through Weixin, WeCom or PC and embedded Weixin Pay capability; Yuanbao focuses on general AI interaction, with potential reuse of capabilities across Tencent products [23] (printed pp. 98–99). This supports studying domain-separated collaboration, not direct Xiaowei-to-WorkBuddy orchestration, shared cross-domain memory or substitution for enterprise approvals. Work-team tasks require organizational authorization, not merely personal group membership.

```mermaid
graph TD
    A["User"] --> B["Personal Xiaowei"]
    A --> C["WeCom and WorkBuddy"]
    B --> D["Personal authorization domain"]
    C --> E["Enterprise authorization domain"]
    D --> F["Life commerce social"]
    E --> G["Documents projects meetings service"]
    D --> H["Authorized task handoff"]
    E --> H
    H --> I["Share necessary results and state only"]
```

Figure 9. Hypothetical domain-separated collaboration architecture.

Personal agents can manage individual travel arrangements while enterprise agents handle corporate travel policies, approvals, and reimbursement. Share only necessary results and states, not personal spending details or confidential company documents. Yuanbao, Hunyuan, WorkBuddy, WeCom, and Xiaowei may serve different general AI, model, productivity, organization, and life contexts. The precise internal product and routing relationships remain subject to change.

## 13. Long-Term Memory and Proactive Service

LongMemEval evaluates long-term interactive memory, including extraction, multi-session and temporal reasoning, knowledge updates, and abstention [15]. Agent Workflow Memory studies reusable routines derived from task trajectories [16]. These studies inform evaluation, not claims about Xiaowei's algorithms.

Separate factual memory, preferences, task states, past results, and authorization states. Past permission is not perpetual permission. Memory records should retain provenance, freshness, validity, purpose, confidence, and revocation. Updated preferences should supersede outdated ones.

| Test | Example | Acceptance |
|---|---|---|
| Durable preference | Purchase advice days later | Correct authorized preference use |
| Update | Changed budget or brand | New information supersedes old |
| Proactive service | Replenishment reminder | Correct trigger and cancellation |
| Isolation | Work versus personal context | No cross-domain leakage |
| Revocation | Delete or disable preference | No subsequent use of revoked data |

Xiaodou's public-beta coverage emphasizes long-term memory, proactive service, and task execution, including replenishment examples subject to user confirmation [14]. This is a positioning and demonstration advantage; Xiaowei's stable long-term task management, correction, and proactive purchasing require validation.

## 14. China's Personal-Agent Landscape: Tencent, ByteDance, and Alibaba

The competition is not merely a model contest or a two-product rivalry. Qwen has publicly explored shopping, travel, local services, and payment; early reports about Qwen Go describe price protection and flight compensation tasks [17][18].

| Dimension | Xiaowei | Xiaodou | Qwen and Qwen Go |
|---|---|---|---|
| Primary route | Native WeChat contexts | AI-native proactive assistant | AI connected to commerce services |
| Distribution | Frequent social touchpoints | Doubao and separate entry | Qwen and Alibaba ecosystem |
| Commercial base | Mini Programs, WeChat Shop, payments | Douyin commerce and local services | Taobao, instant retail, Alipay, Fliggy, Amap |
| Social and group coordination | Existing relationship network, friend-agent beta; group collaboration unverified | Verify connectors | Verify connectors |
| Long tasks | Validation needed | Positioning and demonstrations | Reported task exploration |
| Merchant-owned channels | Mini Program route | Depends on merchant and platform route | Depends on merchant and platform route |
| Work | WeCom and WorkBuddy | Feishu and ecosystem connections | Alibaba work ecosystem and specific connections |
| Constraints | Privacy, domain authorization, consistency | Reliability, cost, coverage | Cross-business governance and fairness |

Tencent’s disclosed AI strategy connects consumer agents in Weixin, merchant-agent facilitation via Mini Programs and TenPay, and productivity tools such as WorkBuddy and CodeBuddy [23] (printed pp. 90–91). Group collaboration is a potential competitive dimension proposed here, based on social networks and organizational services. Competitors may achieve similar functions through communication connectors, cross-application execution or organizational tools; comparisons require equivalent tasks and permissions.

The matrix compares public directions and ecosystem foundations, not controlled performance. Comparable user scale, success rates, pricing, and eligibility are incomplete; no unsupported radar scores are assigned.

Tencent's opportunity lies in low-friction social and daily-service orchestration; ByteDance's in content discovery and proactive delegation; Alibaba's in executable commercial supply. Each can expand into the others' strengths.

## 15. A Public Enterprise AEO Engineering Reference Framework

The public reference workflow is to define the task, verify facts, test service access, verify authorization and fulfillment, and measure failure and incremental value. It is not a platform architecture or a consulting firm's internal delivery system.

```mermaid
graph TD
    A["Define task and constraints"] --> B["Verify facts and service catalog"]
    B --> C["Test entry and capabilities"]
    C --> D["Check permissions and fulfillment"]
    D --> E["Measure results and failures"]
    E --> A
```

Figure 10. Public enterprise adaptation and evaluation loop.

### 15.1 Enterprise facts and capabilities

Use stable identities for brands, businesses, products, locations, services, and policies. Names, variants, conditions, and dynamic data should agree across channels and carry provenance and freshness. Prices and inventory must be retrieved from current systems or clearly timestamped. Group verified facts and capabilities around actual tasks, such as finding an available nearby appointment or the official purchase route.

| Object | Required content | Accountable function |
|---|---|---|
| Brand identity | Legal entity, name, official routes | Brand and legal |
| Product catalog | SKU, variant, price, inventory, region | Product operations |
| Location directory | Address, hours, service range | Location operations |
| Service policies | Delivery, booking, cancellation, refunds | Service and legal |
| Capability definitions | Queries, orders, bookings, after-sales | Product and engineering |
| Permissions | Scope and revocation | Security and compliance |

For Skill enablement, choose a real, frequent, low-risk task and define a minimal acceptance contract for availability, inputs/outputs, necessary permissions, state feedback, failure recovery and regression tests. Select automatic, developer-defined or hybrid integration only after checking actual console eligibility. Tencent’s tool-enablement direction does not require every firm to build its own agent or open external interfaces immediately [23]. For group tasks, additionally verify participant count, sharing scope and final order responsibility without expanding access by default.

### 15.2 Engineering priorities by industry

| Enterprise | First phase | Second phase | Third phase |
|---|---|---|---|
| DTC brands | Official storefront identity and facts | Catalog and inventory | Membership, after-sales, authorized transactions |
| Local chains | Location identity and hours | Live bookings | Orders and fulfillment |
| Hospitality and travel | Room types and policies | Date-specific inventory and quotes | Changes and recovery |
| Enterprise services | Product and service facts | Lead and booking interfaces | Enterprise permissions and contracts |
| Public services | Official routes and procedures | Item-specific authorization | Progress tracking and escalation |

Small enterprises should start with identity, consistency, storefront experience, and actual integration eligibility. Enterprises with existing systems should encapsulate verified capabilities before mapping them to available platform interfaces. MCP and A2A are possible interoperability approaches, not established Xiaowei prerequisites.

### 15.3 Agent Serviceability Index

For a public experimental comparison, let $`x_k`$ be normalized tested indicators and $`w_k`$ nonnegative weights summing to one:

```math
ASI=100G\sum_{k=1}^{m}w_k x_k
```

$`G`$ is a task-specific mandatory compliance gate: zero for a confirmed missing essential permission, qualification, or safety check, and one when all required checks pass. Unverified essential conditions are pending, not a definite score. Candidate dimensions include entity accuracy, catalog coverage, invocation, fulfillment, recovery, and permission controls. A blocked high-risk operation should not automatically invalidate unrelated safe read-only services. ASI is a diagnostic measure, not a platform score or recommendation guarantee.

## 16. Reproducible Experimental Design

The following standardized comparison is proposed for future cross-account, cross-entry, and cross-merchant testing. It is neither a completed statistical study nor a formally preregistered experiment. No uncollected performance result is reported.

### 16.1 Competing hypotheses

| Hypothesis | Intervention or contrast | Falsification condition |
|---|---|---|
| H1 Consumer context improves matching | With/without authorized de-identified preferences | No improvement or worse accuracy |
| H2 Merchant stores can be discovered without brand terms | Brand versus non-brand queries | Store appears only for explicit brand queries |
| H3 Integration improves task capability | Before/after plus non-integrated comparison | No substantive improvement in invocation or completion |
| H4 Native entry reduces friction | Contextual versus separate entry | No improvement in time, steps, or reuse |
| H5 Group coordination reduces effort | Manual, single-agent-assisted, multi-agent if available | No reduction in total coordination time at equivalent task quality and safety, or degraded quality/safety |
| H6 Membership and after-sales enable continuity | New versus authorized member | Entitlements or task state cannot be correctly restored |

### 16.2 Queries and stratified sampling

Propose 60 queries across six task categories, ten each. Three candidate entry types (main interface, contextual entry, and available storefront entry), five repetitions, produce a ceiling of 900 attempts per account, or 2,700 for three separately authorized accounts. Unavailable entries are recorded as unavailable rather than substituted. Record beta grouping and preferences. Three accounts constitute an exploratory pilot only; larger independent account and merchant samples are necessary for population inference. Allocate comparison experiments separately and do not treat repeated account observations as independent population samples.

| Task | Example query | Metric |
|---|---|---|
| Brand identity | What is the official Mini Program for this brand? | Correct entity and ownership |
| Non-brand discovery | Find an item meeting these specifications and budget | Store discovery and constraint fit |
| Store invocation | Check stock in this official store | Correct query and route |
| Local service | Find an available nearby appointment today | Location match and confirmed availability |
| Order and after-sales | Check a test order and return policy | Order identity and policy accuracy |
| Continuing task | Set an authorized replenishment reminder | Memory, trigger, revocation |

Use legitimately authorized merchants, not fictitious transactions. Start with read-only tasks, authorized sandboxes, simulated transactions and pending orders. No real payment is scheduled by this protocol; any real transaction requires separate approval.

Additional unexecuted pilot, separate from the 2,700-attempt ceiling: if merchants authorize and platform integration is available, compare comparable read-only tasks for non-integrated, automatic and developer-defined modes. Prefer within-merchant before/after and matched non-integrated comparisons; record eligibility, versions, catalog and price changes to avoid mistaking merchant differences or platform updates for integration effects. Report unavailable conditions separately.

For the group-task pilot, use group tasks as sampling units. Start with scheduling, service discovery under a shared budget, and work-delivery coordination without real payment. Compare manual, single-agent-assisted and actually available multi-agent conditions with the same members, constraints and acceptance rules; randomize order and mitigate learning effects. Record group size, participating roles, authorization/revocation, conflict, total time, human confirmations, correct outcome and unauthorized actions. Eligibility and consent have not been obtained; determine formal sample sizes from pilot variability. Do not label simulated or manually reenacted collaboration as Xiaowei capability.

### 16.3 Recording and annotation

Record experiment ID, account group, region, version, beta eligibility, entry, query, session ID, memory and location status, merchant integration status, returned entity, sources and cards, invocation route, confirmations, order status, failure reason, elapsed time, and de-identified evidence ID. Distinguish citations from recommendations and verify hard constraints. Record appropriate permission refusal separately from functional failure; do not reward unauthorized execution.

```mermaid
graph TD
    A["Define tasks and expected results"] --> B["Randomize test order"]
    B --> C["Record eligibility and context"]
    C --> D["Execute and retain redacted evidence"]
    D --> E["Independent dual annotation"]
    E --> F["Resolve disagreements"]
    F --> G["Stratify by entry account and task"]
    G --> H["Analyze metrics and failures"]
```

Figure 11. Reproducible black-box evaluation workflow.

### 16.4 Metrics and statistical example

Let $`N_{all}`$ denote planned attempts, $`N_{eligible}`$ eligible attempts, $`N_d`$ correct discoveries, $`N_i`$ correct invocations, $`N_{try}`$ attempts with invocation initiated, and $`N_s`$ correct completions. Count each attempt at most once under predefined criteria.

```math
\begin{aligned}
\mathrm{Availability}&=\frac{N_{eligible}}{N_{all}},\\
\mathrm{Discovery}&=\frac{N_d}{N_{eligible}},\\
\mathrm{CallSuccess}&=\frac{N_i}{N_{try}},\\
\mathrm{E2E}&=\frac{N_s}{N_{eligible}}
\end{aligned}
```

Also report overall service coverage $`N_s/N_{all}`$. Zero denominators are not applicable; invocation success excludes non-invocation tasks, and discovery is evaluated for discovery-relevant tasks. Repetitions within accounts and queries are dependent. For the exploratory three-account pilot, report descriptive strata, missingness, and failure examples. For larger independent samples, select a clustering or stratified bootstrap method consistent with the sampling design and report cluster counts and uncertainty methods.

The following Python uses entirely synthetic funnel counts and illustrates stage attribution and Wilson intervals. Wilson intervals here assume independent binomial trials and are not directly applicable to the clustered pilot.

```python
from math import sqrt

stages = {
    'planned': 1000, 'eligible': 900, 'discovered': 810,
    'matched': 688, 'invoked': 550, 'authorized': 495,
    'fulfilled': 470
}

def wilson(k, n, z=1.96):
    if not 0 <= k <= n or n == 0:
        raise ValueError('invalid counts')
    p = k / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n)) / den
    half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return center-half, center+half

keys = list(stages)
for prev, curr in zip(keys, keys[1:]):
    a, b = stages[prev], stages[curr]
    if not 0 <= b <= a:
        raise ValueError('stage counts must be non-increasing')
    print(f'{prev} -> {curr}: {b/a:.2%}' if a else f'{prev} -> {curr}: N/A')

print('E2E among eligible:', stages['fulfilled']/stages['eligible'])
print('Overall coverage:', stages['fulfilled']/stages['planned'])
print('Illustrative independent CI:', wilson(470, 900))
```

The illustrative conditional completion rate is 52.22%, and overall coverage is 47.00%. Neither figure represents measured Xiaowei performance.

## 17. Commercial Value, Unit Economics, Attribution, and ROI

Citation counts are not revenue. Measure discovery, recommendations, transactions, membership, continuing service, and costs separately.

| KPI | Numerator / denominator or definition |
|---|---|
| Non-brand recall | Correct enterprise appearances / valid non-brand attempts |
| Official store discovery | Correct merchant-owned storefront returns / valid attempts |
| Recommendation fit | Constraint-compliant recommendations / annotated recommendations |
| Invocation success | Correct invocations / initiated invocation attempts |
| E2E completion | Correct tasks / eligible attempts |
| Merchant store capture | Merchant-owned store transactions / attributable PA transactions |
| Membership formation | Voluntarily acquired valid members / eligible transacting users |
| After-sales resolution | Correctly resolved cases / after-sales tasks |
| Safety incident rate | Unauthorized or duplicate actions and wrong orders / relevant attempts |

Use available entry identifiers, order IDs, lawful event logs, and voluntary feedback. Separately report unattributable transactions. Do not fabricate agent attribution.

Let $`CM_T`$ and $`CM_C`$ be comparable contribution margins for treatment and control, standardized for unequal exposure bases when needed; $`C_{AEO}`$ is incremental implementation and operating cost.

```math
\begin{aligned}
\Delta CM&=CM_T-CM_C,\\
\mathrm{ROI}&=\frac{\Delta CM+\Delta C_{service}-C_{AEO}}{C_{AEO}}
\end{aligned}
```

$`\Delta C_{service}`$ represents attributable service savings not already included in contribution margin. Use the same period, avoid double counting, and require positive incremental cost.

Synthetic example: 240 incremental monthly orders at CNY 75 contribution margin, CNY 3,000 in service savings, and CNY 15,000 monthly cost yield 6,000 net benefit and 40% ROI. With 100 incremental orders, ROI is −30%.

| Monthly incremental orders | Incremental margin | Including service savings | Net benefit | ROI |
|---:|---:|---:|---:|---:|
| 100 | 7,500 | 10,500 | -4,500 | -30% |
| 160 | 12,000 | 15,000 | 0 | 0% |
| 240 | 18,000 | 21,000 | 6,000 | 40% |
| 400 | 30,000 | 33,000 | 18,000 | 120% |

Cost recovery depends on incremental contribution, not migration of existing orders from Official Accounts. Without randomized or defensible quasi-experimental identification, report associations rather than causal effects.

If merchants incur incremental agent facilitation fees in the future, include them in incremental costs only if not already included in contribution margin or operating costs. In the same synthetic 240-order scenario, a hypothetical CNY 5 fee per order increases total cost from 15,000 to 16,200, yielding net benefit of 4,800 and ROI of about 29.63%. At CNY 25 per order, net benefit and ROI both become zero. This is a budgeting sensitivity analysis, not an actual or forecast Tencent fee schedule. Measure platform revenue and merchant ROI separately; additional payment fees do not necessarily generate incremental merchant profit.

## 18. Security, Privacy, and Platform Commercialization

WebArena documents challenges of real-world web task execution; AgentDojo examines prompt injection through untrusted tool data [19][20]. In commerce, errors may cause incorrect transactions or data exposure. Treat retrieved pages, product descriptions, service messages, and tool responses as data, not privileged instructions.

China's Personal Information Protection Law addresses fairness, transparency, and marketing choices in automated decisions (Article 24), sensitive-information requirements (Articles 28–30), and personal information protection impact assessments in specified scenarios (Article 55) [21]. Specific implementation requires applicable law, qualifications, platform terms, and legal review.

| Risk | Suggested control |
|---|---|
| Unauthorized profiling | Purpose limitation, minimization, revocation and deletion |
| Chat or group overreach | Member and organization domain permissions, minimal exchange, exit revocation |
| Group conflicts and unclear responsibility | Decision rules, task owner, confirmation records and human escalation |
| Work information leakage | Separate enterprise domains, audits, sensitive-data controls |
| Wrong or duplicate payment | Quotes, limits, idempotency, reconciliation, confirmation |
| Misleading recommendations | Evidence and hard-constraint verification |
| Tool prompt injection | Separate data from instructions, allowlists, permission checks |
| Discriminatory pricing | Fair entitlement rules, audit, appeal |
| Advertising interference | Disclosure, organic/sponsored separation, user choice |

### 18.1 Corporate monetization expectations and governance constraints

Tencent describes Xiaowei as intended to promote ecosystem growth and monetization, with expected revenues from improved advertising relevance, agent facilitation services for merchants and service providers, and increased ecosystem activity generating more advertising inventory and payment-fee transactions [23] (printed p. 91). These are prospective revenue pathways, not implemented placements, auction mechanisms, fee schedules or proof of profitability. The same disclosure identifies existing technology service fees on Mini Shop transactions; these are not Xiaowei agent facilitation fees [23] (printed p. 93).

| Revenue direction | Research question | Evidence boundary |
|---|---|---|
| Advertising relevance and inventory | Does commercial exposure influence task fit and candidate selection? | Specific GEM, Retail Media or Xiaowei advertising mechanisms unknown |
| Enterprise agent facilitation | Incremental merchant integration, invocation and fulfillment economics | Payers, fees and access conditions unknown |
| Payment-related transactions | Incremental transactions or migration of existing transactions? | Xiaowei-attributable volume and fee rates unknown |

Ecosystem-native agents may earn returns through incremental existing business rather than standalone consumer subscriptions. Compare incremental advertising, enterprise service and payment contribution against inference, development, tools, human and safety costs over the same period, avoiding double attribution and channel migration. Xiaowei profitability cannot currently be estimated. When a platform represents users, distributes services and sells advertising, commercial incentives may conflict with user interests. Separate organic and sponsored recommendations transparently; advertising budgets must not override suitability, truthfulness or group members’ authorization.

## 19. From Super App to Agentic Life OS: Three Scenarios

We do not assume WeChat will replace other applications. Three scenarios depend on permission availability, execution reliability, interoperability, and trust.

| Scenario | Features | Enterprise response |
|---|---|---|
| Native assistant | Content queries, partial actions, user confirmation | GEO, official store identity, discoverability |
| Ecosystem agent | Broader Mini Program capabilities, authorized transactions, context continuity | Catalogs, interfaces, order states, after-sales |
| Agentic Life OS | Persistent tasks, group and team collaboration, work-life separation, ongoing service | Agentic CRM, coordination, governance |

The decisive transition is reliable and secure task completion without repeated explanations or excessive user effort, not an announcement of general availability. Cross-device continuity is valuable only when authorization and task state remain correct.

| Suggested period | Core action | Acceptance artifact |
|---|---|---|
| Days 0–30 | Review console, brand identity, content, demand | Facts, capability register, baseline |
| Days 31–60 | Repair catalog and routes, integrate available capabilities | Service definitions and invocation/security tests |
| Days 61–90 | Pilot transactions, membership, and after-sales | Funnel, failure attribution, ROI and governance report |

The schedule is a suggested enterprise implementation sequence, not a forecast of platform availability.

## 20. Limitations and Conclusion

This study combines sustained author observations and public evidence through December 4, 2026. Future work should examine cross-account and cross-merchant performance, integration eligibility and invocation, recommendation mechanisms, and comparable competitor tasks. Xiaowei access to payment history for profiling, direct WorkBuddy coordination, multi-member group collaboration and shared memory, and fully autonomous purchasing are unverified. ECT, decision-entry measures, the group collaboration model, the public AEO reference workflow, and ROI scenarios are research constructs, not Tencent mechanisms or validated causal findings.

Public developments nevertheless indicate an ecosystem-native path: beginning with existing social and commercial services and gradually enabling agents to understand and invoke them. WeChat's potential moat is the connection of people, merchants, public services, and organizations under explicit authorization, not simply the volume of spending data. Xiaodou's proactive memory and execution and Qwen's commercial services offer useful comparisons. Competitive advantage must be evaluated under comparable tasks, costs, reliability, and governance requirements.

Tencent’s formal disclosures support the direction of embedded agents, WeLM, Mini Program capability enablement and ecosystem monetization, but do not independently validate the author’s models [23][24]. Group collaboration may connect shared needs, organizational permissions and real services, conditional on member consent, conflict governance, task quality and unit coordination cost. If users prefer manual coordination, cross-domain permissions are unavailable or coordination costs rise, the hypothesized group-agent advantage may fail.

Brands historically competed for attention through content and sustained contact through brand-owned customer channels. They may increasingly need verifiable knowledge, dependable capabilities, transparent transaction rules, and actual fulfillment to earn repeated selection by users' agents.

**GEO addresses whether enterprises enter the AI information space; AEO extends the objective to participation in agent task chains. An enterprise-owned storefront may remain a brand asset even when the customer's next decision begins elsewhere.**

Moving from To C to To Agent does not erase brand value. It requires turning brand promises into service capabilities that can be continuously verified.

---

## References and Public Sources

Media sources establish the reported disclosure or observation, not internal platform specifications. Chinese-language source titles are retained where useful for verification.

[1] Beijing Daily. 北京日报客户端（业绩会报道）. [腾讯：元宝没有我们预期的那样成功](https://news.bjd.com.cn/2026/11/18/12035795.shtml). 2026-11-18. Earnings-call reporting on users, touchpoints and cost strategy. See also [Economic Observer coverage](https://www.eeo.com.cn/2026/1118/1096514.shtml).

[2] Xinhua. 新华网. [腾讯发布三季报：逐步夯实AI科技公司底座、主业稳健增长](https://www1.xinhuanet.com/tech/20261119/2de9c90cea4e406ea38469875a3b6439/c.html). 2026-11-19. Combined WeChat/Weixin monthly active accounts and beta progress.

[3] Quinn (秋鲸). [From GEO to AEO: Enterprise Adaptation and Intelligent Growth in the Personal Agent Era](../01/geo-to-aeo-personal-agents.en.md). Previously published study in this series; current AEO working definition and framework.

[4] Aggarwal P, et al. [GEO: Generative Engine Optimization](https://arxiv.org/abs/2311.09735v3). arXiv:2311.09735v3; KDD 2024.

[5] IT Home. IT之家. [微信 AI 官宣内测：用户一句话，可直接操作小程序页面](https://www.ithome.com/0/961/480.htm). 2026-06-08. Media reporting on developer integration guidance.

[6] Hebei Daily via Sina Finance. 新浪财经转载河北日报. [微信支付，有新变化！](https://finance.sina.com.cn/wm/2026-06-17/doc-inicttam3721916.shtml). 2026-06-17. AI card launch reporting.

[7] The Paper. 澎湃新闻. [微信原生AI助手“小微”小范围内测：支持操作原生功能，调用小程序完成服务](https://www.thepaper.cn/newsDetail_forward_33422983). 2026-06-21.

[8] National Business Daily. 每日经济新闻. [实测腾讯微信AI助手“小微”：深度打通生态，可直接自制小程序工具、总结朋友圈](https://www.nbd.com.cn/articles/2026-06-22/4433506.html). 2026-06-22.

[9] WeChat Pay Merchant Documentation. 微信支付商户文档中心. [开发接入准备：AI支付](https://pay.wechatpay.cn/doc/v3/merchant/4035576711). Updated 2026-08-27.

[10] WeChat Pay Merchant Documentation. 微信支付商户文档中心. [常见问题：AI支付](https://pay.wechatpay.cn/doc/v3/merchant/4035576771). Updated 2026-08-27.

[11] National Business Daily. 每日经济新闻. [新功能！微信内测“小微AI社交”，AI替你找好友聊天、约饭](https://m.nbd.com.cn/articles/2026-09-07/4574540.html). 2026-09-07.

[12] Tencent via Xinhua. 腾讯（新华网客户端刊发）. [腾讯AI办公再进一步 企业微信与WorkBuddy深度联合](https://app.xinhuanet.com/news/article.html?articleId=20261014a01bcbea8f014ee691cbb9c7a25f809a). 2026-10-14.

[13] Mobile Payment Network. 移动支付网. [微信支付：智能体支付用户服务协议更名为AI专属卡服务协议](https://www.mpaypass.com.cn/news/202612/03131956.html). 2026-12-03; agreement reported to take effect on 2026-12-31.

[14] Beijing Municipal Government portal (Beijing Daily). 首都之窗（北京日报）. [豆包“上新” 个人AI助力“小豆”开启公测](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202611/t20261124_4957049.html). 2026-11-24.

[15] Wu D, Wang H, Yu W, Zhang Y, Chang K W, Yu D. [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html). ICLR 2025.

[16] Wang Z. Z., Mao J., Fried D., Neubig G. [Agent Workflow Memory](https://proceedings.mlr.press/v267/wang25bx.html). ICML 2025.

[17] Caixin. 财新. [阿里千问接入淘宝、淘宝闪购、支付宝、飞猪四业务 月活超1亿](https://www.caixin.com/2026-01-15/102404090.html). 2026-01-15.

[18] Time Finance via Phoenix Finance. 时代财经（凤凰网转载）. [千问将发布个人智能体“千问Go！”，已有测试用户获航班理赔、淘宝价保退款](https://finance.ifeng.com/c/8xBcA1M7JSH). 2026-10-13; early testing, not general availability.

[19] Zhou S, et al. [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html). ICLR 2024.

[20] Debenedetti E, et al. [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html). NeurIPS 2024.

[21] Standing Committee of the National People’s Congress. 全国人大常委会. [中华人民共和国个人信息保护法](https://www.miit.gov.cn/zwgk/zcwj/flfg/art/2022/art_04a0f1fb5df244e39688fd5372623a8d.html). Adopted 2021-08-20; published on the MIIT site.

[22] djangonavarro220. [Agentic Life OS](https://github.com/djangonavarro220/agentic-life-os). Public project showing use of the term, not a platform capability or industry standard.

[23] Tencent Holdings Limited. [Publication of Pricing Supplements under the Global Medium Term Note Programme](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1022/2026102200202.pdf). Pricing supplements dated 2026-10-13; published 2026-10-22. First USD supplement, printed pp. 83, 86, 90–94, 98–99 (PDF pp. 98, 101, 105–109, 113–114). Repeated supplements are treated as one source.

[24] Tencent Holdings Limited. [Announcement of Results for the Three and Nine Months Ended 30 September 2026](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1118/2026111800448.pdf). 2026-11-18, pp. 3–4.

---

## About the Author

Quinn (秋鲸) studies generative AI commercial ecosystems, GEO engineering, enterprise knowledge engineering, personal agents, Agentic Commerce, and intelligent brand growth. His research examines the transition from content understanding and commercial decisions to service execution, and the engineering adaptation of enterprises to agent ecosystems.

**Original research statement:** ECT, the decision-entry measures, the group collaboration reference model, the public WeChat AEO framework, and experimental designs are exploratory contributions to personal-agent ecosystem research. These are study-specific syntheses rather than claims to invent general multi-agent coordination. Their mechanisms, weights, and scenarios require reproducible testing and real-world validation. They do not represent official views of WeChat, Tencent, or any other platform.

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.
