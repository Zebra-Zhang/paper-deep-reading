# Paper Deep Reading Report Schema

Follow this order. Preserve section numbers so users can compare reports across papers.

## 0. Reading contract

- Paper identity and version
- Source materials actually read
- Mode and output language
- Evidence completeness and known access limitations
- One-sentence maturity verdict

## 1. Research problem, importance, and value

- Exact problem and task contract
- Why it matters
- Scientific, technical, or practical value
- What success would make possible

## 2. What existed before and why it was insufficient

- Previously solved parts
- Closest approaches and assumptions
- Persistent failure mode
- Defensible gap, with evidence status

## 3. Pre-method author reasoning reconstruction

Reconstruct without assuming the proposed contribution:

`existing knowledge -> observation -> failure -> likely cause -> required capability -> design principle`

Label explicit author statements separately from inferred reconstruction.

## 4. Core intuition

- One-sentence essence
- Plain-language explanation
- Why the idea might work
- Where the intuition may break

## 5. Concrete method and end-to-end example

- Input
- Preprocessing or representation
- Ordered processing stages
- Objective, decision rule, or optimization
- Output
- One realistic example traced through every stage
- Component-to-claim mapping

## 6. Mathematical foundation and derivation

- Required background from first principles
- Symbol table
- Equation-by-equation derivation or explanation
- Intuition behind the mathematics
- Mapping from equations to implementation
- Explicit statement when no substantive derivation exists

## 7. How experiments test method and claims

For each major question:

`problem raised -> experiment designed -> result observed -> answer supported -> alternative explanation remaining`

Include a compact claim-evidence table.

## 8. Takeaways

- Three to seven durable insights
- What the paper establishes
- What it suggests but does not establish
- What a researcher should remember six months later

## 9. Most fragile assumption

- Single most consequential assumption
- Why the method depends on it
- Evidence for and against it
- Expected failure signature

## 10. One-week minimum reproduction

- One decisive target
- Minimal setup, dataset, method, baselines, and metric
- Daily execution outline
- Compute and dependency budget
- Success, failure, and stop criteria
- Reproducibility risks

## 11. Adversarial counterexample

- Claim being challenged
- Counterexample construction
- Controlled factor and fair comparison
- Predictions under competing explanations
- Observation that would weaken or refute the claim

## 12. Non-incremental follow-up idea

- Verified limitation or unmet need
- New research question
- Core hypothesis
- Why this is not an incremental extension
- Candidate method direction
- Decisive experiment and falsifier
- Feasibility and highest risk

## Evidence ledger

List central conclusions with:

`conclusion | status | source location | confidence | missing evidence`

## Unresolved questions

End with only questions whose answers could materially change the interpretation, reproduction plan, or follow-up idea.
