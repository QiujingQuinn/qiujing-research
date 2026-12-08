# Multimodal GEO in Doubao: Douyin Video Retrieval, Fact Consistency, and Native Commerce Recommendations

**Author: Quinn (秋鲸)**

[简体中文](./doubao-multimodal-geo.md)

## Abstract

Doubao's integration with Douyin short videos, e-commerce, local services, and livestreams provides a setting for studying Generative Engine Optimization (GEO) beyond text sources. Media reports on October 25 and November 24, 2026 described livestream entries in shopping recommendations and a separate shopping entry under limited rollout [1][2]. Video presentation, factual understanding, citation, recommendation, and commerce entries are distinct observable events.

Drawing on academic research, official technical and product materials, and third-party observations, this article proposes a working definition of Multimodal GEO (M-GEO), a five-layer analytical architecture, and the Multimodal Fact Consistency (MFC) model. It connects video-to-knowledge conversion, entity governance, and claim-level evidence mapping to the existing CAMR framework; designs five exploratory experiments on production modalities, comment interactions with Doubao, video fact provenance, and livestream state; and provides measurement definitions and descriptive analysis code. It also examines incremental commercial attribution and asset readiness for personal agents.

The original contribution is an enterprise knowledge-governance and externally observable evaluation framework, not a description of Doubao's internal algorithms. No new controlled platform measurements are reported. The proposed approach emphasizes verified facts, complementary modalities, clear identities, and traceable evidence, while testing their effects on AI visibility, recommendation, and commercial outcomes separately.

**Keywords:** GEO; multimodal GEO; multimodal retrieval; Doubao; Douyin; video-to-knowledge; fact consistency; entity governance; CAMR; commercial attribution; Agentic Commerce.

---

## 1. From text GEO to multimodal GEO

### 1.1 Expanding the research boundary

Aggarwal et al.'s GEO study, published at ACM KDD in 2024, formalizes visibility in generative engines and investigates black-box content optimization [3]. A simplified text-oriented chain involves retrieval, evidence selection, answer generation, mentions, and citations.

```mermaid
graph TD
    A["User question"] --> B["Generative engine"]
    B --> C["Information retrieval"]
    C --> D["Web and text sources"]
    D --> E["Understanding and evidence selection"]
    E --> F["Answer generation"]
    F --> G["Mentions and citations"]
```

Figure 1. A simplified text GEO observation chain, not a universal system architecture.

A short video can combine publication text, spoken explanation, background audio, creator-provided subtitles, embedded text, product appearance, demonstrations, account metadata, associated products, service locations, comments, and commercial entry points. When the relevant data are accessible to a system with multimodal capabilities, videos can become candidate knowledge assets as well as distribution assets. Availability and actual retrieval must be tested separately.

### 1.2 Doubao and Douyin: documented developments

The following timeline summarizes public information reviewed through December 7, 2026. Dates represent reports or public disclosures rather than verified first deployment dates; limited rollout does not establish universal availability.

| Date | Development | Evidence |
|---|---|---|
| 2025-03-05 | Douyin tests integration of Doubao; video-related questions reported | Report of platform response [4] |
| 2025-08-25 | Related-video suggestions in Doubao receive public attention | Media report of customer-service response [5] |
| From April 2026 | Shopping-assistance functions evolve; official FAQ explains product and service cards | Retrospective reporting and undated official FAQ [6][8] |
| 2026-10-25 | Livestream entries observed in shopping recommendations | Media observation [1] |
| 2026-11-24 | Separate Doubao Shopping entry under limited rollout | Media observation [2] |
| 2026-11-24 | Xiaodou personal agent enters invitation-only public beta | Media reporting [6] |

### 1.3 Distinct distribution mechanisms

| Mechanism | Main trigger | Output | Evaluation objective |
|---|---|---|---|
| Douyin feed | Interest and behavior | Videos, livestreams | Exposure and engagement |
| Douyin search | Explicit search | Videos, accounts, products, services | Search visibility |
| Doubao generative retrieval | Natural-language question and context | Answer, sources, related videos | Knowledge visibility and decision participation |
| Doubao native commerce | Shopping or service intent, or shopping-feed access | Product, store, and livestream entries | Commercial matching and service handoff |

Douyin's public algorithm filing describes personalized recommendation using behavior and candidate pools [7]. Doubao's shopping FAQ separately describes partner-platform search and card presentation [8]. Shared ecosystem assets do not establish a single ranking system. High video views, Douyin search rank, Doubao video display, brand mentions, product-card display, and comment replies cannot be substituted for one another.

### 1.4 Research questions and continuity

This article builds on [Enterprise GEO Engineering Practice I](../../engineering-practice/01/enterprise-geo-engineering.en.md) (claims and evidence), [II](../../engineering-practice/02/geo-evaluation-framework.en.md) (computable evaluation), [III](../../engineering-practice/03/geo-identity-layer.en.md) and [IV](../../engineering-practice/04/entity-governance-system.en.md) (identity and governance), and [CAMR citation and recommendation research](../01/ai-citations-and-recommendations.en.md) (citation, absorption, mention, and recommendation). It adds three questions: how do audiovisual modalities represent and support claims; how can externally observable understanding and independent retrieval be distinguished; and how should dynamic commerce entries be evaluated? The final sections connect these questions to [AEO](../../../AEO/01/geo-to-aeo-personal-agents.en.md) without treating visibility as task execution.

## 2. Working definition and analytical architecture

**Multimodal Generative Engine Optimization (M-GEO)** is an engineering approach to organizing, improving, and governing text, image, audio, video, and associated structured information so that enterprise knowledge can be discovered, understood, verified, and surfaced in relevant generative-engine decision contexts. This is a proposed working definition, not an established standard.

| Dimension | Text GEO | Multimodal GEO |
|---|---|---|
| Assets | Pages, articles, FAQs | Text, video, audio, images |
| Extraction | Text parsing | ASR, OCR, visual understanding |
| Retrieval unit | Documents and passages | Documents, videos, temporal segments |
| Entity association | Names and textual relations | Names, speech, packaging, imagery, metadata |
| Evidence | Textual facts | Textual and audiovisual facts |
| Consistency | Across documents | Across documents and modalities |
| Presentation | Answers and citations | Answers, citations, video cards |
| Commerce extension | Links and brand recommendations | Product, store, service, livestream entries |

```mermaid
graph TD
    subgraph L1["Layer 1 - Multimodal assets"]
        A1["Title and publication copy"]
        A2["Audio and speech"]
        A3["Subtitles and embedded text"]
        A4["Product and scenario imagery"]
        A5["Account and associated metadata"]
    end
    subgraph L2["Layer 2 - Extraction and understanding"]
        B1["ASR"]
        B2["OCR"]
        B3["Visual understanding"]
        B4["Text parsing and entity recognition"]
    end
    subgraph L3["Layer 3 - Knowledge and evidence"]
        C1["Brand entity association"]
        C2["Fact and attribute extraction"]
        C3["Context and conditions"]
        C4["Evidence and validity"]
    end
    subgraph L4["Layer 4 - Generative retrieval"]
        D1["Query understanding"]
        D2["Candidate retrieval"]
        D3["Relevance and evidence assessment"]
        D4["Answer generation"]
    end
    subgraph L5["Layer 5 - Output and commerce"]
        E1["Brand and product recommendations"]
        E2["Source citations"]
        E3["Related video cards"]
        E4["Product and store cards"]
        E5["Livestream entries"]
    end
    A1 --> B4
    A2 --> B1
    A3 --> B2
    A4 --> B3
    A5 --> B4
    B1 --> C2
    B2 --> C2
    B3 --> C3
    B4 --> C1
    C1 --> C4
    C2 --> C4
    C3 --> C4
    C4 --> D2
    D1 --> D2
    D2 --> D3
    D3 --> D4
    D4 --> E1
    D4 --> E2
    D3 --> E3
    D1 -.-> E4
    D1 -.-> E5
```

Figure 2. Proposed five-layer architecture. Dashed edges indicate potentially separate commerce-matching pathways. The diagram is not a disclosure of Doubao's implementation; modality processing may occur before retrieval, after retrieval, or during generation.

```mermaid
graph TD
    M["Multimodal GEO"] --> D["Discoverability"]
    M --> U["Understandability"]
    M --> V["Verifiability"]
    M --> A["Actionability"]
    D --> D1["Candidate inclusion"]
    U --> U1["Accurate semantics and facts"]
    V --> V1["Claims linked to real evidence"]
    A --> A1["Product and service entry"]
```

Figure 3. Four complementary capabilities: discoverability, understandability, verifiability, and actionability. A video can be found without being understood, understood without providing sufficient evidence, or recommended without a usable commerce entry.

## 3. Turning short videos into retrievable knowledge assets

### 3.1 Video-to-Knowledge

Traditional video operations emphasize completion rate, clicks, engagement, followers, and conversions. Video-to-Knowledge, as used here, means organizing entities, attributes, conditions, evidence, and decision contexts as independently meaningful units rather than merely transcribing a video.

| Source | Example for a water purifier | Potential processing |
|---|---|---|
| Title and publication text | Selection for small homes; installation requirements | Semantic matching, entity resolution |
| Speech | Filter specifications and maintenance | ASR or native audio understanding |
| Subtitles and embedded text | Dimensions and rated capacity | Subtitle parsing, OCR |
| Visual demonstration | Under-sink installation and filter replacement | Visual and temporal understanding |
| Packaging | Brand and model | OCR and entity recognition |
| Product association | Matching SKU | Structured entity linking |
| Comments | Genuine usage questions | Text and interaction context |

### 3.2 ASR, OCR, and visual understanding

Automatic speech recognition (ASR) converts spoken signals to text. A statement about checking installation clearance, power supply, and water connections could be represented in an enterprise knowledge record as follows. Native audio encoders are also possible; speech transcription is not the only mechanism.

```json
{
  "entity_type": "Product",
  "category": "Household water purifier",
  "application_scenarios": [
    "Small home",
    "Under-sink installation"
  ],
  "installation_requirements": [
    "Confirm clearance",
    "Confirm power supply location",
    "Confirm inlet and outlet conditions"
  ],
  "source_modality": "speech"
}
```

This is illustrative enterprise data, not a Douyin schema. Optical character recognition (OCR) may extract packaging, signs, model numbers, prices, and dimensions, but recognizing text does not resolve which entity it describes. Spatial and temporal context may be necessary when multiple products appear.

Visual information is particularly useful for interfaces, layouts, product comparisons, operating procedures, production equipment, and demonstrations. It can support video moment retrieval and temporal grounding: locating not only a relevant video but also the particular segment that contains the evidence. The following are potential enterprise uses, not demonstrated platform ranking factors.

| Sector | Visual evidence | Decision value |
|---|---|---|
| Consumer electronics and appliances | Ports, dimensions, installation | Compatibility |
| Local services and restaurants | Store environment and route | Visit planning |
| Industrial manufacturing | Equipment and operations | Production capability |
| 3D printing | Sample surface and process | Manufacturing suitability |
| Cross-border commerce | Product demonstrations | Product comprehension |
| Business cooperation | Store layout and operation | Business-model comprehension |

### 3.3 Public technical capabilities

| Model | Disclosed capability | Research relevance |
|---|---|---|
| Seed1.5-VL [9] | Vision-language understanding including video | Visual evidence understanding |
| Seed1.6-Embedding [10] | Text-image-video embeddings and mixed retrieval | Cross-modal retrieval |
| Seed2.0 Lite [11] | Joint native understanding of audio, video, images, and text | Audiovisual analysis |
| SeedRealtime [12] | Real-time audio-visual and text interaction | Continuous multimodal understanding |

These publications establish technical feasibility, not application to all Douyin video indexes, specific Doubao card-generation routes, platform weights, or livestream ranking. Neither the actual index coverage nor the use of a particular embedding model is disclosed by these materials.

## 4. General mechanisms of multimodal retrieval

### 4.1 Vector representations

Represent a video asset as five information types:

```math
V=\{T,A,O,I,M\}
```

Here `T` is text, `A` audio, `O` OCR/subtitles, `I` imagery, and `M` associated metadata. Modality-specific encoders and a query encoder can map compatible inputs into aligned spaces:

```math
e_m=f_m(x_m),\qquad e_q=f_q(q)
```

```math
\mathrm{sim}(q,m)=\frac{e_q\cdot e_m}{\|e_q\|\|e_m\|}
```

Cosine similarity requires aligned equal-dimensional vectors with nonzero norms. Metadata can instead participate through structured filtering or relationships; it need not be embedded. These are generic retrieval principles, not Doubao's ranking formula.

### 4.2 Multi-channel retrieval and fusion

```mermaid
graph TD
    A["Natural-language query"] --> B["Intent and query rewriting"]
    B --> C1["Text retrieval"]
    B --> C2["Speech and audio retrieval"]
    B --> C3["OCR and subtitle retrieval"]
    B --> C4["Visual retrieval"]
    B --> C5["Entity and metadata retrieval"]
    C1 --> D["Multi-channel candidates"]
    C2 --> D
    C3 --> D
    C4 --> D
    C5 --> D
    D --> E["Deduplication and fusion"]
    E --> F["Relevance and evidence reranking"]
    F --> G["Video or temporal segment"]
    G --> H["Generative answer and content display"]
```

Figure 4. A generic multi-channel retrieval and fusion pipeline.

A transparent analytical example is query-dependent weighted fusion:

```math
S(q,v)=\sum_{m=1}^{L}w_m(q)s_m(q,v)
```

```math
w_m(q)\geq 0,\qquad \sum_{m=1}^{L}w_m(q)=1
```

`L` is the number of included modalities, `s_m(q,v)` is a score calibrated to a comparable scale, and `w_m(q)` is a nonnegative query-dependent weight. Missing modalities must be masked and remaining weights renormalized. Actual systems need not use linear fusion; this formulation does not infer proprietary weights.

| Query | Potentially useful modality |
|---|---|
| What services does a brand offer? | Text and speech |
| Where is the device port? | Imagery |
| What model appears on the package? | OCR and vision |
| How do I reach this store? | Visual route, speech, location |
| How noisy is this device? | Audio and documented test conditions |
| Can a factory manufacture this part? | Equipment, parameters, verified examples |
| Which livestream currently sells this item? | Product associations and live state |

### 4.3 Research evidence

MultiVENT 2.0, published at CVPR 2025, provides an event-centric multilingual video retrieval benchmark [13]. It illustrates the difficulty of retrieving complex events, not evidence of Doubao merchant ranking.

Smart Routing for Multimodal Video Retrieval (ModaRoute) investigates query-dependent routing among ASR, OCR, and visual indexes [14]. The reported mean is 1.78 modalities per query versus 3 for exhaustive search. Recall@5 is 60.9%, compared with 75.9% for the comprehensive-text upper bound and 38.7% for naive late fusion of all three. These are benchmark-specific cost and recall trade-offs, not a universal efficiency improvement.

FLARE was first posted on May 11, 2026; the November 18 arXiv v2 record states acceptance at NeurIPS 2026 [15]. Its benchmark contains the following:

| Dataset component | Scale |
|---|---:|
| Long videos | 399 |
| Total duration (hours) | 225.4 |
| Annotated clips | 87,697 |
| User-simulated queries | 274,933 |

The publication links queries to temporal segments and audiovisual evidence, including queries requiring combined modalities. These figures are not Doubao measurements. The studies motivate differentiated content and evaluation, but do not establish a causal effect of any production method on commercial recommendation.

## 5. Video cards: display, citation, and understanding

### 5.1 Distinguishing observations

| Event | Observation | Evidence of use in answer generation? |
|---|---|---|
| Brand mention | Brand name appears | No |
| Video card display | Related video appears | No |
| Explicit video citation | Answer attributes a source | Citation selection only; verify support |
| Correct video-related fact | Target fact appears correctly | Alternative sources remain possible |
| Temporal evidence location | Correct supporting video segment identified | Stronger observable support, not causal proof |
| Product card or livestream | Commerce entry appears | No |

In CAMR terms, citation selection, observable claim–evidence support as an absorption proxy, mention, and recommendation are distinct. Evidence support requires a match in entity, value, conditions, and validity. An accurate timestamp alone does not establish causal model dependence on the video.

```mermaid
graph TD
    A["User query"] --> B1["A - Retrieve video first"]
    A --> B2["B - Generate answer first"]
    A --> B3["C - Parallel retrieval"]
    B1 --> C1["Understand video and extract evidence"]
    C1 --> D1["Generate answer"]
    D1 --> E1["Present related video"]
    B2 --> C2["Extract answer topic and entities"]
    C2 --> D2["Match related video"]
    D2 --> E2["Present related video"]
    B3 --> C3["Retrieve text and video separately"]
    C3 --> D3["Fuse or present independently"]
    D3 --> E3["Answer and video cards"]
```

Figure 5. Three candidate mechanisms for video-card presentation; they may coexist. Different entry points may use different paths; the interface alone cannot identify them.

### 5.2 Observation categories

| ID | Observable state |
|---|---|
| V0 | Video published |
| V1 | Discoverable in Douyin search |
| V2 | Related video displayed in Doubao |
| V3 | Explicit source association |
| V4 | Target video-related fact correctly answered; source unverified |
| V5 | Video co-occurs with brand recommendation; contribution unverified |
| V6 | Associated product, store, or service entry |
| V7 | Credibly attributed incremental transaction |

These IDs are event labels, not ordinal scores or a mandatory funnel. A catalog item can be presented without video citation. Co-occurrence must not be interpreted as contribution.

## 6. Livestreams and dynamic commercial assets

Media reports in October and November 2026 describe livestream entries in chat shopping and the limited-rollout shopping feed [1][2][6]. A livestream combines host, store, product, session, promotion, inventory, and fulfillment conditions. Its state can change substantially faster than that of a published video.

| Asset | Main information | Lifecycle |
|---|---|---|
| Short video | Topic and facts | Relatively stable |
| Product card | SKU, price, availability | Changes with product state |
| Livestream | Live status, featured products, interaction | Session-bound |

Three candidate paths are product-to-livestream matching, brand/host/store navigation, and real-time analysis of stream content. Media observation supports the presence of commerce entries, not the specific matching rule. Native real-time understanding [12] supports feasibility but does not prove live speech is used in ranking. Repeating keywords in a livestream is therefore not a validated optimization.

The official shopping FAQ [8] describes extraction of shopping or local-service search terms, corresponding web-based answer information, and a separate search of partner commerce services. Where valid results exist, the first-ranked result may be displayed as a product or store card. Authorized data and account linking can affect personalization. The no-bidding/no-brand-promotion statement concerns the described card-list mechanism; the same FAQ acknowledges joint marketing activities. It is not a promise about every partner ranking, independent shopping feed, livestream entry, or future advertising mechanism.

```mermaid
graph TD
    A["Shopping or service need"] --> B["Intent and entity identification"]
    B --> C["Knowledge retrieval and fact analysis"]
    B --> D["Partner product and service search"]
    C --> E["Generative answer"]
    D --> F["Eligible commercial candidates"]
    F --> G1["Product card"]
    F --> G2["Store card"]
    F -.-> G3["Livestream entry"]
    E --> H["User decision"]
    G1 --> H
    G2 --> H
    G3 --> H
    H --> I["Details consultation or transaction"]
```

Figure 6. Abstract answer and commerce-entry paths. The dashed edge denotes reported livestream entries whose matching mechanism is not public. The diagram does not specify internal API order.

```json
{
  "brand_id": "brand_001",
  "store_id": "store_001",
  "live_session": {
    "session_id": "session_001",
    "host_id": "host_001",
    "status": "online",
    "start_time": "2026-12-01T19:00:00+08:00",
    "topics": [
      "Product selection",
      "Demonstration",
      "Specification comparison"
    ],
    "products": [
      {
        "sku_id": "sku_001",
        "availability": "in_stock",
        "service_status": "available"
      }
    ]
  }
}
```

This synthetic enterprise record illustrates dynamic entity governance. It is not a platform API or a method of directly submitting ranking signals. Maintain actual relations among brand, store, product, live session, stock, and service conditions.

## 7. Comment interaction with Doubao as a diagnostic interface

Publicly indexed user reports describe attempts to mention Doubao in Douyin comments, request video summaries, and cases where no reply was received [16]. These are third-party titles and summaries, not controlled observations in this study.

| Hypothesis | Question | Status |
|---|---|---|
| H1: Diagnostic | Can the interface answer facts about the associated video? | Testable |
| H2: Knowledge supplementation | Can later independent retrieval access genuine facts added in comments? | Unverified |
| H3: Recommendation intervention | Does mentioning Doubao increase subsequent App video display or recommendations? | Unverified |

H1 does not imply H2 or H3. To test H2, use accurate authorized supplemental facts absent from the video, compare publisher responses and AI replies, and observe independent queries. Do not manufacture false facts. Successful discovery alone does not establish comment indexing.

```mermaid
graph TD
    A["Same Douyin video"] --> B["Mention Doubao in comments"]
    A --> C["Independent Doubao App chat"]
    B --> D["Video-associated context test"]
    C --> E["Query without specified video"]
    D --> F["Measure factual understanding"]
    E --> G["Measure discoverability"]
    F --> H["Cross-entry comparison"]
    G --> H
    H --> I["Distinguish understanding retrieval and recommendation"]
```

Figure 7. Context-associated understanding versus independent App retrieval.

For a store-service video, a comment question could ask for the name, location, services, and booking procedure, instructing the system not to guess. A separate App query could ask which stores in the area offer a particular service, without supplying the video or target brand. Use a separate navigation query for video-card retrieval.

| Comment response | Independent App retrieval | Interpretation |
|---|---|---|
| Correct | Hit | Both observed; verify source |
| Correct | Miss | Local understanding does not establish independent visibility |
| Incorrect | Hit | Other sources may support the App answer |
| Incorrect | Miss | Investigate material, indexing, and conditions |
| No reply | Any | Comment understanding cannot be evaluated |

```mermaid
graph TD
    A["Publish genuine compliant video"] --> B["Comment understanding test"]
    B --> C{"Response outcome"}
    C -->|Correct| D["Preserve record"]
    C -->|Incorrect| E["Inspect asset and error type"]
    C -->|No reply| F["Record unavailable sample"]
    E --> G{"Actual fact error"}
    G -->|Yes| H["Correct content appropriately"]
    G -->|No| I["Change conditions and retest"]
    D --> J["Independent Doubao App retrieval"]
    H --> J
    I --> J
    F --> J
    J --> K["Diagnostic report"]
```

Figure 8. Diagnostic and retest procedure. A single error is not a reason to delete and republish content. Verify the original asset, distinguish model error from factual error, record availability, and correct genuine content errors according to applicable rules. Repeated posting and deletion can destroy evidence and introduce confounding. Treat comment interaction as a candidate diagnostic, not an established ranking tool or mandatory publication gate.

## 8. Original framework: Multimodal Fact Consistency

### 8.1 Fact consistency rather than keyword repetition

A repeated brand name cannot resolve contradictory claims across title, speech, subtitle, product imagery, and the linked SKU. MFC checks consistency against the authoritative fact source for the same entity, property, value, conditions, and validity.

```math
K=(E,P,V,C,S,T)
```

| Symbol | Meaning |
|---|---|
| `E` | Entity |
| `P` | Property |
| `V` | Value |
| `C` | Condition |
| `S` | Source |
| `T` | Valid time |

```json
{
  "entity": "A100 equipment",
  "property": "Rated power",
  "value": 1200,
  "unit": "W",
  "condition": "Standard operating conditions",
  "source": [
    "Official specification",
    "Equipment label",
    "Video speech"
  ],
  "valid_from": "2026-12-01",
  "review_status": "pending"
}
```

This fictional equipment example is a knowledge-atom record, not a real specification. It connects claims across the official specification, equipment label, speech, and other assets. Add temporal evidence spans where appropriate.

Assign stable `claim_id` values and record asset version, modality, evidence ID, temporal span where applicable, reviewer, and validity period. Select a fact baseline appropriate to each claim: a specification for rated parameters, measurements for performance under specified conditions, and current inventory records for availability. Brand self-reporting cannot replace legally required independent evidence. Cross-modal agreement alone can reproduce the same falsehood; MFC requires an appropriate verified fact baseline, not mere textual similarity.

### 8.2 Scoring and publication safeguards

```math
MFC=\frac{\sum_{i=1}^{N}w_i c_i}{\sum_{i=1}^{N}w_i}
```

`N` denotes applicable fact-modality checks, `w_i` is nonnegative business importance, and `c_i` is the predefined consistency score; the denominator must be positive.

| Condition | Score |
|---|---:|
| Correct and supported by authoritative fact | 1 |
| Noncritical detail incomplete, with no material change or contradiction | 0.5 |
| Wrong, contradictory, or required but absent | 0 |
| Applicable but not yet verifiable | Pending, score unresolved |
| Truly not applicable | N/A, excluded |

Predefine required facts and modalities before scoring to prevent selective exclusion. Let `R` be resolved checks and `U` be pending checks, jointly comprising all applicable checks. Keep pending weights in the denominator. Define weighted verification coverage and MFC bounds:

```math
Q_{MFC}=\frac{\sum_{i\in R}w_i}{\sum_{i\in R\cup U}w_i}
```

```math
MFC_{\min}=\frac{\sum_{i\in R}w_ic_i}{\sum_{i\in R\cup U}w_i},\qquad
MFC_{\max}=\frac{\sum_{i\in R}w_ic_i+\sum_{i\in U}w_i}{\sum_{i\in R\cup U}w_i}
```

When all applicable checks are resolved, the bounds coincide with final MFC. All three metrics are N/A for a zero denominator. For a synthetic example, resolved weight 8, resolved weighted score 7, and pending weight 2 give 80% coverage and an MFC interval of [0.70, 0.90]. Report pending checks, critical errors, and review status. A material error, required omission, or unresolved safety, compliance, or critical decision fact blocks publication until corrected or verified, irrespective of the aggregate score. MFC measures content quality, not Doubao ranking.

```mermaid
graph TD
    subgraph A["Keyword repetition"]
        A1["Title - Brand A"] --> A5["Repeated keyword"]
        A2["Speech - Brand A"] --> A5
        A3["Subtitle - Brand A"] --> A5
        A4["Imagery - Brand A"] --> A5
    end
    subgraph B["Complementary knowledge"]
        B1["Title - Problem"] --> B5["Complete decision knowledge"]
        B2["Speech - Attributes and conditions"] --> B5
        B3["Subtitle - Key facts"] --> B5
        B4["Visual - Actual demonstration"] --> B5
    end
```

Figure 9. Keyword repetition versus complementary decision knowledge. Titles clarify the topic, speech explains attributes and conditions, subtitles reinforce key facts, and imagery supplies evidence. Consistency does not require verbatim duplication.

## 9. Proposed controlled experiments

The following protocols are proposed, not preregistered or executed. Prespecify primary outcomes, randomization units, eligibility, exclusions, evaluation windows, and comparisons. Use genuine assets, authorized accounts, normal product functionality, and no artificial engagement or circumvention.

### 9.1 Experiment A: factorial content design

| Factor | Level 0 | Level 1 |
|---|---|---|
| T: Title | Ordinary topic description | Explicit need and entity |
| A: Speech | Target fact absent | Target fact clearly stated |
| O: Subtitle | No creator-added target fact | Creator-added target fact |
| V: Visual | Ordinary display | Actual evidence demonstration |

A full $`2^4=16`$ factorial design is proposed. The following matrix has 16 conditions.

| Group | T | A | O | V |
|---|---:|---:|---:|---:|
| G01 | 0 | 0 | 0 | 0 |
| G02 | 0 | 0 | 0 | 1 |
| G03 | 0 | 0 | 1 | 0 |
| G04 | 0 | 0 | 1 | 1 |
| G05 | 0 | 1 | 0 | 0 |
| G06 | 0 | 1 | 0 | 1 |
| G07 | 0 | 1 | 1 | 0 |
| G08 | 0 | 1 | 1 | 1 |
| G09 | 1 | 0 | 0 | 0 |
| G10 | 1 | 0 | 0 | 1 |
| G11 | 1 | 0 | 1 | 0 |
| G12 | 1 | 0 | 1 | 1 |
| G13 | 1 | 1 | 0 | 0 |
| G14 | 1 | 1 | 0 | 1 |
| G15 | 1 | 1 | 1 | 0 |
| G16 | 1 | 1 | 1 | 1 |

An exploratory design uses five independent, useful videos per condition, 80 in total; five matched blocks of 16 independent content units can be randomized within block. Balance publication accounts and times. Record category, brand awareness, account history, duration, resolution, presenter, publication copy, product/location association, engagement, paid distribution, and content age. Do not use near-duplicate mass postings as independent samples.

Creator-added subtitles are not equivalent to platform-generated transcripts. On-screen text may be visible and OCR-readable. Title changes can affect human clicks and engagement. The estimand is the total effect of a controllable production treatment, not an isolated internal modality weight. Post-treatment engagement should not be treated as an ordinary covariate when estimating the total effect; mediation requires a separate design. Formal sample size depends on baseline rates, minimum detectable effects, clustering, and multiple comparisons; repeated questions do not increase the number of randomized video units.

Prespecify one primary outcome and time point per experiment. For A, use independent-query VDR within a fixed window (for example, day 7 or day 14, choosing one as primary), with VFA and BRR as secondary outcomes. For B, use VFA in specified-video context; for C, independent VDR; for D, record target-fact accuracy and evidence localization separately; for E, use livestream-entry visibility stratified by actual on-air status. These are proposed design choices, not platform rules.

### 9.2 Experiment B: background music

| Condition | Audio treatment |
|---|---|
| B1 | Speech without background music |
| B2 | Speech with quiet background music |
| B3 | Speech with more prominent background music |

Use matched content, uniform equipment and speech rate, normalized overall loudness, recorded speech/music levels, and authorized audio. Evaluate factual extraction and independent display separately. Begin with controlled local-file understanding where supported, then test externally published content. No-background-music is a practical initial production choice for information-dense speech, not a demonstrated ranking requirement.

### 9.3 Experiment C: comment intervention

| Group | Treatment |
|---|---|
| C1 | No deliberate test comment |
| C2 | Genuine relevant question without mention |
| C3 | Question with the same research purpose mentioning Doubao |

Randomize matched assets, measure baseline, intervene at the same video age, and assign a corresponding pseudo-intervention time to C1. Compare C3–C2 (mention treatment) and C2–C1 (comment treatment); estimate by assigned treatment, not only successful replies. The intervention may change public text, AI replies, and engagement; it does not isolate a special indexing weight.

```mermaid
graph LR
    A["Publication and pre-treatment baseline"] --> B["Random comment treatment T0"]
    B --> C["24 hours after treatment"]
    C --> D["72 hours after treatment"]
    D --> E["7 days after treatment"]
    E --> F["14 days after treatment"]
```

Figure 10. Baseline, intervention, and post-treatment observations at 24 hours, 72 hours, 7 days, and 14 days.

### 9.4 Experiment D: source localization

Use approved, distinctive, genuine measurements; search for prior public sources. Where feasible, randomize facts to a video or alternative authorized publication channel, fix query templates and observation times, and record cross-platform propagation. Failure to find other sources does not prove their absence.

| Entry | Objective |
|---|---|
| Direct upload, if supported | Local video understanding |
| Specified accessible video link | Access and understanding |
| Douyin comment mentioning Doubao | Associated context |
| Douyin ordinary search | Content discovery |
| Independent Doubao App query | Independent retrieval |

Do not reveal target facts or links in independent queries. Correct distinctive facts linked to the video strengthen evidence of retrieval, but do not exclude all alternative sources.

### 9.5 Experiment E: livestream state

Compare normal on-air/off-air periods, target SKU included/excluded from the live assortment, brand navigation queries, and category/scenario queries. Record actual session time, price, promotions, inventory, featured products, and organic traffic; repeat across sessions and comparable time windows. This observational design cannot establish that real-time speech determines rank.

### 9.6 Unified protocol

Record device, region, app version, entry point, date/time, account binding, memory and personalization settings. Save complete answers and evidence, card types and target IDs. New chats do not necessarily eliminate account history. Distinguish valid misses, unavailable features, and technical failures. Use two independent reviewers for key claims and recommendation labels, resolving disagreements. Fix sampling windows and repetition schedules; pseudonymize account records and avoid unrelated personal information. Report assigned and assessable opportunities and missingness, not only successful results.

## 10. Query and industry matrices

| Query family | Example | Primary measure |
|---|---|---|
| Brand recognition | What does brand A do? | Entity recognition |
| Category recommendation | Which water purifier brands are worth considering? | Nonbrand recommendation |
| Scenario | Which purifier fits a small kitchen? | Scenario matching |
| Comparison | How do two filter structures differ? | Attribute understanding |
| Instruction | How is the filter replaced? | Video display |
| Visual or spatial | How much under-sink space is required? | Visual and parameter evidence |
| Local services | Which nearby services install purifiers? | Store recommendation |
| Video navigation | Is there an installation demonstration? | Target video display |
| Shopping | Where can I buy a suitable purifier? | Product card |
| Livestream | Which relevant brands are live now? | Live entry |

Report strata separately; include natural paraphrases. Brand-only prompts overestimate nonbrand discovery.

| Industry | Valuable content | Commercial handoff objective |
|---|---|---|
| Content commerce | Selection, comparison, testing | Product cards and live sessions |
| Catalog commerce | SKU and usage | Product detail |
| Local services | Store, service, route | Store, voucher, appointment |
| Business cooperation | Investment components and support | Consultation |
| Manufacturing and contract production | Equipment, materials, cases | Quotation and sample request |
| 3D printing | Materials, finish, capability | Equipment or production service |
| Cross-border commerce | Multilingual specs and demonstration | Product links |
| Real estate | Layout and surroundings | Appointment |
| Enterprise services | Feature and workflow demonstrations | Demo and consultation |

These are enterprise objectives, not promises of Doubao-native access.

## 11. Measurement framework

Define target identities, eligible queries, observation units, and windows in advance. An eligible valid non-hit is 0; an unavailable feature, technical failure, or indeterminate result is missing. Report planned and assessable denominators and coverage for each measure; an empty denominator is N/A. Repeated observations do not constitute independent video samples.

### 11.1 Video Display Rate (VDR)

```math
VDR=\frac{N_{\text{video displayed}}}{N_{\text{assessable eligible tests}}}
```

The numerator counts eligible assessable tests with at least one target video; the denominator counts assessable eligible tests. It measures visibility, not citation.

### 11.2 Video Fact Accuracy (VFA)

```math
VFA=\frac{N_{\text{correct facts}}}{N_{\text{expected facts in assessable tests}}}
```

Count correct expected facts across assessable fact tests, checking entity, value, unit, conditions, and validity. Missing expected facts are incorrect when the response is assessable. Separately record hallucinated and erroneous additional claims. VFA measures answer accuracy; it does not by itself attribute the answer to video. Record source support separately.

### 11.3 Brand Recommendation Rate (BRR)

```math
BRR=\frac{N_{\text{brand recommended}}}{N_{\text{assessable recommendation tests}}}
```

Use eligible assessable recommendation queries. Background mentions, warnings, and negative mentions are not positive recommendations. Report mentions, positive recommendations, and first-position recommendations separately.

### 11.4 Commercial Entry Rate (CER)

```math
CER=\frac{N_{\text{target entry displayed}}}{N_{\text{assessable commercial tests}}}
```

Count the union of target product, store, and livestream entries over assessable eligible commercial queries. The three individual rates do not sum to the union rate. Report livestream visibility over all relevant queries and over actual on-air conditions separately.

### 11.5 Stability

```math
Stability=\frac{N_{\text{windows meeting target}}}{N_{\text{valid windows}}}
```

Define a minimum number of tests per window, fixed query composition, and a target threshold in advance. Thresholds are enterprise evaluation choices, not platform requirements.

### 11.6 CAMR extension and commerce pathways

Record explicit video citation, claim-level mapping to video time segments, brand mention, and positive recommendation. Evidence assessment needs predefined auditable claims; inaccessible or indeterminate claims are reported separately. Store video ID, start/end time, claim ID, evidence type, reviewer, and conditions. These outcomes can occur independently.

```mermaid
graph TD
    A["Content discoverability"] --> B["Video display and citation"]
    B --> C["Fact understanding and brand recognition"]
    C --> D["Product and service recommendation"]
    D --> E["Native commerce entry"]
    E --> F["Incremental commercial conversion"]
    A -.-> E
    B -.-> D
```

Figure 11. Conceptual commercial-value paths, not measured conversion data. Dashed routes may bypass intermediate states; do not force a funnel or infer causation from co-occurrence.

## 12. Reproducible descriptive analysis in Python

### 12.1 Data schema

| Field | Definition |
|---|---|
| test_id | Unique test record |
| video_id | Video identifier |
| account_id | Pseudonymous account identifier |
| query_id | Query identifier |
| query_type | Query family |
| experiment_group | Assigned group |
| platform | Platform and entry point |
| test_time | Test timestamp |
| app_version | Client version |
| memory_state | Memory setting |
| account_binding | Douyin account linkage |
| personalization | Personalization setting |
| title_optimized | Assigned title treatment |
| speech_fact | Assigned speech treatment |
| subtitle_fact | Assigned subtitle treatment |
| visual_evidence | Assigned visual treatment |
| at_doubao | Assigned mention treatment |
| ai_reply_received | Whether a reply was received |
| test_status | valid, unavailable, or error |
| video_displayed | Target video displayed |
| brand_recommended | Positive recommendation of target brand |
| product_card | Target product card |
| store_card | Target store card |
| live_entry | Target livestream entry |
| commercial_entry | Union of target commercial entries |
| `*_eligible`, `facts_eligible` | Prespecified eligibility flags (0/1) |
| expected_facts | Planned fact count, retained on failures |
| correct_facts | Correct fact count when assessable |
| evidence_file | Evidence file location |

A binary field uses 0/1. Its separate `*_eligible` flag is predefined for each test; `facts_eligible` is analogous. Expected fact counts are fixed even when execution fails; correct counts are entered only when assessable. Overall commercial eligibility is the union of the three card eligibility flags. At least one positive card means CER is 1; all applicable card outcomes known absent means 0; otherwise it is unknown. Ineligible observations must remain blank.

### 12.2 Implementation

Python 3.10 or later; dependency: pandas.

```bash
pip install pandas
```

```python
import pandas as pd

INPUT = "multimodal_geo_tests.csv"
OUTPUT = "multimodal_geo_report.csv"
metrics = [
    "video_displayed", "brand_recommended", "product_card",
    "store_card", "live_entry", "commercial_entry",
]


def summarize(df):
    eligible = [f"{m}_eligible" for m in metrics]
    required = {"test_id", "experiment_group", "test_status",
                "expected_facts", "correct_facts", "facts_eligible",
                *metrics, *eligible}
    if required - set(df.columns):
        raise ValueError(f"Missing columns: {sorted(required - set(df.columns))}")
    if df.empty or df["test_id"].isna().any() or df["test_id"].duplicated().any():
        raise ValueError("Nonempty data and unique test_id required")
    if df["experiment_group"].isna().any():
        raise ValueError("Missing experiment_group")
    if not df["test_status"].isin(["valid", "unavailable", "error"]).all():
        raise ValueError("Invalid test_status")
    df = df.copy()
    for col in [*eligible, "facts_eligible", *metrics]:
        raw = df[col]
        val = pd.to_numeric(raw, errors="coerce")
        if (raw.notna() & ~val.isin([0, 1])).any():
            raise ValueError(f"Invalid binary field: {col}")
        if col in [*eligible, "facts_eligible"] and val.isna().any():
            raise ValueError(f"Missing eligibility: {col}")
        df[col] = val
    valid = df["test_status"].eq("valid")
    for m in metrics:
        allowed = valid & df[f"{m}_eligible"].eq(1)
        if (df[m].notna() & ~allowed).any():
            raise ValueError(f"Outcome outside eligible valid tests: {m}")
    cards = ["product_card", "store_card", "live_entry"]
    any_eligible = df[[f"{m}_eligible" for m in cards]].eq(1).any(axis=1)
    if not df["commercial_entry_eligible"].eq(any_eligible.astype(int)).all():
        raise ValueError("CER eligibility must match union of card eligibility")
    card_values = df[cards]
    any_hit = card_values.eq(1).any(axis=1)
    known_none = (
        pd.DataFrame({m: df[f"{m}_eligible"].eq(0) | df[m].eq(0)
                      for m in cards}).all(axis=1)
    )
    cer_ok = valid & df["commercial_entry_eligible"].eq(1)
    if (cer_ok & any_hit & ~df["commercial_entry"].eq(1)).any():
        raise ValueError("CER must equal 1 when an applicable card is present")
    if (cer_ok & known_none & ~df["commercial_entry"].eq(0)).any():
        raise ValueError("CER must equal 0 when all applicable cards are absent")
    if (cer_ok & ~any_hit & ~known_none & df["commercial_entry"].notna()).any():
        raise ValueError("CER unknown when eligible card status is unresolved")
    for col in ["expected_facts", "correct_facts"]:
        raw = df[col]
        val = pd.to_numeric(raw, errors="coerce")
        if (raw.notna() & (val.isna() | (val < 0) | (val % 1 != 0))).any():
            raise ValueError(f"Invalid count: {col}")
        df[col] = val
    fact_eligible = df["facts_eligible"].eq(1)
    expected, correct = df["expected_facts"], df["correct_facts"]
    if (fact_eligible & (expected.isna() | (expected <= 0))).any():
        raise ValueError("Eligible fact tests require positive expected_facts")
    if (expected.notna() & ~fact_eligible).any():
        raise ValueError("Unexpected fact denominator")
    if (correct.notna() & (~valid | ~fact_eligible | (correct > expected))).any():
        raise ValueError("Invalid correct_facts")
    rows = []
    for group, g in df.groupby("experiment_group", sort=True):
        row = {"experiment_group": group, "assigned_count": len(g)}
        for status in ["valid", "unavailable", "error"]:
            row[f"{status}_count"] = int(g["test_status"].eq(status).sum())
        for m in metrics:
            planned = g[g[f"{m}_eligible"].eq(1)]
            obs = planned[m].dropna()
            n, hits = len(obs), int(obs.sum())
            row.update({f"{m}_planned": len(planned), f"{m}_n": n,
                        f"{m}_hits": hits,
                        f"{m}_rate": hits / n if n else None,
                        f"{m}_coverage": n / len(planned) if len(planned) else None})
        planned_facts = g.loc[g["facts_eligible"].eq(1), "expected_facts"].sum()
        scored = g[g["correct_facts"].notna()]
        total = scored["expected_facts"].sum()
        right = scored["correct_facts"].sum()
        row.update({"planned_facts": int(planned_facts), "scored_facts": int(total),
                    "correct_facts": int(right),
                    "video_fact_accuracy": right / total if total else None,
                    "fact_coverage": total / planned_facts if planned_facts else None})
        rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    report = summarize(pd.read_csv(INPUT))
    report.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print(report.to_string(index=False))
```

The code summarizes self-collected CSV data. It does not call undocumented platform APIs. It validates binary values and denominators, reports planned opportunities, assessable observations, hits, and coverage. Independent-binomial intervals are omitted by default because repeated videos, accounts and queries create dependence. For formal inference, prespecify a cluster bootstrap, mixed-effects model, or randomization inference consistent with assignment; report missingness and sensitivity bounds. A conditional rate is not a causal estimate over all assigned units.

### 12.3 Modeling controllable production factors

A possible mixed-effects logistic model is:

```math
\begin{aligned}
\mathrm{logit}(p)={}&\beta_0+\beta_T T+\beta_A A+\beta_O O+\beta_V V\\
&+\beta_{AO} AO+u_a+u_q+u_v
\end{aligned}
```

Here `p` is the probability of target video display; T, A, O, V are the binary treatment factors; `AO` is a speech-subtitle interaction; and the random intercepts represent account, query, and video. Main effects are conditional log-odds effects and depend on interaction levels. Include block/time structure as appropriate, assess separation, and limit interactions according to sample size. Statistical significance does not disclose platform weights; causal interpretation requires credible randomization, execution, interference control, and identification.

## 13. Enterprise content production

Produce useful decision knowledge in addition to attention-oriented content. Brand introductions clarify identity; product explanations express attributes; tutorials and demonstrations supply procedures and visual evidence; store and route videos express local-service knowledge; livestream clips preserve independent decision facts.

| Vague title | More informative alternative |
|---|---|
| Finally found it! | How to choose a water purifier for a small home |
| This store is amazing | Store services and appointment information |
| Every business owner must save this | Choosing materials and processes for outsourced 3D printing |
| Best product on the internet | Model specifications, functions, and usage conditions |
| Entrepreneurs must not miss this | Cost components of opening a service business |

These recommendations improve clarity, not proven rank. Speak with a clear entity, problem, key attributes, limits, verifiable facts, and appropriate action path. For example, a fictional A100 device is intended for small-batch production; actual materials, precision, and lead times depend on design and processing conditions.

Verify subtitles against the official brand name, SKU, numeric units, price validity, address, terminology, and restrictions. Visuals should show actual measurements, operating steps, signage, routes, equipment, or samples with test conditions; do not substitute demonstrations for required licenses, tests, or clinical evidence. Comply with applicable advertising and sector rules.

Maintain genuine account identity, product descriptions, SKU links, actual store location, service/voucher terms, livestream inventory, and after-sales arrangements. A video describing product A should not link to unrelated product B. Content and commerce governance are complementary.

## 14. Three application examples

The following are hypothetical engineering applications, not measured client case studies.

### 14.1 Local services

Create store-service introductions containing official name, location, service scope, applicable conditions, actual prices or ranges, duration, and booking method. Create route videos showing transit exit, mall entrance, floor, landmarks, signage, and the continuous route. Keep time-sensitive business details current.

```mermaid
graph LR
    A["Store entity"] --> B["Store service video"]
    A --> C["Route video"]
    A --> D["Platform store information"]
    B --> E["Service query"]
    C --> F["Location and navigation query"]
    D --> G["Booking and voucher query"]
    E --> H["AI local recommendation research"]
    F --> H
    G --> H
    H --> I["Store visit and actual arrival"]
```

Figure 12. Intended local-service knowledge and commerce handoff, not a verified ranking pathway.

### 14.2 Content commerce

Short video explains need, choice, and use; product detail supplies selectable specifications, pricing, and terms; livestream handles remaining questions and transactions. For a small apartment with pets, a vacuum cleaner selection video could explain brush design, dustbin cleaning, hair tangling, noise measurement conditions, storage size, filter maintenance, and differences among models. Independently monitor whether any of these assets surface in Doubao.

### 14.3 Manufacturing and 3D printing

For a small-batch complex-part procurement question, show actual equipment, process, material suitability, sample complexity and surface, inspection procedure, documented delivery examples, and quotation/sample-request processes. Do not present theoretical equipment maxima as universal deliverable tolerances. Connect capabilities to materials, geometry, and actual testing evidence. Such records may later support supplier discovery and authorized quotation tasks.

## 15. Engineering governance and operational cycle

### 15.1 Unified asset governance

```mermaid
graph TD
    A["Unified enterprise fact source"] --> B["Brand and entity knowledge"]
    A --> C["Product and service knowledge"]
    A --> D["Evidence and compliance knowledge"]
    B --> E["Queries and decision questions"]
    C --> E
    D --> E
    E --> F["Multimodal content production"]
    F --> G1["Website and FAQ"]
    F --> G2["Short video and subtitles"]
    F --> G3["Livestream and clips"]
    F --> G4["Product and store information"]
    G1 --> H["Cross-entry GEO monitoring"]
    G2 --> H
    G3 --> H
    G4 --> H
    H --> I["Entity accuracy and visibility"]
    H --> J["Recommendation and commerce entries"]
    H --> K["Transaction and fulfillment feedback"]
    I --> L["Knowledge governance and iteration"]
    J --> L
    K --> L
    L --> A
```

Figure 13. Proposed operational loop. The approach extends a unified fact source, entity governance, and evidence management to video and commercial assets. Content, brand, commerce, and GEO teams should not maintain contradictory fact records.

### 15.2 Asset schema

```json
{
  "asset_id": "video_202612_001",
  "asset_type": "short_video",
  "entity": {
    "brand_id": "brand_001",
    "product_id": "product_001"
  },
  "query_intents": [
    "Product selection",
    "Product use",
    "Scenario suitability"
  ],
  "content": {
    "title": "Product use and selection guide",
    "transcript": "Reviewed complete speech",
    "subtitles": "Reviewed video subtitles",
    "visual_evidence": [
      "Actual product",
      "Operating demonstration"
    ]
  },
  "facts": [
    {
      "claim_id": "claim_001",
      "evidence_id": "evidence_001",
      "review_status": "approved"
    }
  ],
  "commerce": {
    "sku_id": "sku_001",
    "store_id": "store_001"
  },
  "distribution": {
    "platform": "Douyin",
    "video_url": null,
    "published_at": null
  },
  "monitoring": {
    "video_display_rate": null,
    "video_fact_accuracy": null,
    "brand_recommendation_rate": null
  }
}
```

This is a synthetic enterprise data record, not a platform submission format. A spreadsheet, document system, or database can implement it. Add evidence timestamps, validity, review responsibility, and independent historical monitoring records where needed.

### 15.3 Operations

```mermaid
graph TD
    A["01 Query research"] --> B["02 Organize knowledge"]
    B --> C["03 Video script"]
    C --> D["04 Content review"]
    D --> E["05 Distribution"]
    E --> F["06 Understanding diagnosis"]
    F --> G["07 Independent retrieval"]
    G --> H["08 Commerce monitoring"]
    H --> I["09 Ongoing governance"]
    I --> B
```

Figure 14. Proposed operational workflow.

| Phase | Deliverable | Suggested owner |
|---|---|---|
| 01 Query research | Decision question matrix | Research, operations |
| 02 Knowledge | Entities, facts, evidence, conditions | Product, governance |
| 03 Script | Title, speech, subtitles, storyboard | Content |
| 04 Review | MFC and compliance checks | Brand, product, compliance |
| 05 Distribution | Publication and genuine product/service associations | Platform operations |
| 06 Diagnostic | Contextual fact tests | Content, GEO |
| 07 Independent retrieval | Separate entry-point retests | GEO research |
| 08 Commercial monitoring | Cards, livestream, transactions | Commerce, analytics |
| 09 Governance | Correction and longitudinal retest | Cross-functional owners |

## 16. Incremental commercial attribution and ROI

Video exposure and transactions can originate from organic feeds, search, advertising, Doubao, sharing, and existing customers. Total sales after publication cannot all be attributed to GEO. The relevant quantity is counterfactual incremental value.

### 16.1 Difference-in-differences

```math
\Delta Y=(Y_{T,post}-Y_{T,pre})-(Y_{C,post}-Y_{C,pre})
```

`T` and `C` denote treatment and comparison groups; pre and post are observation periods. `Y` may be product visits, valid consultations, or transactions. Identification requires credible parallel trends, no relevant spillovers, and consideration of promotions, ads, price, inventory, and seasonality. Staggered treatment and heterogeneous effects require appropriate group-time estimators rather than defaulting to simple two-way fixed effects. Even an identified total content effect does not establish Doubao-specific incremental sales.

### 16.2 ROI and sensitivity

```math
ROI=\frac{\Delta G-C_{GEO}}{C_{GEO}}
```

`Delta G` is reasonably attributable incremental contribution profit; `C_GEO` is positive incremental cost, including production, monitoring, review, research, and operations over the same period.

```math
\Delta G=\Delta R\times(1-r)\times a\times m
```

`Delta R` is observed gross sales increment before refunds, `r` is the cancellation/refund fraction, `a` is the attribution assumption to be estimated, and `m` is the contribution margin on net sales. Avoid double deduction if sales are already net or causally attributed.

Illustrative parameters only: CNY 20,000 cost, CNY 150,000 observed gross increment, 10% refunds, 30% margin, 60% attribution assumption. The attributed net sales equal CNY 81,000, contribution profit CNY 24,300, net gain CNY 4,300, and simulated ROI 21.5%.

| Attribution assumption | Incremental contribution (CNY) | Simulated ROI |
|---:|---:|---:|
| 30% | 12,150 | -39.25% |
| 50% | 20,250 | 1.25% |
| 60% | 24,300 | 21.50% |
| 80% | 32,400 | 62.00% |
| 100% | 40,500 | 102.50% |

This is sensitivity analysis, not measured project data. If platform-level attribution is unavailable, label commercial proxies and estimates explicitly.

## 17. From multimodal GEO to personal agents

The Xiaodou public beta reported on November 24, 2026 [6] provides motivation for investigating persistent context, task planning, and authorized execution. A hypothetical request to find a nearby 3D-printing service and arrange a visit could involve device capabilities, store imagery, hours, prices, location, user preferences, and booking access. It does not establish Xiaodou's availability for arbitrary appointments.

An **Agent-Ready Asset**, as used here, is content prepared to participate in verifiable task decisions; it is not a replacement for the existing AEO task-level serviceability model. AEO means Agent Ecosystem Optimization in this research repository, not Answer Engine Optimization. See [Doubao Xiaodou and AEO](../../../AEO/02/doubao-xiaodou-aeo.en.md).

| Readiness dimension | Meaning |
|---|---|
| Entity-ready | Clear identity |
| Semantic-ready | Complete relevant meaning |
| Evidence-ready | Verifiable facts |
| Context-ready | Conditions and constraints |
| Commerce-ready | Genuine commercial entry |
| Action-ready | Lawful authorized subsequent action |

A route video does not replace current business hours or booking access. A recommended SKU is not enough if inventory and price are wrong. Actual authorization, execution, and fulfillment must be observed separately.

```mermaid
graph LR
    A["Content traffic competition"] --> B["AI visibility competition"]
    B --> C["Multimodal knowledge competition"]
    C --> D["Decision participation"]
    D --> E["Agent task serviceability"]
    E --> F["Fulfillment and long-term trust"]
```

Figure 15. Forward-looking evolution of enterprise capabilities from content competition to decision support, task serviceability, fulfillment, and trust. This is a research perspective, not a deterministic prediction.

## 18. Common misconceptions and limitations

| Claim | Research assessment |
|---|---|
| Viral video ensures Doubao recommendation | Separate mechanisms |
| Title keywords ensure video cards | Insufficient causal evidence |
| More spoken keywords always help | Prioritize factual meaning |
| No background music improves ranking | Testable, unverified |
| Subtitle must reproduce speech verbatim | Consistency and complementarity matter |
| Mentioning Doubao guarantees fast indexing | Unverified |
| Accurate comment response proves App indexing | Context and independent retrieval differ |
| Incorrect comment answer requires deletion | Diagnose source first |
| Video card equals citation | Separate observations |
| Repeated livestream keywords cause recommendations | Unverified |
| Account linking exposes all behavioral data | Follow authorization and official rules |
| Livestream entry proves real-time content ranking | Feasibility is not deployment |
| GEO replaces e-commerce operations | Visibility is not fulfillment |

The underlying indexing, reranking, and commercial matching mechanisms are not fully disclosed. Account, region, version, permissions, and time may affect results. Public model reports show capabilities but not production ranking. This article contains no new controlled App experiment data. MFC, proposed protocols, and metrics require larger-scale validation, including longitudinal multi-account tests, modality substitution, source localization, index timing, personalization, and separation of organic Douyin and Doubao visibility effects.

Prioritize measurement validity before optimization effects and incremental commercial impact:

| Research priority | Main question | Expected research output |
|---|---|---|
| 1. Observation validity | Can display, citation, fact support, and recommendation be distinguished reliably? | Annotation protocol, temporal evidence, inter-rater agreement records |
| 2. Cross-modal facts and retrieval | Does understanding transfer to independent retrieval, and which production treatments yield reproducible effects? | MFC review records, experiments A/B/D, repeated account and time observations |
| 3. Ecosystem diagnostics | Do comment interactions and livestream state affect independent visibility and commerce entries? | Experiments C/E, baselines, controls, availability records |
| 4. Commercial impact and transfer | Does visibility lift produce identifiable incremental business value, and can findings transfer to other platforms? | Transaction attribution, independent platform replication, scope limits |

Doubao and Douyin are a case study, not a universal platform mechanism. Validate inter-rater agreement and the relationship between MFC and factual accuracy before examining retrieval and recommendation associations. Personal-agent questions remain a connection to the existing AEO research, not a demonstrated execution mechanism in this article.

## 19. Conclusion

Doubao's integration with Douyin provides a commercially relevant case for multimodal GEO: video, product catalogs, store services, and dynamic livestream state may participate in user decisions, but retrieval, presentation, factual support, and transaction effects require separate evaluation.

This article makes three contributions. First, it proposes video-to-knowledge conversion and MFC content-quality assessment, connecting cross-modal facts, identity, evidence, and applicable conditions. Second, it extends CAMR's distinction between citation, absorption, mention, and recommendation with V0–V7 observation categories, five proposed experiments, and consistent measurement definitions. Third, it separates content governance, commerce entries, and realized incremental impact, connecting enterprise operations and asset readiness to existing AEO research.

These frameworks provide a starting point for empirical research; they do not demonstrate ranking gains from particular modalities, comment interaction, or keyword strategies. Enterprises should evaluate multimodal GEO through factual expression quality, reproducibility of independent retrieval, and identifiable commercial impact, rather than one-off card displays or unattributed sales.

---

## References and research materials

Online sources reviewed: December 7, 2026.

[1] Zimubang. *为了带货，豆包先开口了* [Doubao initiates commerce interactions]. The Paper, 2026-10-25. [Report](https://www.thepaper.cn/newsDetail_forward_34320637).

[2] Song Jianan. *豆包App灰测“豆包购物”：配有一级入口，与抖音商城直连* [Limited rollout of Doubao Shopping]. Jiemian News, 2026-11-24. [Report](https://www.jiemian.com/article/15366926.html).

[3] Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. *GEO: Generative Engine Optimization*. ACM KDD, 2024, pp. 5–16. [DOI: 10.1145/3637528.3671900](https://doi.org/10.1145/3637528.3671900); [arXiv:2311.09735](https://arxiv.org/abs/2311.09735).

[4] IT Home. *抖音回应“接入豆包”：相关能力测试中，希望为用户提供更丰富的 AI 服务*. 2025-03-05. [Report](https://www.ithome.com/0/835/438.htm).

[5] Phoenix Technology. *AI学习还是无限刷视频？豆包回应视频推送无法关闭争议*. 2025-08-25. [Report](https://tech.ifeng.com/c/8m6i6dU9OGb); [Related report](https://www.ithome.com/0/877/886.htm).

[6] Beijing Daily. *豆包购物，要来了*. 2026-11-25. [Report](https://news.bjd.com.cn/2026/11/25/12043359.shtml).

[7] Douyin. *Algorithm and model filing disclosure*. [Official disclosure](https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/douyin_agreement/70c3d13a-73cf-403a-8ecf-a16f70887c21.html).

[8] Doubao. *Shopping and wallet FAQ*. [Official documentation](https://lf9-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/grace_legal/Shopping-Payment-FAQ.html). Undated.

[9] ByteDance Seed. *Seed1.5-VL Technical Report*. 2025. [Official report](https://seed.bytedance.com/en/public_papers/seed1-5-vl-technical-report); [arXiv:2505.07062](https://arxiv.org/abs/2505.07062).

[10] ByteDance Seed. *Seed1.6-Embedding*. 2025. [Official technical article](https://seed.bytedance.com/zh/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched).

[11] ByteDance Seed. *Seed2.0 model overview*, including the upgraded Seed2.0 Lite. 2026. [Official documentation](https://seed.bytedance.com/zh/seed2/).

[12] ByteDance Seed. *SeedRealtime Audio-Visual Full-Duplex LLM Released: Toward Omni-Modal Natural Interaction*. 2026-08-05. [Official announcement](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction).

[13] Kriz, R., Sanders, K., Etter, D., Murray, K., Carpenter, C., Recknor, H., Guallar-Blasco, J., Martin, A., Yang, E., & Van Durme, B. *MultiVENT 2.0: A Massive Multilingual Benchmark for Event-Centric Video Retrieval*. CVPR, 2025, pp. 24149–24158. [DOI: 10.1109/CVPR52734.2025.02249](https://doi.org/10.1109/CVPR52734.2025.02249).

[14] Dela Rosa, K. *Smart Routing for Multimodal Video Retrieval: When to Search What*. ICCV Workshops, 2025, pp. 4177–4185. [arXiv:2507.13374](https://arxiv.org/abs/2507.13374).

[15] You, Q., Liang, H., Chen, M., Zeng, B., Qiang, M., Wong, Z., & Zhang, W. *FLARE: Full-Modality Long-Video Audiovisual Retrieval Benchmark with User-Simulated Queries*. 2026. [arXiv:2605.10228v2](https://arxiv.org/abs/2605.10228v2). Submitted 2026-05-11; revised 2026-11-18; arXiv record: accepted at NeurIPS 2026.

[16] Public Douyin user content. Dates not fully verified. [Indexed feedback](https://www.douyin.com/shipin/7629533294522238976); [reported use](https://www.douyin.com/video/7573514393821695097).

---

## About the author

Quinn (秋鲸) is a researcher in generative AI and intelligent commerce, focusing on AI, agent ecosystems, brand strategy, and intelligent growth.

GitHub: [QiujingQuinn](https://github.com/QiujingQuinn)

## Copyright

Copyright © 2026 Quinn (秋鲸). All Rights Reserved.

This article is original research by the author. Public access does not grant an open-source license. Please credit the author and link to the original when citing. Third-party research materials remain the property of their respective rights holders.
