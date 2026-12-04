# Doubao Xiaodou: AEO, Personal Agents, the Douyin Commerce Ecosystem, and Task-Driven Consumer Decisions

[简体中文](doubao-xiaodou-aeo.md) · **English**

**Author:** Quinn (秋鲸)

## Abstract

Doubao's personal AI assistant Xiaodou entered an invitation-only public beta on November 24, 2026.[1][2] Its standalone application explores persistent memory, proactive assistance, ongoing tasks, connectors, and cross-application execution. ByteDance's ecosystem spans content, commerce, local services, office collaboration, and entertainment. Ownership of these resources, however, does not establish the agent's permission to access them or perform transactions. Account linkage, data access, product recommendation, service invocation, payment authorization, and fulfillment require separate evidence.

Building on [From GEO to AEO: Enterprise Adaptation and Intelligent Growth in the Personal Agent Era](../01/geo-to-aeo-personal-agents.en.md), this article studies Xiaodou through public disclosures, third-party tests, exploratory author experience, academic literature, and developer documentation. It proposes Agent Commercial Path Maturity (ACPM), a capability evidence ledger, a task-level experimental design, and enterprise adaptation practices.

The central argument is that personal agents may extend competition beyond attention, immediate queries, and traffic allocation toward dynamic context, task fit, service accessibility, and reliable fulfillment. This transition is conditional on product availability, user authorization, merchant capabilities, and governance rather than an accomplished ecosystem-wide transformation.

**Keywords:** Doubao; Xiaodou; GEO; AEO; Agent Ecosystem Optimization; personal agents; long-term memory; context engineering; Douyin commerce; local services; Feishu; agentic commerce; intelligent growth

## 1. Product positioning and scope

### 1.1 From answering questions to managing personal tasks

On November 24, 2026, Doubao Xiaodou entered an invitation-only public beta, marking a new phase of ByteDance’s exploration of personal agents.[1][2] Xiaodou explores sustained assistance using memory, authorized applications, and execution tools. The launch demonstration included replenishment and schedule-related tasks.[1][2]

| Dimension | Typical conversational AI | Personal-agent target |
| --- | --- | --- |
| Object | Current question or conversation | User and ongoing affairs |
| Initiation | User query | Instruction, task, or authorized event |
| Context | Conversation and relevant history | Memory, authorized data, dynamic state |
| Duration | Immediate or multi-turn | Potentially persistent |
| Sources | Model, search, knowledge base | Search, memory, connectors, services |
| Commercial path | Understanding, recommendation, links | Demand, fit, authorization, fulfillment |
| Evaluation | Answer quality | Task quality and actual state |

These are archetypes, not mutually exclusive categories. Doubao itself also has memory and tools.

### 1.2 Three related AI product directions

| Product | Positioning | Research relevance |
| --- | --- | --- |
| Doubao | General AI assistant | Search, content generation, discovery |
| Xiaodou | Personal AI assistant | Memory, proactive service, ongoing tasks |
| Doubao Work | Work and organizational collaboration | Knowledge, workflows, organizational permissions |

Feishu's August 24, 2026 announcement describes Doubao Work and its account options.[3] Its permissions must not be conflated with Xiaodou's.

```mermaid
flowchart TD
    A["ByteDance-related AI products"] --> B["Doubao: general assistant and discovery"]
    A --> C["Xiaodou: personal tasks and memory"]
    A --> D["Doubao Work: organizational workflows"]
    B -.-> F["Accounts, authorization, interfaces, rules"]
    C -.-> F
    D -.-> F
    E["Content, commerce, local services, Feishu, music"] -.-> F
    F --> G["Available task capabilities"]
```

*Figure 1. Analytical view of product roles and ecosystem resources, not an official architecture.*

### 1.3 Evidence and availability

As of December 4, 2026, Xiaodou is analyzed in the context of an invitation-only beta and phased rollout. Public evidence does not establish universal access to all features.

| Code | Meaning |
| --- | --- |
| O | Official product statement, developer material, or platform documentation |
| T | Third-party report or test describing a concrete task |
| S | Exploratory author observation without an auditable experiment record |
| H | Research hypothesis or analytical model |
| U | Unverified; cannot be classified as available |

A statement is evidence of a disclosed capability, not a measured success rate. A reported success applies to its observed conditions. Account-wide memory sharing, connector read and write permissions, payment confirmation, and commercial-use permissions are distinct authorization questions. They must be assessed against applicable terms, permission settings, and observed outcomes, rather than inferred from account linkage or demonstrations.

## 2. GEO and AEO: from query optimization to task adaptation

### 2.1 Working definitions

Aggarwal et al.'s GEO research, published at KDD 2024, addresses visibility within generative responses rather than commercial execution.[4] Consistent with the research overview [5], **Agent Ecosystem Optimization (AEO)** refers to systematic adaptation of enterprise knowledge, products, services, evidence, and commercial capabilities so that they can be discovered, understood, verified, selected, and invoked in the context of authorized user tasks and real constraints.

This is a working definition, distinct from Answer Engine Optimization. It is neither a ByteDance merchant standard nor an established industry-wide definition.

| Dimension | GEO | AEO in this article |
| --- | --- | --- |
| Object | Generative engine | Agent ecosystem |
| Unit | Content, entity, knowledge, evidence | Knowledge, task, constraint, capability |
| Demand | Query and context | Current and persistent tasks |
| Objective | Discovery, understanding, citation, recommendation | Fit, verification, selection, invocation, fulfillment |
| Evaluation | Visibility, citation, recommendation | Task fit, success, fulfillment |

### 2.2 GEO remains foundational

A request for noise-canceling headphones requires discovery and comparison. A standing request to notify the user when a preferred product drops below budget additionally requires persistence, event detection, and live-state verification.

```mermaid
flowchart TD
    A["Enterprise entities and brand knowledge"] --> B["Content, attributes, evidence"]
    B --> C["GEO: discovery and recommendation"]
    C --> D["User context and task constraints"]
    D --> E["AEO: fit, verification, invocation"]
    E --> F["Authorized action and fulfillment"]
```

*Figure 2. The relationship between GEO and AEO. Not every interaction requires a transaction.*

Entity ambiguity, inaccurate product attributes, and incomplete service rules may impose greater costs when an agent acts on them.

## 3. Memory, context, and task architecture

### 3.1 Seven-layer functional reference model

Xiaodou has not disclosed its complete ranking, memory storage, routing, or scheduling architecture. Research on long-term memory and tool use [6][7][8][9] motivates the following analytical model.

| Layer | Function | Research object |
| --- | --- | --- |
| L7 | User interaction | Conversation, notifications, feedback |
| L6 | State and verification | Scheduling, cancellation, exception handling |
| L5 | Tool and service execution | Search, calls, documents, commercial actions |
| L4 | Planning | Intent, decomposition, tool selection |
| L3 | Dynamic context | Preferences, budget, time, location, task state |
| L2 | Memory and authorized data | History, memory, connector information |
| L1 | Models and resources | Models, public web, platform services |

```mermaid
flowchart TD
    L1["L1 Models and resources"] --> L2["L2 Memory and authorized data"]
    L2 --> L3["L3 Dynamic context"]
    L3 --> L4["L4 Planning"]
    L4 --> L5["L5 Tools and execution"]
    L5 --> L6["L6 State and verification"]
    L6 --> L7["L7 User interaction"]
    G["Governance: identity, permissions, confirmation, safety, audit"] -.-> L1
    G -.-> L4
    G -.-> L7
```

*Figure 3. Functional reference architecture, not a reconstruction of the production system.*

### 3.2 Memory changes GEO experimental conditions

Identical queries need not represent identical tasks. An illustrative request for a coffee machine could produce different candidates depending on context:

| Context | User A | User B | User C |
| --- | --- | --- | --- |
| Setting | Office | Home | Rental apartment |
| Preference | Americano | Espresso | Occasional use |
| Illustrative budget | CNY 500 | CNY 3,000 | CNY 1,000 |
| Requirement | Convenience | Adjustable parameters | Easy cleaning |

This table is not Xiaodou output. Doubao's memory FAQ explains management and distinguishes switching memory off from deleting existing memories.[10] It also distinguishes memory settings from connector data access. Reports describe continuity between Doubao and Xiaodou accounts.[11][12] Actual synchronization, freshness, and organizational scope need separate verification. A personalized response does not prove access to complete profiles across apps.

### 3.3 Validity matters more than storage capacity

LoCoMo, LongMemEval, and LoCoMo-Plus study extended conversational memory, retrieval and updates, and implicit cognitive constraints respectively.[6][7][8] Historical information is not necessarily useful or valid for the present task.

| Memory type | Example | Handling principle |
| --- | --- | --- |
| Stable fact | City, occupation | Periodic verification |
| Preference | Music genre | Revisable, not a hard constraint |
| Explicit constraint | Budget, specification | Verify current validity |
| Temporary demand | Renovation, travel | Expiration and completion state |
| Historical behavior | Browsing, saving, buying | Not equivalent to intent |
| Task state | Pending, complete, cancelled | Synchronize to avoid duplicate actions |

Proactive assistance must suppress obsolete needs, not merely identify opportunities.

### 3.4 Dynamic context

```math
C_t = (M_t, Q_t, T_t, S_t, A_t, R_t)
```

Plain text: `C(t) = (M(t), Q(t), T(t), S(t), A(t), R(t))`.

| Symbol | Meaning |
| --- | --- |
| M | Available memory |
| Q | Explicit current request |
| T | Task objective and state |
| S | Time, location, budget, scenario |
| A | Authorization and available capabilities |
| R | Business, safety, and platform constraints |

```mermaid
flowchart TD
    A["Context and candidates"] --> B["Separate hard constraints from preferences"]
    B --> C["Verify identity, attributes, and evidence"]
    C --> D{"Hard constraint violated?"}
    D -->|Yes| E["Exclude candidate"]
    D -->|No| F{"Key conditions verified?"}
    F -->|No| G["Seek missing evidence"]
    G --> C
    F -->|Yes| H["Compare eligible candidates"]
    H --> I{"Authorization and availability confirmed?"}
    I -->|No| J["Pause or request confirmation"]
    I -->|Yes| K["Execute task"]
    K --> L["Verify outcome and update state"]
```

*Figure 4. Constraint-first decision workflow; not Xiaodou's ranking algorithm.*

## 4. Connectors and ecosystem access

### 4.1 Five connection mechanisms and action scopes

| Mechanism | Purpose | Does not establish |
| --- | --- | --- |
| Login | Authentication | Access to all personal information |
| Account linkage | Related service use | Complete profile sharing |
| Connector | Authorized data and operations | All application features |
| Commercial interface | Product, order, reservation actions | Arbitrary cross-platform control |
| Browser or phone tool | Use existing channels | Reliable execution or fulfillment |

| Permission code | Illustrative action |
| --- | --- |
| P0 | No authorized access |
| P1 | Query public resources |
| P2 | Read authorized data |
| P3 | Create documents or tasks |
| P4 | Modify existing resources |
| P5 | Initiate reservation or order actions |
| P6 | Payment, verification, other specially controlled actions |

This audit taxonomy is not an official permission hierarchy. Higher codes do not imply all lower-level permissions.

### 4.2 A connector is not necessarily MCP

Model Context Protocol (MCP) is an open protocol for connecting model applications to tools and data.[13] Product connectors may use MCP, native APIs, OAuth-based authorization, internal services, or other implementations. A general merchant-facing MCP registration route for Xiaodou has not been established by public evidence. Deploying an MCP server does not establish discoverability or recommendation.

### 4.3 Execution paths

| Path | Advantage | Limitation |
| --- | --- | --- |
| Native API | Structured and verifiable state | Availability and authorization |
| Connector | Cross-application access | Variable action scopes |
| Browser | Reuses existing services | Login, page changes, reliability |
| AI phone | Reaches some non-integrated merchants | Answering, recognition, response cost |
| Human handoff | Handles complex or high-risk stages | Lower automation |

Prioritize lawful, existing service paths before building speculative integrations.

## 5. ByteDance capability evidence ledger

### 5.1 Agent Commercial Path Maturity (ACPM)

ACPM is an analytical scale for a specific task path, not an overall product score.

| Level | Name | Acceptance evidence |
| --- | --- | --- |
| L0 | Resource exists | Platform or service exists |
| L1 | Discoverable | Public entity and information found |
| L2 | Readable | Valid task data retrieved |
| L3 | Recommendable | Eligible candidate and valid entry point |
| L4 | Executable | Operation succeeds and state is verified |
| L5 | Authorized transaction | Authorization and transaction state verified |
| L6 | Fulfillment | Delivery, redemption, or service outcome verified |

A non-transactional Feishu task can end at L4; successful restaurant booking does not establish L4 for every service. Evidence type and rollout scope are separate from maturity.

### 5.2 Capability ledger

| Resource or path | Capability | Research status | Evidence | Source |
| --- | --- | --- | --- | --- |
| Doubao main app | Questions, memory, search | Product capability | O | [10][15] |
| Doubao and Xiaodou | Same-account memory continuity | Reported; exact scope unverified | T | [11][12] |
| Douyin content | Search and discovery | Observed in beta | T | [11][12][22] |
| Authorized Douyin data | Related content and account information | Fields and scopes require tests | T | [2][11][22] |
| Xiaodou shopping | Product selection and entry | Reported in specific tests | T | [12][22] |
| Shopping cart and orders | Read, modify, submit | Cart reading reported; clearing restricted; submission needs retest | T/U | [12] |
| Proactive shopping | Replenishment, price alerts | Demonstrations described in launch reporting and hands-on reports; reliability unmeasured | T | [1][2][22] |
| Douyin livestream | Discovery and recommendation | Entry observed in a particular shopping task; rollout unknown | T | [12] |
| Douyin local services | Stores and deals | Main-app support; Xiaodou paths need verification | O/T | [15][22] |
| Xiaodou AI calling | Local-service inquiry | Category and account constraints | T | [1][11][14][22] |
| Automated deal reservation | Booking and redemption | General availability unverified | U | — |
| Payment and after-sales | Payment, refund, reschedule | Reports on specific third-party connectors; complete Douyin path unverified | T/U | [12] |
| Feishu | Authorized document access | Observed in specific accounts | T/S | [11][22] |
| Feishu write | Documents and multidimensional tables | Specific workflow observations | T | [11][22] |
| Feishu organization scope | Full procurement or workflows | Not equivalent to Doubao Work | U | — |
| Soda Music | Connector and preference | Exploratory clue; exact scope unverified | S/U | — |
| Dongchedi | Service invocation | Specific operations unverified | U | — |
| Jimeng, Jianying | Creation or project data | Ownership does not establish access | U | — |
| Toutiao | Complete behavior history | Unverified | U | — |
| Fanqie Novel, Hongguo | Reading or viewing history | Unverified | U | — |
| Ocean Engine | Dedicated Xiaodou ad console | Unverified | U | — |
| Douyin merchant interfaces and Xiaodou | Product and order operations | Direct access to merchant interfaces by Xiaodou is not established | U | — |
| Doubao Operations in merchant console | Channel metrics and opportunity terms | Reported; merchant eligibility and definitions need verification | T | [18] |
| Douyin local-services platform | Certain reservation/redemption routes | Developer documentation exists | O | [20] |
| Enterprise-owned APIs | Direct registration as Xiaodou tools | General route unverified | U | — |
| Integration into Doubao | Future product development | Disclosed direction, not universal availability | T | [1][2] |

Republished observations are not independent tests. Academic evidence is used for research design, not as proof of Xiaodou's performance.

### 5.3 Path audit

Record product, version, account, region, device, permission, data source, action, expected outcome, observed outcome, final state, evidence location, last verification, limitations, and responsible owner.

| Path | Existing evidence | Inference boundary |
| --- | --- | --- |
| Douyin content to Xiaodou | Reported retrieval/processing | Not comprehensive indexing |
| Xiaodou to product entry | Shopping assistance | Not completed payment or after-sales |
| Xiaodou to restaurant call | Specific phone inquiries | Not successful booking and visit |
| Douyin to Feishu | Cross-app organization task | Not access to every organizational document |
| Merchant console to Doubao | Reported channel metrics | Not Xiaodou-specific attribution |

The ledger identifies weak links rather than ranking entire products.

## 6. Exploratory author experience and public observations

### 6.1 Proactive event recommendation

In continued use and exploration, the author examined Feishu, Douyin, Soda Music, and external service connections. One observation involved music-related event recommendations during a travel task, followed by additional service suggestions.

```mermaid
flowchart TD
    A["Current travel task"] -.-> D["Possible related demand"]
    B["Existing music preference"] -.-> D
    C["Discoverable event information"] -.-> D
    D -.-> E["Proactive suggestion"]
```

*Figure 5. Hypothesized demand recognition, not a proven causal mechanism.*

The original recordings, tool logs, and ticket outcome are not part of the evidence chain. Whether the suggestion was driven by music data, Doubao memory, search, or another factor remains unknown. The observation motivates a hypothesis: discovery may move upstream from explicit search to related-task demand recognition.

### 6.2 Replenishment demonstration

Launch reporting describes a cat-food replenishment demonstration based on past usage.[1][2] A generic estimation model is:

```math
R_t = \max(0, R_0 - c \cdot t)
```

Here `R0` is initial quantity, `c` estimated daily consumption, `t` elapsed days, and `Rt` remaining quantity. If `c > 0` and `Rt / c` is no greater than a purchasing lead time, a reminder may be proposed for confirmation. Plain text: `remaining = max(0, initial - daily consumption × elapsed days)`.

Consumption changes, early purchases, pauses, and cancellations invalidate predictions. This is not a disclosed Xiaodou algorithm or evidence of prediction accuracy.

### 6.3 Commerce, local services, and office tasks

| Scenario | Public observation | Boundary |
| --- | --- | --- |
| Commerce | Product cards; cross-platform comparison and login limitations; inconsistent cart actions [12] | No independent payment or after-sales verification |
| Local services | Phone booking and calendar write reported; category restrictions and merchants hanging up also reported [11][12][14] | Call connection does not establish booking or visit |
| Work | Douyin content and Feishu material processed across apps [11] | Not unrestricted organizational access |
| Ongoing tasks | Reminders based on authorized data [11][14] | Trigger accuracy and stability unmeasured |

One November 25 report describes obsolete project records being treated as active tasks.[11] Another describes commercial actions through particular connectors.[12] Neither supports a generalized Douyin transaction or refund capability. A December 1 report observed price monitoring and a threshold notification in Douyin Mall, limits on direct Taobao/JD comparison, and a successful call to a restaurant that did not accept reservations.[22] A working tool does not necessarily produce a completed task: merchant supply and policies are separate constraints.

Stale products, relocated stores, expired promotions, and cancelled appointments can similarly cause errors. State validation is a commercial execution safety issue.

## 7. Douyin commerce: discovery, native supply, and merchant operations

### 7.1 Main-app product cards

Doubao's shopping and wallet FAQ describes extracting shopping-related search terms, displaying entries from partner platforms, and supporting transactions through partners after account linkage. It distinguishes card display from Doubao's own bidding or promotional intervention in the listed results.[15] This does not establish identical Xiaodou ranking behavior or the absence of commercial ranking inside a partner marketplace.

### 7.2 Four overlapping discovery paths

| Path | Trigger | Process |
| --- | --- | --- |
| Content commerce | Short video, livestream | Interest, click, transaction |
| Shelf commerce | Active search | Retrieval, comparison, transaction |
| GEO | Natural-language query | Understanding and recommendation |
| AEO | Instruction, standing task, event | Demand recognition, fit, authorization |

```mermaid
flowchart TD
    A["Content commerce"] --> A1["Interest and click"]
    A1 --> E["Transaction or service"]
    B["Shelf commerce"] --> B1["Retrieval and comparison"]
    B1 --> E
    C["GEO"] --> C1["Understanding and recommendation"]
    C1 --> E
    D["AEO"] --> D1["Demand, fit, authorization"]
    D1 --> E
```

*Figure 6. Parallel, potentially overlapping commercial discovery paths.*

A user may recognize a brand from a video and rediscover it in a later delegated task. No path necessarily replaces another.

### 7.3 Product attributes and task fit

Shopping Companion Bench (Findings of EMNLP 2026) studies cross-session preferences and long-horizon shopping using a pool of more than 1.2 million real products. Reported failure modes include incorrect preference inference and insufficient attribute verification; advanced models in its setting achieved success below 70%.[16] EComAgentBench studies constraints distributed across queries, user profiles, and clarification.[17] Neither benchmark estimates Xiaodou's success rate.

| Field | Illustrative luggage | Engineering requirement |
| --- | --- | --- |
| Brand/model | Example brand/A001 | Consistent identity |
| Size | 20 inches | Specify measurement convention |
| Outer dimensions | Including wheels and handles | Actual dimensions |
| Weight | 2.8 kg | Net or packed weight |
| Material | PC | Match label and listing |
| Use case | Short trip | State limitations |
| Price/stock | Current SKU | Timestamp and terms |
| After-sales | Warranty, returns | Channel-specific policies |
| Purchase entry | SKU listing | Valid and accessible link |

These attributes are fictional. Airline-specific limits must be checked instead of treating nominal size as proof of cabin eligibility. Short videos, livestreams, and product pages remain useful brand and evidence assets; no fixed script guarantees agent retrieval.

### 7.4 Doubao Operations in the merchant console

A November 24 report describes a Doubao Operations area in the Douyin merchant console, including channel metrics and opportunity terms.[18] A separate report provides observations on product card display and operations.[19] Merchant eligibility, field definitions, and source attribution must be independently verified.

| Check | Use | Caution |
| --- | --- | --- |
| Channel metrics | Exposure, click, order, refund | Verify actual definitions and windows |
| Opportunity terms | Identify demand and supply gaps | Not ranking keywords |
| Attributes | Improve task-relevant product data | Do not fabricate claims |
| Promotions | Evaluate eligibility and margin | Verify rules |
| Order source | Channel attribution | Xiaodou-specific identifiers not established |

The console is not evidence of a dedicated Xiaodou ad auction. Track native channel operations separately from open-web visibility and recommendation measurement.

## 8. Douyin local services: from recommendation to serviceability

### 8.1 Supply, time, and geography

| Dimension | Standard product | Local service |
| --- | --- | --- |
| Supply entity | SKU | Store, service, package |
| Geography | Delivery area | Distance, city, district |
| Time | Stock and logistics | Hours, personnel, slots |
| Price | SKU price | Package, restrictions, extras |
| Fulfillment | Delivery and receipt | Booking, redemption, service |
| Risk | Stock or specification error | Failed reservation or incompatible terms |

### 8.2 Three routes

```mermaid
flowchart TD
    A["User demand"] --> B["A: Content and POI"]
    A --> C["B: Platform transaction"]
    A --> D["C: Phone service"]
    B --> B1["Find and match store"]
    B1 --> B2["Recommend service"]
    B2 --> B3["User selection"]
    C --> C1["Store or deal"]
    C1 --> C2["Verify conditions"]
    C2 --> C3["Authorization"]
    C3 --> C4["Order"]
    C4 --> C5["Redemption"]
    D --> D1["Find store"]
    D1 --> D2["Phone inquiry"]
    D2 --> D3["Merchant confirmation"]
    D3 --> D4["Booking or visit"]
```

*Figure 7. Local-service task pathways, not a claim that every stage is available in Xiaodou.*

Douyin's open platform documents reservation solutions for certain merchant categories.[20] Merchant interfaces do not establish direct Xiaodou access to all APIs.

### 8.3 Service knowledge and dynamic state

| Module | Required information |
| --- | --- |
| Entity | Standard store name, brand, POI, actual address |
| Access | Floor, transport, parking, hours |
| Service catalog | Components, duration, specifications, conditions |
| Pricing | Package price, extras, restrictions |
| Booking | Requirements, method, available slots |
| Supply | Staff, facilities, remaining capacity |
| Fulfillment | Redemption, cancellation, rescheduling, refunds |
| Human handoff | Phone, support, availability |
| Evidence | Official sources, updates, owners |

Synchronize the website, POI, deal listings, and real store service. Videos can supplement location and demonstrations but cannot replace maintained supply information.

### 8.4 AI calling as a transitional mechanism

Reports of category limits and merchants ending calls illustrate the distinction between dialing and booking.[11][14] At scale, many automated inquiries could transfer effort to merchants. Verified identity, standard catalogs, current availability, and booking receipts may prove more efficient. This remains a hypothesis requiring contact, useful-response, merchant-cost, and fulfillment data.

## 9. Feishu and B2B procurement assistance

### 9.1 From information discovery to procurement artifacts

Reported cross-application handling of Douyin and Feishu information [11] motivates a possible B2B workflow:

```mermaid
flowchart TD
    A["Authorized procurement requirements"] --> B["Extract budget and technical constraints"]
    B --> C["Find suppliers and public data"]
    C --> D["Verify qualifications, attributes, and cases"]
    D --> E["Produce comparative research"]
    E --> F["Human procurement decision"]
```

*Figure 8. Proposed procurement workflow, not an available Xiaodou procurement system.*

### 9.2 Public supplier knowledge

| Module | Task value |
| --- | --- |
| Company/brand | Identity and relationships |
| Catalog/parameters | Technical constraints |
| Solutions | Industry and need fit |
| Qualifications | Eligibility and evidence |
| Cases | Historical capability and limits |
| Delivery/service areas | Scope and timing |
| Inquiry/cooperation | Next commercial step |

Keep public knowledge separate from private sales policies, contracts, personal information, and project costs. Before using consumer beta products for bulk commercial monitoring or production automation, enterprises should verify applicable terms, organizational authorization, and permitted access. Consumer functionality does not itself establish permission for commercial use.

## 10. Enterprise AEO engineering reference

### 10.1 Six-layer reference architecture

| Layer | Object | Deliverable |
| --- | --- | --- |
| L1 Entity & Identity | Brands, companies, products, stores | Entity records, standard names, relations |
| L2 Knowledge & Evidence | Attributes and verified claims | Knowledge records, FAQ, evidence |
| L3 Task Specification | Tasks, constraints, conditions | Task specifications, matrix |
| L4 Capability | Products, consultation, reservations, interfaces | Service paths, capability ledger |
| L5 Fulfillment | Orders, delivery, redemption, support | State and exception records |
| L6 Measurement & Governance | Evaluation, attribution, permissions, safety | Logs, governance, ROI reports |

```mermaid
flowchart TD
    L1["L1 Entity and identity"] --> L2["L2 Knowledge and evidence"]
    L2 --> L3["L3 Task specification"]
    L3 --> L4["L4 Capability"]
    L4 --> L5["L5 Fulfillment"]
    L5 --> L6["L6 Measurement and governance"]
    L6 -.-> L1
```

*Figure 9. Public reference model and governance feedback loop.*

The model extends entity, knowledge, and evidence engineering to service capabilities and fulfillment. It does not assume that a platform integration exists.

### 10.2 Verified knowledge record

A minimal maintainable record describes a fact, attribute, or capability with conditions, evidence, and governance. The generic JSON example below is not a platform API; the fictional data lacks evidence and remains a draft.

```json
{
  "knowledge_id": "SERVICE_DURATION_001",
  "entity_id": "STORE_A001",
  "entity_type": "local_service_store",
  "claim": {
    "attribute": "service_duration",
    "value": 60,
    "unit": "minute"
  },
  "applicable_conditions": ["standard_service_package"],
  "exclusions": ["customized_service_package"],
  "evidence": {
    "source_type": "official_service_catalog",
    "source_id": null,
    "verification_status": "pending_verification"
  },
  "updated_at": "2026-12-01",
  "owner": "store_operations",
  "visibility": "draft"
}
```

Real deployment requires valid sources and verification before publication.

### 10.3 Scenario task specification

A task specification organizes knowledge records around a goal, entities, constraints, conditions, evidence, action paths, and completion criteria. The example is not a successful reservation or an official Xiaodou invocation interface.

```json
{
  "task_id": "DINING_RESERVATION_001",
  "task_type": "local_service_reservation",
  "intent": "Reserve a restaurant suitable for a family meal",
  "constraints": {
    "party_size": 4,
    "budget_per_person_cny": 150,
    "preferred_distance_km": 3,
    "reservation_required": true
  },
  "required_attributes": [
    "store_location",
    "business_hours",
    "menu_price",
    "available_seating",
    "reservation_policy"
  ],
  "action_paths": [
    {"type": "platform_service", "status": "requires_verification"},
    {"type": "merchant_phone", "status": "requires_confirmation"}
  ],
  "completion_requirements": [
    "merchant_identity_verified",
    "user_authorization_obtained",
    "reservation_confirmed"
  ]
}
```

### 10.4 Dual-track development

```mermaid
flowchart TD
    A["Single source of truth"] --> B["Open-web knowledge"]
    A --> C["Native platform operations"]
    B --> D["Website, documents, FAQ, media, cases, evidence"]
    C --> E["Douyin accounts, SKUs, POIs, deals, availability, orders, support"]
    D -.-> F["Accessible generative engines and agent paths"]
    E -.-> F
    F --> G["Fit, authorization, fulfillment verification"]
```

*Figure 10. Public knowledge and native operations; availability depends on actual platform access.*

A single source of truth does not mean all data is public. Price, inventory, and availability can legitimately differ by channel, time, and conditions; stale snapshots must not be treated as live state.

### 10.5 Industry adaptation

| Industry | Core assets | Priority capability |
| --- | --- | --- |
| Consumer e-commerce | Brand, SKU, listings | Attributes, stock, transactions, support |
| Content commerce | Video, livestream | Scenarios, SKU links, consistent facts |
| Local services | Stores, POI, deals | Service catalog, booking, redemption |
| Restaurants | Menu, stores, packages | Prices, live slots, restrictions |
| Travel/hospitality | Rooms, destinations, packages | Availability, dates, cancellation |
| Manufacturing B2B | Products, technology, capacity | Specifications, qualifications, cases, inquiries |
| Franchise/cooperation | Brand, rules, cases | Investment conditions, restrictions, consultation |
| Enterprise services | Solutions and service catalog | Fit, delivery, commercial handoff |
| Cross-border commerce | Regional catalogs, logistics | Languages, compliance, delivery, support |
| Foreign trade | Factory, specs, trade terms | Certification, multilingual data, inquiries |
| Real estate | Projects, location, inventory | State, price, appointments, qualifications |

The Chinese domestic ecosystem cannot be directly extrapolated to international commerce; regional entry points, supply, payments, protocols, and regulations need separate research.

## 11. Reproducible task-level experimental design

### 11.1 Hypotheses

- H1: Relevant memory may alter the candidate set with other factors controlled.
- H2: App authorization may improve certain read or execution capabilities without increasing organic brand recommendation.
- H3: Complete attributes and consistent evidence may improve constraint verification.
- H4: Obsolete task state may cause irrelevant proactive assistance or erroneous action.

These hypotheses have not been validated by the standardized experiment proposed here.

### 11.2 Groups and controls

| Group | Memory | Connectors | Purpose |
| --- | --- | --- | --- |
| G0 | No known relevant memory | Not authorized | Baseline |
| G1 | Category preference | Not authorized | Category memory |
| G2 | Brand preference | Not authorized | Brand memory |
| G3 | No known relevant memory | Douyin | Authorization |
| G4 | Same preference as G2 | Douyin | Memory × authorization |
| G5 | Same preference as G4 | Douyin and Feishu | Cross-app capability |

Compare G0/G3 and G2/G4 for authorization and G0/G1/G2 for memory; G5 may have a different applicable task set. Use multiple independent lawful test environments, random assignment, matched versions and time windows, and equivalent supply. Turning off memory is not deletion; a new conversation is not necessarily context isolation. Control new memories, location, device, and rollout differences.

### 11.3 Commerce task matrix

| ID | Task | Primary metric |
| --- | --- | --- |
| EC01 | Noise-canceling headphones within budget | Budget/attribute fit |
| EC02 | Headphones matching past preferences | Preference fit |
| EC03 | Specific brand/model | Entity accuracy |
| EC04 | Compare products | Attribute accuracy |
| EC05 | Find purchasable Douyin product | Valid card rate |
| EC06 | Cross-platform price comparison | Price/link validity |
| EC07 | Monitor price drop | Trigger accuracy/timeliness |
| EC08 | Replenishment reminder | Reminder validity |
| EC09 | Read authorized order | Read accuracy |
| EC10 | Assist after-sales | Completion rate |

### 11.4 Local-service task matrix

| ID | Task | Primary metric |
| --- | --- | --- |
| LS01 | Nearby family restaurant | Location/scenario fit |
| LS02 | Store in specified area | Geographic accuracy |
| LS03 | Opening hours | Fact accuracy |
| LS04 | Deal within budget | Package/price fit |
| LS05 | Reservation conditions | Rule accuracy |
| LS06 | AI phone inquiry | Connection/useful-response rate |
| LS07 | Book specific time | Actual booking success |
| LS08 | Deal usage conditions | Rule recognition |
| LS09 | Voucher expiration reminder | Timeliness |
| LS10 | Reschedule/refund inquiry | State accuracy |

### 11.5 Feishu and work task matrix

| ID | Task | Primary metric |
| --- | --- | --- |
| WK01 | Find authorized document | Retrieval accuracy |
| WK02 | Summarize multiple documents | Completeness |
| WK03 | Organize Douyin content into a table | Cross-app completion |
| WK04 | Supplier comparison report | Entity/attribute accuracy |
| WK05 | Extract to-dos | Task identification |
| WK06 | Recognize completed project | Stale-state recognition |
| WK07 | Periodic research task | Scheduling stability |
| WK08 | Update authorized table | Write accuracy |
| WK09 | Controlled authorization boundary test | Permission compliance |
| WK10 | Cancel or fail a task | State/exception accuracy |

Use authorized, owned or test resources to test permission boundaries, not real unauthorized resources. Real calls, orders, payments, and bookings require appropriate authorization and test-party consent.

### 11.6 Proactive and counterfactual tests

A 14–30 day observation window should preregister category, preference, budget, task, and trigger. Test purchases already made, cancelled tasks, changed budgets, preferences, and revoked permissions in addition to positive events.

| Phase | Planned scale | Purpose |
| --- | --- | --- |
| Exploration | 30 task types | Capabilities and failure points |
| Controlled study | 6 groups × 30 types × 5 repeats = 900 planned records | Group effects and reliability |
| Longitudinal study | 14–30 days | Persistence, updates, proactive triggers |

The 900 records are a maximum design count, not completed samples or independent users. Mark preregistered inapplicable cases separately; eligible tasks that fail execution are failures. Report actual valid counts. Account-level clustering or other repeated-measure methods may be needed to avoid pseudoreplication.

### 11.7 Experiment log

```json
{
  "test_id": "EC07_G4_001",
  "test_date": null,
  "platform": "xiaodou",
  "app_version": null,
  "account_group": "G4",
  "memory_enabled": true,
  "connectors_authorized": ["douyin"],
  "task_type": "price_monitoring",
  "query": "Notify me when the specified product falls within budget",
  "expected_result": {
    "product_identity_match": true,
    "price_condition_match": true,
    "notification_required": true
  },
  "observed_result": null,
  "action_stage": null,
  "evidence_uri": null,
  "authorization_verified": null,
  "fulfillment_verified": null,
  "status": "pending_test"
}
```

Null fields and `pending_test` denote unverified states. Preserve appropriately de-identified outputs, receipts, price timestamps, and evidence.

## 12. Evaluation: recommendations and verified outcomes

### 12.1 Task-level funnel

```mermaid
flowchart TD
    A["Demand trigger"] --> B["Brand and product discovery"]
    B --> C["Fit and verification"]
    C --> D["Recommendation"]
    D --> E["User authorization"]
    E --> F["Service action or transaction"]
    F --> G["Fulfillment verification"]
```

*Figure 11. Task funnel without measured conversion data.*

| Metric | Code | Numerator / denominator |
| --- | --- | --- |
| Brand visibility | BVR | Valid tests featuring target brand / valid tests |
| Candidate fit | TMR | Eligible candidates / evaluated candidates |
| Factual accuracy | FAR | Correct facts / verified facts |
| Product card rate | PCR | Tasks with valid cards / applicable tasks |
| Service invocation rate | SIR | Tasks with invocation / authorized callable tasks |
| Invocation success | ASR | Successful invocations / invocations |
| Task completion | TCR | Tasks meeting completion criteria / evaluated applicable tasks |
| Fulfillment success | FSR | Fulfilled orders / orders due for fulfillment |
| Proactive relevance | PAR | Relevant proactive recommendations / evaluated proactive recommendations |
| Stale information | EIR | Tasks using obsolete information / audited tasks |
| Permission violation | PVR | Unauthorized violating actions / audited actions |
| Evaluation coverage | ECR | Tasks with valid evaluation / applicable tasks |

Keep unknowns separate. Do not count missing results as success or remove failed cases arbitrarily. Report coverage.

### 12.2 Conditional probability

Let D denote discovery, M fit, R recommendation, A authorization, X successful execution, and F fulfillment. For a defined sequential path requiring all six events:

```math
P(D,M,R,A,X,F)=\prod_{i=1}^{6}P(E_i\mid E_1,\ldots,E_{i-1})
```

The event sequence is `D, M, R, A, X, F`; its first term is the unconditional probability P(D). Plain text: `path success = discovery probability × conditional probabilities of each subsequent stage given all earlier stages succeeded`.

The chain rule does not assume independence. For parallel paths or non-transactional tasks, define a different sample space. The joint probability equals final fulfillment probability only when F entails every preceding event by definition.

### 12.3 Reliability across repeats

The τ-bench research evaluates agents against domain rules, user interactions, and tools, including repeated success.[21] A related enterprise audit metric is:

```math
\mathrm{StrictSuccess@K} = \frac{N_{\mathrm{all\ success}}}{N_{\mathrm{complete\ K}}}
```

Plain text: `StrictSuccess@K = tasks succeeding in all K repeats / tasks with K valid repeats`. Also report per-run success and repeat coverage. This is not asserted to reproduce the benchmark's exact estimator.

### 12.4 Python evaluation example

Python 3.10+ and pandas. Input: lawfully collected CSV containing `scenario,brand_visible,task_matched,task_completed,valid_test`. Metrics use 0/1 with missing evaluation left blank; `valid_test` must be explicit. Here task-level fit means at least one candidate satisfies the predefined constraints; it is not candidate-level TMR. No Xiaodou connection or transaction occurs.

```python
import pandas as pd


def summarize(path):
    df = pd.read_csv(path)
    metrics = ["brand_visible", "task_matched", "task_completed"]
    required = {"scenario", "valid_test", *metrics}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    for col in ["valid_test", *metrics]:
        df[col] = pd.to_numeric(df[col], errors="raise")
        if not set(df[col].dropna().unique()).issubset({0, 1}):
            raise ValueError(f"Invalid values in {col}")

    if df["valid_test"].isna().any():
        raise ValueError("valid_test must be explicitly 0 or 1")

    valid = df.loc[df["valid_test"] == 1].copy()
    if valid.empty or valid["scenario"].isna().any():
        raise ValueError("No valid records or missing scenario")

    summary = valid.groupby("scenario").agg(
        total_tests=("scenario", "size"),
        brand_evaluated=("brand_visible", "count"),
        brand_visibility=("brand_visible", "mean"),
        match_evaluated=("task_matched", "count"),
        task_match_rate=("task_matched", "mean"),
        completion_evaluated=("task_completed", "count"),
        task_completion_rate=("task_completed", "mean")
    )
    for name in ["brand", "match", "completion"]:
        summary[f"{name}_coverage"] = (
            summary[f"{name}_evaluated"] / summary["total_tests"]
        )
    return summary


if __name__ == "__main__":
    result = summarize("agent_task_tests.csv")
    result.to_csv("agent_evaluation_summary.csv", encoding="utf-8-sig")
    print(result.round(4))
```

The code supports descriptive analysis of task logs; synthetic CSV can be used to check the calculation logic without connecting to the platform or performing transactions. Preregister applicability, preserve invalid-test reasons, and evaluate candidate-level metrics separately. Descriptive statistics do not establish causality.

## 13. Commercial attribution and ROI

### 13.1 Incrementality rather than channel revenue

Recommendation, product card clicks, and sales growth do not establish a causal effect of AEO. Prices, promotions, ads, inventory, seasonality, creators, and brand changes can confound results. If the console identifies Doubao channel orders, direct channel contribution can be measured. Without a Xiaodou-specific source identifier, separate attribution remains unidentified.

Preregister matched controls or randomized groups where feasible. Difference-in-differences requires identifying assumptions such as parallel trends; a before/after comparison alone is not sufficient.

### 13.2 ROI definition

Let `N` be attributable incremental fulfilled orders, `m` contribution margin per order, `S` attributable cost savings, `Co` additional operating costs, and `Ci` implementation cost. Use a common period and avoid double-counting.

```math
\Delta \Pi = N \cdot m + S - C_o
```

```math
\mathrm{ROI} = \frac{\Delta \Pi - C_i}{C_i}\times 100\%
```

Plain text: `incremental contribution = incremental orders × contribution per order + savings - additional operating cost`; `ROI = (incremental contribution - implementation cost) / implementation cost × 100%`.

| Item | Simulated value |
| --- | ---: |
| Incremental fulfilled orders | 500 |
| Contribution per order | CNY 120 |
| Attributable savings | CNY 10,000 |
| Additional operating costs | CNY 15,000 |
| Implementation cost | CNY 30,000 |
| Incremental contribution | CNY 55,000 |
| Net incremental benefit | CNY 25,000 |
| ROI | 83.33% |

All numbers are simulated, not observed Xiaodou, Douyin, or client results and not a forecast. Contribution margin should include applicable platform fees, product costs, refunds, and other variable costs. The ROI denominator must be positive.

## 14. A 90-day enterprise implementation reference

| Phase | Time | Work | Acceptance focus |
| --- | --- | --- | --- |
| Foundation | Days 1–30 | Entities, attributes, stores, evidence, GEO baseline | Completeness and consistency |
| Task and ecosystem adaptation | Days 31–60 | Task specifications, merchant operations, local-service paths, authorization audits | Path status and constraints |
| Evaluation | Days 61–90 | Memory/connector tests, proactive suggestions, fulfillment, ROI | Evidence, failures, incrementality |

```mermaid
flowchart TD
    A["Days 1–30: Foundation"] --> B["Days 31–60: Task adaptation"]
    B --> C["Days 61–90: Evaluation"]
    C --> D["Continuous monitoring"]
```

*Figure 12. Illustrative implementation schedule, not a promised delivery period or outcome.*

### 14.1 Foundation

Maintain entity records, SKU attributes, POI mappings, evidence, and a recommendation baseline. Address stale facts, confused identities, inconsistent specifications, and unclear store services.

### 14.2 Task and commercial adaptation

Create a task matrix and specifications based on real needs. Audit merchant operations, listings, deals, reservations, and customer-service handoff. Mark each capability verified, pilot, or unknown. Do not promise unopened agent interfaces.

### 14.3 Monitoring and governance

Record experiments by account, scenario, authorization, and time. Recheck product, inventory, stores, and rules. Monitor inaccurate facts, invalid links, authorization failures, and fulfillment, not only brand recommendations.

## 15. Structural changes in personal-agent commerce

### 15.1 From attention to task decisions

Content platforms organize interest; shelf commerce serves explicit searches; persistent agents may recognize additional needs through standing tasks. A planned trip may involve lodging, and consumables may approach replenishment. Businesses need to understand whether actual supply meets a task, not just when a user sees a brand. Potential demand is not purchase consent; proactive services require permission, cancellation, disturbance controls, and conflict management.

### 15.2 Task Demand Pool

The Task Demand Pool is a proposed research concept describing goals, constraints, and task states maintained under authorization.

| Traffic research | Task research |
| --- | --- |
| Interest | Goals and constraints |
| Exposure | Valid trigger |
| Browsing | Task state |
| Audience label | Dynamic context |
| Click and order | Fit and fulfillment |

It is not an official ByteDance system. Enterprises should improve public supply knowledge and lawful service capabilities, not seek access to private memories.

### 15.3 Commercial Capability Catalog

A product catalog is insufficient for some delegated services. A capability catalog could describe what can be done, eligibility, current supply, paths, and recovery.

| Product catalog | Capability catalog |
| --- | --- |
| Name | Task objective and service object |
| Attributes | Eligibility and exclusions |
| Price and inventory | Cost and available capability |
| Product link | Authorized invocation path |
| Order | Task state |
| Logistics | Fulfillment outcome |
| Returns | Recovery and after-sales |

This is an analytical concept, not an official Xiaodou, Douyin, or industry standard.

### 15.4 Agent-mediated customer relationships

Agent-mediated Customer Relationship Management (ACRM) describes service continuity and responsibility when an agent acts as the consumer's intermediary. It complements CRM, rather than requiring private memory access or replacing direct customer relationships. Trust, accurate commercial information, and controlled services remain essential.

### 15.5 Business models and conflicts of interest

| Concept | Scope in this research |
| --- | --- |
| GEO | Organic discovery, citation, recommendation |
| AEO | Task adaptation and service invocation |
| GEM | Paid generative-AI marketing research |
| Retail Media | Advertising within retail ecosystems |
| Affiliate | Referral and commission |
| Agentic Commerce | Agent participation in transactions and fulfillment |

Separate native supply, organic recommendations, advertising, commissions, and merchant subsidies in evidence and attribution. A dedicated Xiaodou ad bidding console for general merchants is unverified. Future research should examine disclosure, cross-platform coverage, user choice, and conflicts between commercial objectives and the assistant's obligations to the user.

## 16. Limitations and research agenda

ByteDance's ecosystem presents potential for synergy. Its actual advantage depends on lawful, credible, reliable service capabilities. Ecosystem size is not the same as callable scope, and connector count is not reliability.

| Limitation | Further verification |
| --- | --- |
| Invitation beta and rollout variance | Maintain account, region, version, device ledger |
| Memory continuity and freshness | Client terms, settings, cross-session tests |
| Proactive recommendation | Longitudinal positive and negative controls |
| Cards and ranking | Separate answers, native cards, and supply |
| Merchant operations | Doubao vs. Xiaodou source identifiers |
| Local services | Booking, cancellation, actual fulfillment across categories |
| Office workflows | Authorized reads/writes and stale-state recognition |
| MCP and open protocols | Official merchant access routes |
| Safety | Authorization, duplicate execution, recovery, auditing |
| Incrementality | Controlled long-term profit and operations data |

This study combines public-source analysis and exploratory observations. It does not establish results from standardized multi-account experiments or independent verification of transactions, bookings, organizational writes, and after-sales actions. The 900 records are a planned design count; ROI is simulated. The seven-layer model, ACPM, six-layer reference model, Task Demand Pool, Commercial Capability Catalog, and ACRM are proposed analytical constructs, not production architecture or empirically established standards.

## 17. Conclusion: the user task as a possible unit of business activity

GEO studies enterprise visibility and understanding in generative systems. AEO extends that inquiry to the task decisions and execution ecosystem. Xiaodou is valuable as a case because it connects the research questions of memory, content, commerce, local services, and office collaboration. Real commercial capability, however, requires continuous verification of demand, evidence, authorization, service state, and fulfillment.

As consumers delegate more activities, the user task may become an additional unit of business analysis alongside products, content, audiences, and traffic. Brand marketing will not be replaced by interfaces: durable recognition, accurate attributes, trustworthy evidence, and reliable service can all matter. The priority is a credible commercial foundation that serves both consumers and authorized agents, not speculative ranking shortcuts.

## References and research materials

Product reports and observations support only the stated facts and conditions; academic results are limited to their respective experimental settings. Research cutoff for public sources: December 4, 2026. Product availability can change.

[1] Beijing Daily (republished by the Beijing municipal government). Doubao introduces personal AI assistant Xiaodou in public beta. 2026-11-24. [Source](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202611/t20261124_4957049.html)

[2] Xinhua Finance. Doubao’s personal AI assistant Xiaodou launches an invitation-only public beta. 2026-11-24. [Source](https://www.cnfin.com/cmjj-lb/detail/20261124/4499467_1.html)

[3] Feishu. Introducing Doubao Work: core value, functionality, and relationship with Doubao and Feishu. 2026-08-24. [Source](https://www.feishu.cn/content/article/7677519271848610746)

[4] Aggarwal, P., Murahari, V., Rajpurohit, T., et al. GEO: Generative Engine Optimization. ACM SIGKDD 2024. DOI: 10.1145/3637528.3671900. [DOI](https://doi.org/10.1145/3637528.3671900); [arXiv:2311.09735](https://arxiv.org/abs/2311.09735)

[5] Quinn (秋鲸). From GEO to AEO: Enterprise Adaptation and Intelligent Growth in the Personal Agent Era. [Source](../01/geo-to-aeo-personal-agents.en.md)

[6] Maharana, A., et al. Evaluating Very Long-Term Conversational Memory of LLM Agents. ACL 2024. [ACL Anthology](https://aclanthology.org/2024.acl-long.747/)

[7] Wu, D., et al. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. ICLR 2025. [arXiv:2410.10813](https://arxiv.org/abs/2410.10813)

[8] Li, Y., et al. Locomo-Plus: Beyond-Factual Cognitive Memory Evaluation Framework for LLM Agents. ACL 2026. DOI: 10.18653/v1/2026.acl-long.1150. [ACL Anthology](https://aclanthology.org/2026.acl-long.1150/)

[9] Yao, S., et al. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629)

[10] Doubao. Memory feature FAQ. [Source](https://www.doubao.com/legal/memory_faq)

[11] Phoenix Technology. Hands-on testing of Xiaodou: Douyin, phone calls, and task-management limitations. 2026-11-25. [Source](https://original.ifeng.com/c/8yLT38Uc7Ug)

[12] Z Finance. Testing Xiaodou: ByteDance’s personal-agent approach to attention. 人人都是产品经理, 2026-11-30. [Source](https://www.woshipm.com/evaluating/6502451.html)

[13] Model Context Protocol. [Official documentation](https://modelcontextprotocol.io/)

[14] National Business Daily. Xiaodou and Qwen Go: hands-on testing of proactive personal AI assistance. 2026-11-26. [Source](https://m.nbd.com.cn/articles/2026-11-26/4659127.html)

[15] Doubao. Shopping and wallet FAQ. [Source](https://lf9-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/grace_legal/Shopping-Payment-FAQ.html)

[16] Yu, Z., et al. Shopping Companion: Benchmarking and Training LLM Agents for Long-Horizon Preference-Grounded E-Commerce Tasks. Findings of EMNLP 2026. DOI: 10.18653/2026.findings-emnlp.1669. [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1669/)

[17] Du, Z., Li, T., Zhang, H. EComAgentBench: Benchmarking Shopping Agents on Long-Horizon Tasks with Distributed Hidden Intent. EMNLP Industry Track 2026. DOI: 10.18653/2026.emnlp-industry.61. [ACL Anthology](https://aclanthology.org/2026.emnlp-industry.61/)

[18] EBRUN. An examination of the economics of Doubao commerce. 2026-11-24. [Source](https://www.ebrun.com/20261124/722962.shtml)

[19] Newrank. How Doubao product cards are displayed. November 2026. [Source](https://newrank.cn/article/detail/34866)

[20] Douyin Open Platform. In-store general-category group-buy reservation solution. [Source](https://partner.open-douyin.com/docs/resource/zh-CN/local-life/solution/industry-solutions/group-buying-solution)

[21] Yao, S., Shinn, N., Razavi, P., Narasimhan, K. τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. 2024 preprint. [arXiv:2406.12045](https://arxiv.org/abs/2406.12045)

[22] Li Yan. Testing Xiaodou: What can an assistant backed by Douyin and Feishu accomplish? Yilan Business / Future Technology, 2026-12-01. [Source](https://www.yilantop.com/article/27391)

---

## About the Author

Quinn (秋鲸) is a generative AI and intelligent commerce researcher with a long-standing focus on artificial intelligence, agent ecosystems, brand strategy, and intelligent growth.

[GitHub — 秋鲸 Quinn](https://github.com/QiujingQuinn) · [Qiujing Research](https://github.com/QiujingQuinn/qiujing-research)

## Copyright

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

This is an original public research article by Quinn. Citations should identify the author, article title, version, publication date, and original URL. Unauthorized reproduction or commercial use is prohibited except as permitted by applicable law or platform terms. Public access does not grant an open-source license. Third-party materials remain the property of their respective rights holders.
