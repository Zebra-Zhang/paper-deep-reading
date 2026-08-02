# Paper Deep Reading

一个面向 Codex 的证据驱动论文精读 Skill。

`paper-deep-reading` 不按章节机械总结论文，而是重建论文完整的科学逻辑：研究问题为什么重要、已有方法为什么不足、作者如何可能从既有知识走到核心 idea、方法和数学如何工作、实验是否真正支持 claim，以及论文最容易在哪个假设上失效。

## 核心能力

- 明确定义研究问题、任务边界、输入、输出、约束和评价目标
- 审查已有工作解决了什么，以及论文声称的 gap 是否站得住
- 在不预设论文贡献的前提下重建作者的思考路径
- 用直觉和真实例子解释端到端方法 pipeline
- 从基础概念开始解释公式、符号、推导和实现对应关系
- 建立 `claim -> experiment -> evidence -> alternative explanation` 映射
- 区分论文明确陈述、已验证证据、合理推断和未知信息
- 找出论文最脆弱的假设并设计公平反例
- 规划一周内可执行的最小复现实验
- 从 limitation 和真实需求出发提出非增量 follow-up idea
- 使用兼容 Codex/GitHub Markdown 的数学定界符，并在写盘后检查 UTF-8 与公式完整性

## 精读报告结构

完整报告固定包含以下部分，便于跨论文对比：

0. 阅读契约与证据完整度
1. 研究问题、重要性和价值
2. 已有研究与尚未解决的不足
3. 作者在提出方法前的思路重建
4. 核心 intuition
5. 具体方法与端到端真实示例
6. 数学基础、推导和实现映射
7. 实验如何验证方法与 claims
8. 论文 takeaways
9. 最脆弱的假设
10. 一周最小复现计划
11. 反对论文时可以设计的反例
12. 非增量 follow-up research idea

报告最后还会给出 Evidence Ledger 和可能改变结论的未解决问题。

## 证据标签

Skill 在输出中使用以下标签，避免把流畅表达误当成事实：

| 标签 | 含义 |
|---|---|
| `EXPLICIT` | 论文直接陈述或展示 |
| `VERIFIED` | 已通过论文、补充材料、代码、数据或可靠一手来源核实 |
| `INFERRED` | 有证据支持的分析或思路重建，但不是论文明确事实 |
| `PROVISIONAL` | 暂时合理，仍需要额外证据 |
| `UNKNOWN` | 来源未提供或尚未建立 |

## 安装

### Windows：安装到 Codex 默认目录

```powershell
git clone https://github.com/Zebra-Zhang/paper-deep-reading.git `
  "$env:USERPROFILE\.codex\skills\paper-deep-reading"
```

### Windows：源码放在其他磁盘并创建 Junction

```powershell
git clone https://github.com/Zebra-Zhang/paper-deep-reading.git `
  E:\skills\paper-deep-reading

New-Item -ItemType Junction `
  -Path "$env:USERPROFILE\.codex\skills\paper-deep-reading" `
  -Target E:\skills\paper-deep-reading
```

### macOS / Linux

```bash
git clone https://github.com/Zebra-Zhang/paper-deep-reading.git \
  ~/.codex/skills/paper-deep-reading
```

安装后完全退出并重新打开 Codex，然后新建任务。

## 使用方法

在 Codex 中显式调用：

```text
使用 $paper-deep-reading 精读这篇论文，重点解释作者思路、
数学推导、实验逻辑和最脆弱假设。
```

把完整论文 PDF、论文链接、DOI 或正文材料一起提供。完整 PDF 和补充材料越齐全，结论越可靠。

### 一次性完整报告

```text
使用 $paper-deep-reading 的 synthesize 模式精读这篇论文。
输出完整的 12 部分报告，所有关键判断标注证据状态，
并给出一周最小复现、反例和非增量 follow-up idea。
```

### 互动教学模式

```text
使用 $paper-deep-reading 的 guided 模式带我精读这篇论文。
先判断我最需要补充的背景，每轮只解释一个关键问题，
数学部分从基础概念和符号开始。
```

### 只审查论文最薄弱的部分

```text
使用 $paper-deep-reading 审查这篇论文的核心 claim。
找出最脆弱假设、最强替代解释，并设计一个公平反例。
```

## 设计原则

- 论文原文、作者 claim、实验观察和分析者解释必须分开
- 重要结论尽可能定位到页码、章节、图、表、公式或附录
- 不因为检索不到相关工作就宣称论文具有新颖性
- 不把总体指标提升直接解释为机制被证明
- 不虚构缺失的公式步骤、实验设置、结果或作者动机
- follow-up idea 必须改变问题假设、机制、监督信号、评价范式或可部署能力，而不是简单堆模块

## 仓库结构

```text
paper-deep-reading/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
    ├── evidence-rules.md
    ├── markdown-output.md
    └── report-schema.md
└── scripts/
    └── validate-markdown.py
```

- `SKILL.md`：核心执行流程和质量门槛
- `agents/openai.yaml`：Codex 技能菜单元数据
- `references/evidence-rules.md`：证据、数学、实验、反证和复现规则
- `references/markdown-output.md`：UTF-8、Markdown 数学格式和交付前检查规则
- `references/report-schema.md`：固定的论文精读报告结构
- `scripts/validate-markdown.py`：检测乱码、错误数学定界符和未闭合公式

## Markdown 公式显示异常

本 Skill 强制使用 `$...$` 表示行内公式，使用独占一行的 `$$` 表示块级公式，不使用 `\(...\)` 或 `\[...\]`。保存报告后可以手动检查：

```powershell
python scripts/validate_markdown.py path\to\report.md
```

出现 `Markdown validation passed` 才表示编码和数学定界符检查通过。

## 适用范围

适用于 AI、计算机科学、数据驱动科学和工程方法类论文。对于只提供摘要或截图的情况，Skill 会明确限制，不会把缺失的全文信息自动补成事实。
