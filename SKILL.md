---
name: paper-deep-reading
description: Deep-read and critically reconstruct academic papers into evidence-grounded Chinese or English reports covering the research problem, prior limitations, pre-method author reasoning, core intuition, end-to-end pipeline, mathematical derivation, claim-to-experiment logic, takeaways, fragile assumptions, one-week minimal reproduction, adversarial counterexamples, and non-incremental follow-up ideas. Use when the user asks to 精读论文、深度解读论文、重建作者思路、解释论文数学与方法、审查实验 claim、找论文弱点、设计最小复现、提出反例或基于 limitation 形成后续研究 idea.
---

# Paper Deep Reading

Produce an auditable reconstruction of a paper rather than a section-by-section summary. Explain why the work exists, how its idea follows from pre-existing knowledge, what evidence supports each claim, and where the argument could fail.

## Select the mode

Use `synthesize` by default when the full paper is available and the user wants one report. Use `guided` when the source is incomplete, the mathematics is unusually dense, or the user wants interactive teaching. State the mode, source, output language, and evidence completeness in one short line.

## Acquire and ground the source

1. Read the full paper when available, including appendices, figures, tables, captions, and supplementary material relevant to major claims.
2. If only an abstract, screenshot, excerpt, DOI, or URL is supplied, state the limitation and obtain legitimate full text when tools and access permit.
3. Prefer the paper itself and its official supplementary material for claims about the work. Use prior papers only for background, novelty, and comparison.
4. Cite page, section, figure, table, equation, or appendix locations whenever the source format exposes them.
5. Never infer absent experimental details, results, motivations, or mathematical steps as facts.

Read [evidence-rules.md](references/evidence-rules.md) before analyzing the paper.

## Build the reconstruction

### 1. Establish the problem and value

Define the task, setting, inputs, outputs, constraints, and evaluation target. Explain the practical or scientific consequence of the problem and the value created by solving it. Separate broad background from the paper's precise research question.

### 2. Locate the unresolved gap

Determine what had already been solved before this paper and why the remaining issue persisted. Compare assumptions, failure modes, data regimes, objectives, and evidence rather than repeating the related-work narrative. Treat novelty as unverified unless checked against relevant prior work.

### 3. Reconstruct the pre-method reasoning

Do not use the paper's proposed contribution as a premise. Starting only from prior knowledge, observed failure modes, empirical patterns, and cited inspiration, reconstruct a plausible reasoning path:

`observation -> failure -> cause hypothesis -> required capability -> design principle`

Label this reconstruction as interpretation unless the authors explicitly state it. Explain where other reasonable researchers might choose a different path.

### 4. Explain intuition and pipeline

State the core intuition in plain language before terminology. Then trace one concrete example through:

`input -> representation or preprocessing -> main operations -> objective or decision rule -> output`

For each component, explain what information it consumes, what transformation it performs, why it is needed, and which claim it supports.

### 5. Explain the mathematics

Use the procedure in [evidence-rules.md](references/evidence-rules.md). Define every symbol, connect each equation to an algorithmic step, restore only derivation steps justified by standard identities or explicit assumptions, and mark unsupported reconstruction. If the paper has no meaningful derivation, say so and continue.

### 6. Audit claims through experiments

Build a claim-evidence map. For each major claim, identify the comparison, ablation, diagnostic, stress test, qualitative evidence, or statistical analysis intended to test it. Summarize:

`question -> experimental design -> observed answer -> remaining alternative explanation`

Do not equate a higher aggregate metric with proof of the claimed mechanism.

### 7. Attack and operationalize

Identify the most fragile assumption: the single assumption whose failure most weakens the method or interpretation. Design a fair counterexample with a causal rationale, expected observation, and decision criterion. Then define a one-week minimum reproduction that tests one decisive claim with the smallest defensible dataset, baseline set, metric, compute budget, and stop rule.

### 8. Derive a follow-up idea

Start from a verified limitation, unmet need, or boundary condition. Propose a non-incremental follow-up only when it changes a task assumption, mechanism, learning signal, evaluation regime, or deployable capability. Express:

`limitation -> unmet need -> new hypothesis -> method direction -> decisive evidence -> falsifier`

Do not disguise module stacking, parameter scaling, or routine dataset transfer as novelty.

## Produce the report

Read [report-schema.md](references/report-schema.md) and follow all 12 sections. Keep the main line concise, but expand mathematical and experimental explanations when necessary for understanding. End with an evidence ledger and a short list of unresolved questions.

Read [markdown-output.md](references/markdown-output.md) before emitting or saving Markdown. Use `$...$` for inline mathematics and standalone `$$` lines for display mathematics. Never use `\\(...\\)`, `\\[...\\]`, or bare `[` / `]` lines as math delimiters. Save `.md` files as UTF-8. When a report is written to disk, run `python scripts/validate_markdown.py <report.md>` and fix every reported error before delivery.

Use these status labels throughout:

- `EXPLICIT`: directly stated or shown in the paper.
- `VERIFIED`: checked against the paper, supplement, code, data, or a reliable primary source.
- `INFERRED`: a reasoned interpretation supported by available evidence.
- `PROVISIONAL`: plausible but requiring additional evidence.
- `UNKNOWN`: unavailable or not established.

## Enforce quality gates

- Cover the complete reasoning chain, not merely the paper's section order.
- Distinguish author claims, observed results, and your interpretation.
- Bind every major conclusion to a source location or status label.
- Explain at least one real example through the full pipeline.
- Name the strongest alternative explanation for central experimental evidence.
- Make the fragile assumption, reproduction target, counterexample, and follow-up falsifiable.
- Verify Markdown encoding and math delimiters before delivering a saved report.
- Report missing information plainly; never repair the paper by inventing details.
