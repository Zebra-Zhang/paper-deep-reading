# Evidence and Reasoning Rules

## Evidence hierarchy

Use sources in this order:

1. Paper body, figures, tables, equations, and appendices.
2. Official supplementary material, author code, released data, and project page.
3. Prior primary papers needed to verify background or comparison.
4. Secondary explanations only as orientation, never as sole support for technical claims.

Attach a location to important statements whenever possible. If pagination is unstable, cite section, figure, table, equation, or appendix identifiers.

## Interpretation discipline

Keep these categories separate:

- Author motivation: what the authors explicitly claim motivated the work.
- Reconstructed reasoning: a plausible path from prior evidence to the method.
- Mechanistic interpretation: why the method may work.
- Empirical observation: what the reported results actually show.
- Causal claim: what would require controlled evidence beyond correlation.

Use `INFERRED` for reconstructed reasoning and mechanistic interpretation unless directly established. A missing citation or unsuccessful search is not evidence of novelty.

## Mathematical explanation

Follow [markdown-output.md](markdown-output.md) for Markdown-safe math delimiters and file encoding. Preserve the paper's mathematical meaning while adapting delimiters to the target renderer.

For every important equation:

1. State its purpose in one sentence.
2. Define every symbol, tensor shape, index, domain, and assumption needed locally.
3. Translate the equation into plain language.
4. Connect it to the preceding and following equations.
5. Show intermediate steps when they follow from explicit definitions or standard identities.
6. Map the equation to an algorithmic operation or training/inference step.
7. Give a small numerical, geometric, or probabilistic example when useful.
8. State what would change if a key assumption were violated.

Do not invent a derivation that the paper does not support. Mark reconstructed steps `INFERRED`; mark irrecoverable gaps `UNKNOWN`.

## Experimental claim audit

For each central claim, record:

| Field | Requirement |
|---|---|
| Claim | Observable and specific |
| Necessary evidence | What would actually test the claim |
| Reported evidence | Exact experiment, figure, or table |
| Controls | Relevant baseline, ablation, matching, or randomization |
| Result | Direction and uncertainty, without exaggeration |
| Alternative explanation | Strongest remaining rival account |
| Verdict | Supported, partially supported, unsupported, or unknown |

Separate performance claims from mechanism, robustness, efficiency, generalization, and usability claims. One experiment rarely establishes all of them.

## Counterexample quality

A useful counterexample must target the fragile assumption rather than create arbitrary distribution shift. Specify:

- Which assumption is attacked.
- How the test changes only the relevant factor when feasible.
- Which baseline remains fair.
- What each competing hypothesis predicts.
- What observation would weaken or refute the paper's claim.

## One-week reproduction

Optimize for information gained per unit effort. Include:

- One decisive claim.
- Minimal viable dataset or subset.
- Paper method plus the strongest simple baseline and one relevant ablation.
- Fixed metric and success threshold.
- Compute, time, and dependency budget.
- Sanity checks and a stop rule.
- Expected artifacts: config, logs, seeds, table, and short verdict.

Do not promise exact reproduction when code, data, seeds, preprocessing, or hardware details are absent.

## Follow-up novelty test

Reject a follow-up idea if its only change is more scale, more modules, another dataset, a routine backbone swap, or a generic regularizer. Prefer a changed assumption, new causal mechanism, new supervision source, harder deployment constraint, or evidence that revises the accepted problem formulation.
