---
title: "What Survives the Next Model? Benchmarking LLM-Based Techniques Against Single-Prompts"
authors: ["Nahian Salsabil", "Joy Saha", "Simantika Bhattacharjee Dristi", "Nicholas Phair", "Nusrat Jahan Mozumder", "Matthew B. Dwyer", "Sebastian Elbaum"]
venue: arXiv
year: 2026
arxiv: https://arxiv.org/abs/2609.00468
doi: https://doi.org/10.48550/arXiv.2609.00468
url: https://arxiv.org/pdf/2609.00468
pdf: raw/papers/salsabil2026-what-survives-next-model.pdf
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]", "[[sebastian-elbaum-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[llm-evaluation]]"]
updated: 2026-11-10
---

# What Survives the Next Model? Benchmarking LLM-Based Techniques Against Single-Prompts

**Authors:** Nahian Salsabil, Joy Saha, Simantika Bhattacharjee Dristi, Nicholas Phair, Nusrat Jahan Mozumder, Matthew B. Dwyer, Sebastian Elbaum
**Published:** arXiv (cs.SE), 2026 · [arXiv](https://arxiv.org/abs/2609.00468) · [DOI](https://doi.org/10.48550/arXiv.2609.00468) · [where I got it](https://arxiv.org/pdf/2609.00468)
**Read:** full paper

## Abstract
> The software engineering research community has enthusiastically embraced the integration of Large Language Models (LLMs) into complex techniques to solve a wide variety of tasks. However, the extent to which this investment is strategic remains unclear, as the native capabilities of successive frontier model generations can rapidly render existing techniques obsolete. To assess this research investment, we analyze 35 LLM-based technique papers from ICSE 2026. We evaluate whether their complex tools can be outperformed by the simplest possible alternative: a single, automatically generated prompt executed on a newer generation model, without any iterative refinement. We find that for between 37% and 63% papers, a newer model with a single prompt natively outperforms the heavily engineered tooling proposed just a year prior. We identify that constructive techniques like code generation or repair are more amenable to substitution by a single-prompt. We also identify a surviving set of papers relying on strategies that provide additional insights to the model where newer LLMs will amplify the proposed technique. Our findings raise questions about the proposition of techniques designed as workarounds for model deficits and the need to focus on enduring challenges that scale synergistically with future model generations.

## Summary

### The problem
Many software engineering (SE) papers now build elaborate tools around a *large language model* (LLM, an AI model that reads and writes text and code). These tools use multiple AI "agents", feedback loops, search steps and hand-written workarounds for what the model gets wrong. The worry here is that each new model generation can do natively what those workarounds were added for. Then the tool becomes obsolete soon after it is published.

The authors give an example. AutoVerus (October 2025) was a complex system for getting LLMs to write proofs that Rust code is correct. Two months later a new Rust verification benchmark came out. AutoVerus solved 20% of it, while a newer model (Claude Sonnet 4.5) given one plain prompt solved 81%. They cite the "bitter lesson" from AI research: hand-built tricks tend to lose to more scale. They ask how widespread this is in SE research.

### What they did
1. **Picking papers.** They started with all 321 ICSE 2026 research-track papers (ICSE is the main SE conference). They dropped papers that were not about an automated technique (such as surveys or human studies), papers with no LLM, and papers without public artifacts. They also dropped papers needing manual grading, special software, or huge inputs that would cost too much to run. This left 47 papers, and they randomly picked 35.
2. **The "single-prompt" baseline.** For each paper, a meta-prompt (a prompt that writes other prompts) read the paper and produced a prompt for one LLM call. The prompt has a role, task, input and output format, and a few example input/output pairs taken from the paper's own dataset. There was no iteration, no tool use and no execution loop. They tuned the meta-prompt on 5 calibration papers, and only checked the structure of the prompts, not how well they performed.
3. **Two prompt types.** The *black-box* prompt (Pb) says only what the task is. The *white-box* prompt (Pw) also includes the paper's method as step-by-step guidance.
4. **The model.** They used Claude Sonnet 4.6 (February 2026). It was deliberately a "trailing-edge" model, since newer and stronger ones had already come out during the study.
5. **Running and scoring.** They ran each prompt on the same inputs as the original paper. They scored the output with the original paper's own metric. Each paper got a budget of $15, so large datasets were randomly sampled. 15 papers were run in full, 16 were covered 10% to 70%, and 4 only 5% to 7%. For each paper the result was labelled better, worse or mixed than the original tool.

### What they found
- **RQ1: how often does one prompt win?** For 13 papers the single prompt consistently beat the original technique, and for 9 more the results were mixed. That is 37% to 63% of the 35 papers, depending on whether mixed results count. These papers were published less than six months earlier. For most replaceable techniques the "half-life" is under a year.
- **RQ2: which techniques are easy to replace?**
  - Code generation was the easiest. The single prompt won on 6 of 9 papers, with 1 mixed. In one paper it reached 78.85% pass@1 (the share of problems solved on the first try) versus 61.9% for the original technique. The single prompt beat every technique evaluated on HumanEval, an old and widely used code benchmark.
  - Program repair came next. The single prompt won on 3 of 6 papers, with 2 mixed. One paper used a three-agent repair workflow and was still beaten.
  - By strategy, techniques built on "search and selection" were all beaten (3 of 3). Of nine "structured reasoning" papers, 5 were beaten and 3 were mixed.
  - Hard to replace: bug finding, impact analysis (finding what a code change affects), and turning requirements into formal logic. Techniques built on domain-specific processing (4 of 5 not beaten) or knowledge grounding (feeding the model project-specific knowledge; only 1 of 8 clearly beaten) also held up. These tools add information the model does not have, so a better model helps them. The authors suggest that a simple execution loop or tool access could close much of the remaining gap.
- **RQ3: does giving the paper's method help?** Mostly not. The black-box prompt beat the white-box one in 14 papers, the white-box won in 12, and 9 were mixed. The white-box prompt used about 80% more tokens (small pieces of text the model reads) and cost about 15% more ($7.5 versus $6.5 per paper). The authors guess the extra steps distract the model when it cannot actually run the tools they describe, such as static analysis or a fuzzer. Feedback-and-validation papers were the one group where the method text slightly helped.

The conclusion is that SE research built as workarounds for today's model weaknesses ages fast. Work that adds structure, domain processing or richer context should keep its value as models improve.

### Limits
- Only 35 papers from one conference, picked from the 47 that had usable artifacts. The sample is small, so no statistical tests were run and the findings are called trends.
- The replication is best-effort across 35 research groups' setups. The grouping of papers by task and strategy is the authors' own and coarse. Better/worse/mixed hides how large the differences are.
- The budget limit meant some datasets were only partly run. Papers needing huge inputs were excluded.
- Benchmark leakage (models having seen the test data in training) could inflate the single-prompt scores. Only one model family (Claude Sonnet 4.6) was used, and no agents or tools were tested.
- The prompts were generated automatically by an LLM, so the authors did not hand-tune a strong baseline. This makes the result a floor, but also means some failures may come from prompt quality.

## Why it matters to me
Directly relevant to the AI + software engineering angle: it tells me which kinds of LLM-for-SE work (code generation, repair) are risky to build on and which (domain knowledge, tool use) last. It is also a good example of evaluating LLM techniques against a simple baseline, which links to my LLM evaluation interest. Useful context for [[matthew-dwyer-university-of-virginia]] and [[sebastian-elbaum-university-of-virginia]].
