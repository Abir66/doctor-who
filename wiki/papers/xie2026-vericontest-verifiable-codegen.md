---
title: "VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation"
authors: ["Zichen Xie", "Mrigank Pawagi", "Yuxin Liu", "Aaditi Rai", "Lize Shao", "John Berberian Jr.", "Sicong Che", "Wenxi Wang"]
venue: "NeurIPS 2026 (Datasets and Benchmarks, Evaluations and Datasets track)"
year: 2026
arxiv: "https://arxiv.org/abs/2605.08553"
doi: ""
url: "https://arxiv.org/pdf/2605.08553"
pdf: "raw/papers/xie2026-vericontest-verifiable-codegen.pdf"
full_text_read: yes
professors: ["[[wenxi-wang-university-of-virginia]]"]
topics: ["[[formal-methods]]", "[[ai-for-software-engineering]]", "[[llm-evaluation]]"]
updated: 2026-11-10
---

# VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation

**Authors:** Zichen Xie (UVA), Mrigank Pawagi (UPenn), Yuxin Liu (Rice), Aaditi Rai (UVA), Lize Shao (UVA), John Berberian Jr. (UVA), Sicong Che (independent), Wenxi Wang (UVA)
**Published:** NeurIPS 2026 (Datasets and Benchmarks track), 2026 · [arXiv](https://arxiv.org/abs/2605.08553) · [where I got it](https://arxiv.org/pdf/2605.08553) · project page: hiprel-group.github.io/VeriContest
**Read:** full paper

## Abstract
> Large language models can generate useful code from natural language, but their outputs come without correctness guarantees. Verifiable code generation offers a path beyond testing by requiring models to produce not only executable code, but also formal specifications and machine-checkable proofs. Progress in this direction, however, is difficult to measure: existing benchmarks are often small, cover only part of the pipeline, lack ground-truth proofs or rigorous specification validation, or target verification settings far from mainstream software development. We present VeriContest, a benchmark of 1,006 competitive-programming problems from LeetCode and Codeforces for verifiable code generation in Rust with Verus. Each problem includes a natural language description, expert-validated formal specifications, judge-accepted Rust code, Verus-checked proofs, and positive and negative test suites. VeriContest is constructed through a three-phase pipeline that scales from manually verified seed problems to semi-automated expansion with human-in-the-loop review. To strengthen benchmark quality, we also use testing to validate postcondition completeness. VeriContest supports both isolated and compositional evaluation of specification, code, and proof generation, and end-to-end verified program synthesis. Evaluating ten state-of-the-art models reveals a sharp gap between ordinary coding and verifiable code generation: the strongest model reaches 97.51% on natural-language-to-code generation, but only 57.16% on specification generation, 13.82% on proof generation, and 6.76% end-to-end. These results identify proof and specification generation as the central bottlenecks for current models and establish VeriContest as a rigorous platform for evaluating and training future systems that generate code with machine-checkable correctness.

## Summary

### The problem
LLMs write code that often looks right but comes with no guarantee. Tests only sample a few behaviors. *Formal verification* is stronger: you write a *specification* (a precise logical statement of what the code must do) and a *proof* (a step-by-step argument a tool can check mechanically) that the code meets it. *Verifiable code generation* asks a model to produce all three: code, specification and proof.

Nobody could measure progress on this well. Earlier benchmarks were small, covered only one piece (just specs, or just proofs), had no reference proofs, had specifications nobody had checked for errors, or used languages far from everyday programming (such as Lean).

### What they did
They built VeriContest: 1,006 problems from LeetCode (722) and Codeforces (284), for *Rust* code checked with *Verus* (a tool that proves Rust programs correct). Each problem has the plain-English statement, a reference specification, judge-accepted Rust code, a Verus-checked proof, and many test cases.

Construction had three phases:
1. **Seeds.** Experts wrote 91 problems by hand. Each specification had to be *sound* (every correct solution satisfies it) and *complete* (no wrong solution satisfies it), without forcing one particular algorithm.
2. **Expansion.** A coding agent (GitHub Copilot with GPT-5.3-Codex) wrote specs, code and proofs for more problems. It got lemmas, proof templates and example proofs distilled from the seeds. It skipped problems needing things Verus cannot handle (floats, priority queues). The team ran Verus with `--no-cheating`, which blocks shortcuts like `assume`. If the agent failed after 20 minutes, a human helped or finished the proof; after 20 more minutes the problem was dropped. At least two experts reviewed every instance, and code had to pass the real online judge.
3. **Tests.** LeetCode and Codeforces hide their tests, so the authors made their own. Positive tests (valid input, right output) came from LLM-written generators, averaging 246 per problem with 99.6% line coverage. Negative tests (valid input, wrong output) came from mutating code and outputs, about 10 times more. A complete specification must reject all of them. They built *Post2Exe*, which turns a Verus postcondition (the "what the output must satisfy" part) into runnable Rust so it can be run on the negative tests. It handles 85% of postconditions, and it found 60 incomplete ones, which were fixed.

They then tested ten LLMs (GPT-5.5, Claude Opus 4.7, Claude Sonnet 4.6, Gemini 3.1 Pro, DeepSeek V4, Qwen 3.6 and others) on separate tasks: writing a spec from English (nl2spec), writing code from English, from the spec, or from both, writing a proof given spec and code (spec_code2proof), and the full end-to-end task. Scores are pass@1 (success on the first try). There is also a 300-problem "Lite" subset.

### What they found
- **Code is nearly solved; the rest is not.** GPT-5.5 gets 97.51% on English-to-code, 57.16% on spec writing, 13.82% on proof writing, and only 6.76% end-to-end. Others are worse: Claude Opus 4.7 gets 95.43% on code but 27.24% on specs and 3.58% end-to-end.
- **Proofs are the main bottleneck.** Even with the right spec and code handed over, most models score under 8%. Models must supply loop invariants (facts true on every loop pass), assertions and helper lemmas.
- **End-to-end compounds failures.** All three parts must be right for the same problem, so every model stays below 7%.
- **Specs as input hurt.** Giving only a formal spec lowers code accuracy (GPT-5.5: 97.51% to 77.44%). Adding the English text back helps (84.49%), but adding a spec to English still scores below English alone. A common mistake is copying Verus-only types such as `int` and `nat` into executable code. The authors suspect models have seen few spec-code pairs in training.
- **Repair beats resampling.** On a 200-problem subset, GPT-5.5 goes from 10.5% to 20.5% with ten independent samples, but from 14.5% to 48.5% when it gets Verus error messages and revises over ten rounds. Still far below its code score.

### Limits
- Only Rust with Verus, so it says nothing directly about Dafny or Lean.
- Only competitive-programming problems, not systems code, protocols or large repositories. Hard problems needing unsupported Rust features were excluded.
- Specifications may still contain subtle errors despite the checks.
- LeetCode and Codeforces are public, so models may have seen them (mostly a concern for plain code generation). The authors argue the large drops on specs and proofs show memory alone does not explain results, and they measured text overlap with public Rust code.
- Pass@k and repair results use only six models and 200 problems because of API cost.

## Why it matters to me
Fits angle 1 (AI plus software engineering): it asks whether LLM-written code can be proven correct, not just tested, and it is a careful benchmark design with an LLM-evaluation flavor like my multilingual web-agents work. Formal verification itself is outside my usual interests, so this is a "maybe" for [[wenxi-wang-university-of-virginia]].
