# Ginnungagap: Thinking in Thoughts, Not Words

- **Main point:** AI models should reason, and pass their reasoning to each other, in their own internal states, and turn it into words only at the end, when the whole line of thought can be seen.
- **Status:** Idea
- **Date:** 2026-12-18
- **Who did what:** An AI collaboration with me, John Whelan. First published on [LinkedIn](https://www.linkedin.com/pulse/ginnungagap-thinking-thoughts-words-john-whelan-ys84e/). Claude (Anthropic's AI model) drafted the afterword. I reviewed the page.

This is the technical proposal. [Ginnungagap's own page](README.md) explains it in plainer words and says what the first tests have found.

**A Research Proposal for Indexed Latent Working Memory and Hindsight Translation in Multi-Agent AI**  
**Author:** John Whelan  

## Executive Overview

Modern LLM agents and reasoning models are forced to deliberate in the exact same medium they use to speak. Inter-agent communication via text introduces **serialization loss**—stripping nuance, confidence, and competing branches—while strictly causal, left-to-right token decoding introduces **premature lexical commitment**, locking in early phrasing before global reasoning is tested.

**Ginnungagap** proposes **Indexed Latent Working Memory (ILWM)**, an end-to-end architecture that treats continuous working memory as the native medium of deliberation and reserves discrete language for boundary translation:

1. **Pre-load context** into working memory (prefill, bidirectional/prefix encoding, or latent compression) before reasoning starts.
2. **Reason in thoughts** across parallel runs or homogeneous agents using hidden-state snapshots, KV handoffs, or soft superposition.
3. **Index the thought web** into **Snapshot Blocks** (vector-DB-style chunking, centroids, deduplication, and 2D/keyed arrays) to contain drift and avoid RoPE timeline collisions.
4. **Translate with hindsight** after deliberation completes, letting a readout decoder inspect the trajectory or fused array for global coherence.

Two clarifications anchor the proposal:

- **Substrate vs. regime:** Hindsight readout does not require inventing a new physical tensor substrate—working memory remains hidden states—but it changes the *training regime* (conditioning, uncertainty representation, off-policy resilience, and credit assignment).
- **Data & supervision hierarchy:** Verifiable traces, synthetic/corrupted block pairs, and interaction telemetry (including optional audio prosody with sarcasm quarantine) serve different layers of the stack and must not be conflated.

## 1. Why Words Are a Poor Medium for Deliberation

Autoregressive language models inherited a human output bottleneck as an internal compute constraint:

- **Serialization loss across agents:** Projecting high-dimensional internal states into 1D token strings and re-encoding them discards unverbalized confidence, alternative hypotheses, and sub-symbolic structure.
- **Premature lexical commitment:** Committing to a token at step $t$ shapes every downstream state, often abandoning runner-up concepts that would have yielded stronger global structure.

Ginnungagap sits alongside recent latent-reasoning and KV-sharing efforts (such as Coconut, LatentMAS, LRAgent, and KV snapshot orchestration), aiming to unify pre-loaded context, non-verbal parallel deliberation, block indexing, 2D array fusion, and hindsight translation into one testable agenda.

## 2. End-to-End Pipeline: From Context to Hindsight Readout

```text
[Context]
   │  (Prefill / Bidirectional Prefix / Latent Compression)
   ▼
[Pre-Loaded Working Memory]
   │  (Parallel Runs / Homogeneous Agents / Soft Superposition)
   ▼
[Snapshot Block Store / 2D Keyed Array]  ──►  Retrieve, Deduplicate, Linearize
   │                                          ("Thought Web" -> "Thought String")
   ▼
[Hindsight Translation Decoder]  ──►  [Final Response]
```

### Stage 1: Context Pre-Loading

Separates ingestion from generation along a practical spectrum: parallel prefill and prefix caching as the baseline, bidirectional/prefix encoding where supported, and lightweight latent compression or memory injection for long contexts.

### Stage 2: Reasoning in Thoughts

Instead of collapsing every step to a vocabulary softmax, deliberation operates over:

- **Snapshot trajectories:** Continuous hidden states or layer-selected KV representations.
- **Soft superposition:** Weighted blends of candidate states to defer hard commitment at linear compute cost—balanced against semantic "muddiness" if left unanchored too long.
- **Parallel lattices & homogeneous sharing:** Shared KV caches or direct cross-attention among aligned agents to cut text round-trips.

### Stage 3: Snapshot Blocks ("Thought Web" -> "Thought String")

Raw snapshot streams degrade into drift, bloat, and ambiguous credit assignment. Borrowing vector-database intuition:

- Group adjacent states into **Snapshot Blocks** with summary/centroid keys for retrieval and routing.
- Prune or down-weight off-manifold or low-confidence blocks before translation.
- Linearize the queried, deduplicated **thought web** into a **thought string** (e.g., *premise -> evidence -> critique -> resolution*) for readout.

### Stage 4: Hindsight Translation

A decoupled readout pass inspects the completed trajectory or fused array—enabling global coherence, calibration, and consensus-style synthesis (conceptually closer to Minimum Bayes Risk over latent states than greedy local phrasing).

## 3. Multi-Agent Fusion via 2D / Keyed Memory Arrays

Flat concatenation breaks rotary positional encodings (such as RoPE) by conflating *sequence order* with *agent identity*. Representing fused memory as a keyed structure—conceptually indexed by `(agent_id, block_id)`—reframes fusion as indexing and pooling:

- **Cross-attention pooling & anchor alignment:** Map unequal-length branches onto shared sub-goals (*plan, evidence, critique*) before merging.
- **Tagged linearization:** Preserve explicit boundaries when feeding a flat decoder.
- **Fusion guardrails:** Cosine deduplication (against redundant derivations), confidence/quota weighting (against verbose-agent dominance), and learned routing (against destructive phase interference).

## 4. Training Regime & Data Hierarchy

Hindsight translation changes *how* models are supervised over hidden states:

| Dimension | Standard Next-Token LM Head | Hindsight / Block Translator |
| :--- | :--- | :--- |
| **Conditioning** | Local causal prefix up to $t$ | Full trajectory, retrieved blocks, or 2D array |
| **Uncertainty** | Single-step vocabulary softmax | Superposed or competing branch hypotheses |
| **Distribution** | Mostly on-policy teacher-forced states | Potentially off-policy, merged, or pruned blocks |
| **Credit Assignment** | Immediate predecessor | Which snapshot/block actually supported the answer |

### Dual-Mode Curriculum

1. **Aligned warm-start:** Standard supervision plus auxiliary state/KV distillation targets.
2. **Annealed latent rollouts:** Gradually replace visible reasoning tokens with latent blocks while supervising outputs.
3. **Multi-agent / off-policy optimization:** Jointly train routing, selection, and readout via soft weights or verifier/consensus RL, with block-dropout and shuffling for order resilience.

### Three-Layer Data Stack (and Label Hygiene)

- **Verifiable process traces** (code, math, tool use, counterfactual branches): Train reasoning validity and teach the indexer what to prune.
- **Synthetic / corrupted block pairs:** Teach centroid fidelity, deduplication, abstention, and conflict surfacing.
- **Turn- & session-level interaction data:** Noisy gold for readout, pacing, and calibration—requiring pairwise/group preferences, delayed credit assignment, and anti-sycophancy checks.

### Affective & Paralinguistic Telemetry (Gated to Stage 4)

Interaction signals—typing cadence, reply latency, revisions, and audio prosody/inflection—can enrich *delivery and pacing* without serving as truth rewards for reasoning blocks. **Sarcasm is a prime failure mode:** high-energy prosody can invert reward correlations during dataset prep. Candidate hygiene is to quarantine prosody-score mismatches (using follow-up turn dynamics and explicit conflict flags) rather than correlating raw excitement with quality scores.

## 5. Risks, Failure Modes & Open Research Questions

Ginnungagap treats several feasibility questions as explicit research topics with initial hypotheses rather than settled claims:

- **Cross-agent geometry:** Minor divergence (adapters, quantization, RL drift) can rotate latent subspaces. *Initial hypothesis:* Start with shared-base/homogeneous agents; test lightweight projection or calibration adapters before heterogeneous sharing.
- **Re-indexing & positional alignment:** Attaching 2D structure without breaking RoPE. *Initial hypothesis:* Keep local positional encodings inside blocks; express `(agent_id, block_id)` via metadata keys, routing heads, or cross-attention.
- **Credit assignment across blocks:** VRAM spikes or high-variance RL across long rollouts. *Initial hypothesis:* Bounded gradient windows, block stop-grads, soft routing, and verifier/consensus RL—validated with zero/shuffle ablations against shortcut learning.
- **Block granularity & centroid fidelity:** Balancing compact keys against branch payloads. *Initial hypothesis:* Keyed pointers with bounded payloads (summary keys for indexing, selective KV for readout, eviction policies).
- **Causal pre-loading:** Avoiding encoder/decoder mismatch. *Initial hypothesis:* Benchmark a spectrum from parallel prefill and prefix caching to lightweight compaction tokens.
- **Safety, auditability & affective telemetry:** Non-verbal oversight and noisy/private signals. *Initial hypothesis:* Centroid/probe inspection plus gated, sarcasm-quarantined Stage-4 cues.

Additional operational risks include reward hacking/shorthand collapse (mitigated via calibration and instruction checks) and unrolled compute overhead (mitigated via checkpointing, truncated BPTT, and layer-selective KV sharing).

## 6. Minimal Experimental Roadmap

1. **Latency & fidelity baseline:** Text messaging vs. structured blackboards vs. KV/snapshot handoffs on multi-hop tasks.
2. **Granularity sweep:** Snapshot Block sizes with and without centroid deduplication.
3. **Array fusion vs. concatenation:** 2D keyed arrays + pooling vs. flat RoPE concatenation on divergent branches.
4. **Hindsight readout ablation:** Dual-mode latent + hindsight decoding vs. CoT and latent-only baselines under matched compute.

## Afterword, December 2026

Since then I've looked harder at earlier work. Most of the separate parts have been published by others, usually in a narrower form. My searches found no single system that joins them all.

My own first tests also count against one part. When several possibilities were blended into one point, the model could hardly use them. Kept as [separate points](separate-points.md), it could.
