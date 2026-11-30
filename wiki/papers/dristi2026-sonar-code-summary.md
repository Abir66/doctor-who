---
title: "SONAR: Task-Aware Code Summary Evaluation for LLM Consumers Without References"
authors: ["Simantika Bhattacharjee Dristi", "Matthew B. Dwyer"]
venue: arXiv
year: 2026
arxiv: https://arxiv.org/abs/2608.04195
doi:
url: https://arxiv.org/pdf/2608.04195
pdf: raw/papers/dristi2026-sonar-code-summary.pdf
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[llm-evaluation]]"]
updated: 2026-11-10
---

# SONAR: Task-Aware Code Summary Evaluation for LLM Consumers Without References

**Authors:** Simantika Bhattacharjee Dristi, Matthew B. Dwyer
**Published:** arXiv (preprint), 2026 · [arXiv](https://arxiv.org/abs/2608.04195) · [where I got it](https://arxiv.org/pdf/2608.04195)
**Read:** full paper

## Abstract
> Source code summaries have traditionally been evaluated from a human developer's perspective, with quality determined by how closely they resemble developer-written references and how well they align with human preferences. But this overlooks a growing reality: LLM-based tools and agents increasingly consume code summaries as inputs for software engineering (SE) tasks, and what makes a summary useful for a consuming agent on a task remains largely unexplored. To bridge this gap, we propose SONAR, a reference-free framework that evaluates source code summaries along four dimensions: Correctness, Abstraction, Conciseness, and Fluency. Rather than optimizing for a pre-written "gold standard", SONAR introduces a novel code regeneration-based approach that uses a summary to regenerate code and leverages that reconstruction as a quality signal of the summary. This provides an empirical grounding that requires neither a reference summary nor the subjective judgment of humans or LLMs. We evaluate SONAR's dimensions on their ability to influence LLM performance across four downstream SE tasks. We find that Correctness, followed by Abstraction, significantly correlates with LLM performance, with correlations up to 14X higher than the best baseline. Conciseness and Fluency, though widely valued by human developers, remain mostly insignificant to an LLM consumer, suggesting that what makes a summary useful is task- and consumer-dependent. Through a large-scale evaluation of 11 popular LLMs using SONAR, we further identify the strengths and weaknesses of different models across each quality dimension, while offering insights to facilitate future research on task-aware summarization.

## Summary

### The problem
A *code summary* is a short plain-English description of what a piece of code does. LLMs now write many of them. Until now, people judged these summaries by asking whether a human developer would like them. Two methods dominate. One compares the summary to a developer-written reference using word-overlap scores such as BLEU, ROUGE and METEOR. The other asks a person, or another LLM, to rate it.

The authors see two problems. First, developer-written documentation is often incomplete or vague, so matching it is a weak goal. Second, the readers of summaries are changing. LLM tools and agents now take summaries as input for jobs like translating code, writing tests or searching for code. Nobody had checked what makes a summary useful to such a reader.

### What they did
They define four quality dimensions: Correctness (does it describe the real behavior), Abstraction (does it avoid low-level implementation detail), Conciseness (no redundant text) and Fluency (natural, readable language). They build SONAR, a tool that scores each dimension from 0 to 1 using only the code and its summary. It needs no reference and no LLM judge.

The central trick is "regenerate, then evaluate". A separate code-writing LLM gets the summary plus the function signature and imports, and writes the code again. The new code is then used as evidence about the summary.

- **Correctness.** Run the original and the regenerated function on many automatically generated inputs (*differential fuzzing*: feeding both programs the same random inputs and comparing outputs). The score is the share of inputs where the outputs match. This builds on the authors' earlier work.
- **Abstraction.** Regenerate 9 versions (3 LLMs, 3 samples each). Tell the generators to keep any implementation detail the summary states. Measure how different the 9 versions are, using code structure graphs (Joern's *code property graphs*, which capture syntax, control flow and data flow) and shared tokens. A summary that says "use enumerate with idx2" produces near-identical code. A summary that says "true if any two elements are closer than the threshold" produces varied code. More variety means a higher Abstraction score.
- **Conciseness.** Ask an LLM to compress the summary 3 times. Check whether code regenerated from the compressed text still behaves the same. The more it can shrink without changing behavior, the more redundant the original, so the lower the score.
- **Fluency.** The inverse of GPT-2 perplexity (how "surprised" a language model is by the text). This follows earlier work.

Data: 500 Python functions from HumanEval, MBPP, BigCodeBench and The Vault. They chose benchmarks over classic summarization datasets because the code must be runnable. Eleven LLMs, from Gemini 2.5 Flash and Kimi K2.5 down to Phi-3.5 Mini and CodeT5, wrote summaries with three prompts: plain, "dimension-aware" (told the four qualities) and few-shot (two examples).

To test SONAR, they ran four experiments (RQ1 to RQ4).
1. Agreement with humans. Two authors labelled which of two summaries was better on each dimension, and only unanimous labels were kept (84 to 89 pairs per dimension). The baselines were Gemini 3.1 Pro and Claude Opus 4.8 acting as judges.
2. Correlation with LLM performance. Four tasks used the summaries as input: cross-language code retrieval (Python summary to Java code), Python-to-Java translation, code optimization and test oracle generation (writing assertions). They used Spearman rank correlation, which checks whether higher scores go with higher task results. Baselines were BLEU-4, METEOR, ROUGE-L, BLEURT and BERTScore.
3. A comparison of the 11 LLMs as summarizers.
4. A check that swapping the LLM inside SONAR changes little.

### What they found
- **Agreement.** SONAR agreed with the human labels 90% of the time overall (96% Correctness, 87% Abstraction, 87% Conciseness). The best LLM judge reached 72%. Claude Opus 4.8 scored 72% overall. Gemini 3.1 Pro scored 63%. The gap was biggest for Correctness (96% against 60% at best), where the LLM judges cannot run any code.
- **Different tasks want different dimensions.** Correctness predicted success for translation accuracy (correlation 0.41), optimization correctness (0.59) and test oracle success (0.41). In odds terms, one standard deviation more Correctness made a correct translation 1.9 times as likely and a correct optimization 2.6 times as likely. Abstraction was the only significant predictor for retrieval (0.18). It also predicted more diverse translations (0.28). For test oracle generation, Abstraction correlated negatively (-0.21), probably because that task needs source-specific details.
- **Versus baselines.** The summary says SONAR's signal was 1.3 to 14 times that of the best baseline. The strongest baselines reached only about 0.1 to 0.2. For test oracles SONAR beat the best baseline by 105%.
- **Conciseness and Fluency barely mattered** to the LLM consumers, although human developers value them. The authors suggest long context windows and wide training make LLMs tolerant of wordy or clumsy text. Controlling for the other dimensions (partial correlations) left nearly all findings unchanged.
- **Model comparison.** No LLM wins everywhere. Most models score low on Abstraction (0.25 to 0.50) and high on Correctness (0.75 to 1.0). Tiny Phi-3.5 Mini matched frontier models on Correctness (0.82, against 0.88 for Gemini). Gemini and Kimi tended to narrate the code step by step, which helps Correctness but hurts Abstraction and Fluency. CodeT5 was the most abstract but the least correct.
- **Prompting.** Telling the summarizer which dimensions to aim for, or giving examples, raised Abstraction by up to about 10 points and Conciseness by up to about 6, with no training. Correctness stayed the same.
- **Robustness.** Replacing the generator or compressor with Qwen2.5-Coder-32B or OLMo-32B gave scores within 0.04 to 0.06 and rank correlations of 0.88 to 0.94 with the original.

### Limits
- Python functions only. The authors say the idea should carry to other languages but have not shown it.
- Downstream tasks used only HumanEval and MBPP, which are small, simple benchmarks, with 50 functions sampled from each. Task sample sizes ranged from about 1,000 to 2,000 summaries.
- The summaries are all LLM-written. Human-written ones were not tested.
- The human check uses only two annotators, who are the authors, and a few dozen pairs per dimension.
- Correlations are moderate. The scores are a proxy built on LLM and fuzzer output, so non-determinism and noise remain.
- The SIDE reference-free baseline could not be run, because it is trained for Java.
- Fluency and Conciseness may still matter for human readers. Humans were not studied here.

## Why it matters to me
This is LLM evaluation applied to software engineering, from Dwyer's group, with an execution-based method in place of LLM-as-judge. It fits my evaluation angle in [[llm-evaluation]] and [[ai-for-software-engineering]]. Nothing direct in my work pages.
