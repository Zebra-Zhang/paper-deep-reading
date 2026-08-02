# Markdown Output Compatibility

Apply these rules whenever the report is displayed as Markdown or saved as a `.md` file.

## Encoding

- Write UTF-8 text without a byte-order mark.
- Read source text using an explicitly declared encoding when possible.
- Never repair undecodable bytes with replacement characters. Stop and recover the source encoding instead.
- Reject Unicode replacement characters (`U+FFFD`), NUL bytes, and obvious mojibake markers before delivery.

## Mathematics

Use dollar delimiters because they render consistently in Codex and common GitHub-style Markdown viewers.

Inline mathematics:

```markdown
节点表示为 $x_v \in \mathbb{R}^d$。
```

Display mathematics:

```markdown
$$
\mathcal{L}=\sum_{i=1}^{N}\lVert y_i-\hat{y}_i\rVert_2^2.
$$
```

For multiple aligned lines:

```markdown
$$
\begin{aligned}
B_t &= W_B\phi_t, \\
C_t &= W_C\phi_t, \\
\Delta_t &= \operatorname{softplus}(W_\Delta\phi_t).
\end{aligned}
$$
```

Enforce all of the following:

- Put each display `$$` delimiter on its own line, with a blank line before and after the block.
- Use `$...$` for inline math. Keep one inline expression on one physical line.
- Never use `\(`, `\)`, `\[`, or `\]` as delimiters.
- Never use a line containing only `[` or `]` to delimit mathematics.
- Do not place equations in fenced code blocks unless demonstrating literal Markdown syntax.
- Keep LaTeX commands inside math delimiters; do not leave `\frac`, `\phi`, `\mathbb`, or similar commands in prose.
- Use `\text{...}` for short natural-language labels inside equations.
- Escape literal currency dollar signs as `\$` outside mathematics.
- Keep braces balanced and define every symbol near first use.

## Source fidelity

- Transcribe equations from the paper or official source before simplifying them.
- Preserve subscripts, superscripts, hats, bold symbols, indices, and operator grouping.
- Mark a reconstructed equation or missing intermediate step `INFERRED`.
- If OCR makes a symbol uncertain, show the uncertain token explicitly and cite the source location; do not guess silently.

## Tables and code

- Keep formulas in table cells short and inline. Move long equations below the table as display math.
- Fence executable code with a language identifier.
- Do not use code fences as a workaround for broken math rendering.

## Pre-delivery check

When the report exists as a file, run:

```text
python scripts/validate_markdown.py path/to/report.md
```

Fix every error. A successful run prints `Markdown validation passed`.
