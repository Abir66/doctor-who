---
title: "A Differential Fuzzing-Based Evaluation of Functional Equivalence in LLM-Generated Code Refactorings"
authors: ["Simantika Bhattacharjee Dristi", "Matthew B. Dwyer"]
venue: "FSE 2026 (LLMTrust track)"
year: 2026
arxiv: "https://arxiv.org/abs/2602.15761"
doi: "https://doi.org/10.1145/3803437.3806717"
url: "https://arxiv.org/pdf/2602.15761"
pdf: "raw/papers/dristi2026-differential-fuzzing-refactorings.pdf"
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[software-testing]]", "[[ai-for-software-engineering]]"]
updated: 2026-11-10
---

# A Differential Fuzzing-Based Evaluation of Functional Equivalence in LLM-Generated Code Refactorings

**Authors:** Simantika Bhattacharjee Dristi, Matthew B. Dwyer
**Published:** FSE 2026 (LLMTrust track), 2026 · [arXiv](https://arxiv.org/abs/2602.15761) · [DOI](https://doi.org/10.1145/3803437.3806717) · [where I got it](https://arxiv.org/pdf/2602.15761)
**Read:** full paper

## Abstract
> With the rapid adoption of large language models (LLMs) in automated code refactoring, assessing and ensuring functional equivalence between LLM-generated refactoring and the original implementation becomes critical. While prior work typically relies on predefined test cases to evaluate correctness, in this work, we leverage differential fuzzing to check functional equivalence in LLM-generated code refactorings. Unlike test-based evaluation, a differential fuzzing-based equivalence checker needs no predefined test cases and can explore a much larger input space by executing and comparing thousands of automatically generated test inputs. In a large-scale evaluation of six LLMs (CodeLlama, Codestral, StarChat2, Qwen-2.5, Olmo-3, and GPT-4o) across three datasets and two refactoring types, we find that LLMs show a non-trivial tendency to alter program semantics, producing 19-35% functionally non-equivalent refactorings. Our experiments further demonstrate that about 21% of these non-equivalent refactorings remain undetected by the existing test suites of the three evaluated datasets. Collectively, the findings of this study imply that reliance on existing tests might overestimate functional equivalence in LLM-generated code refactorings, which remain prone to semantic divergence.

## Summary

### The problem
*Refactoring* means rewriting code to make it cleaner or faster without changing what it does. More teams now let large language models (LLMs) do this, sometimes inside automated build pipelines. The key question is whether the rewritten code still behaves exactly like the original.

Earlier studies mostly measured speed, code length or complexity. The few that checked correctness ran the benchmark's existing tests and counted a pass as "still correct" (metrics such as pass@k, the share of tries that pass the tests). That is weak evidence. A test suite covers only a small part of all possible inputs, so a rewrite can pass every test and still be wrong. Some code also has no tests at all.

### What they did
They built a checker called Eq@DFuzz. It uses *differential fuzzing*: a *fuzzer* (a tool that generates huge numbers of inputs automatically) feeds the same inputs to the original code and to the rewritten code. If any output differs, the rewrite counts as non-equivalent. If all outputs match, it counts as equivalent. The rules for valid inputs (types, relations between arguments) were inferred with GPT-4 and checked by hand in the authors' earlier work, and they reuse these. The fuzzer is Atheris, a Python fuzzer from Google. They use 2,000 inputs per function-level problem and 1,000 per whole-program problem.

The experiment:
- **Six LLMs:** CodeLlama-13B, Codestral-22B, StarChat2-15B, Qwen-2.5-Coder-32B, Olmo-3-32B (five open models) and GPT-4o (closed).
- **Three datasets of Python problems:** HumanEval (164 problems), MBPP (100 sampled) and APPS (100 sampled). HumanEval and MBPP are single functions. APPS has full programs, so it is harder. The reference solution in each set is the "original" code.
- **Two refactoring types:** speeding the code up, and simplifying it. Each model got a plain zero-shot prompt (no examples) that said to leave the code unchanged if it could not do the job safely.
- This gave 4,368 rewrites. Those that timed out or failed to run were dropped, leaving 3,538.
- **Comparison:** for each non-equivalent rewrite, they checked whether it still passed the dataset's own test suite.

### What they found
- **Every model breaks code often.** The share of non-equivalent rewrites was about 35% for Codestral, 34% for StarChat2, 26% for CodeLlama, 22% for Qwen-2.5 and Olmo-3, and 19% for GPT-4o. Even the best models fail roughly one time in five.
- **Harder code breaks more.** Non-equivalence was 32% on APPS, 25% on MBPP and 22% on HumanEval.
- **Simple refactoring is not safer.** Simplification and optimization both gave about 26% non-equivalent rewrites.
- **Tests miss many bugs.** About 21.65% of non-equivalent rewrites still passed every existing test (20.7% on HumanEval, 21.7% on MBPP, 22.4% on APPS). APPS has far more tests per problem (about 21, against 3 for MBPP), yet it missed as many, so the extra tests seem to check the same paths.
- So earlier studies that used tests alone likely overstated how correct LLM refactoring is. The same benchmarks are also used for code generation, completion and translation, so their weak tests may affect those results too.

### Limits
- Only Python, only six models, and only small benchmark problems rather than real codebases. The authors expect real projects to look worse, but say that needs more study.
- LLM output varies between runs. They fixed seeds and settings to reduce this.
- Only one simple prompt was tried. Few-shot and chain-of-thought prompting are left for later.
- Fuzzing can only show differences, not prove equivalence. A rewrite that matches on all fuzzed inputs might still differ on one nobody generated.
- They did not look at why the failing rewrites passed the tests (planned future work).

## Why it matters to me
Fits angle 1 (AI + software engineering): testing and evaluating LLM-written code, and why the checks used to judge it can be too weak. It also touches reliability of AI-made code (angle 2). No direct link to my multilingual web-agents, DFCon or LLMSniffer work.
