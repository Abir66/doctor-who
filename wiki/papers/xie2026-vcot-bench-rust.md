---
title: "Can LLMs Reason Like Automated Theorem Provers for Rust Verification? VCoT-Bench: Evaluating via Verification Chain of Thought"
authors: ["Zichen Xie", "Wenxi Wang"]
venue: ICML
year: 2026
arxiv: https://arxiv.org/abs/2603.18334
doi:
url: https://arxiv.org/abs/2603.18334
pdf: raw/papers/xie2026-vcot-bench-rust.pdf
full_text_read: yes
professors: ["[[wenxi-wang-university-of-virginia]]"]
topics: ["[[formal-methods]]", "[[llm-evaluation]]", "[[ai-for-software-engineering]]"]
updated: 2026-11-10
---

# Can LLMs Reason Like Automated Theorem Provers for Rust Verification? VCoT-Bench: Evaluating via Verification Chain of Thought

**Authors:** Zichen Xie, Wenxi Wang
**Published:** ICML, 2026 · [arXiv](https://arxiv.org/abs/2603.18334) · [where I got it](https://arxiv.org/abs/2603.18334)
**Read:** full paper

## Abstract
> As Large Language Models (LLMs) increasingly assist secure software development, their ability to meet the rigorous demands of Rust program verification remains unclear. Existing evaluations treat Rust verification as a black box, assessing models only by binary pass or fail outcomes for proof hints. This obscures whether models can systematically reconstruct the explicit deductive steps required for verifying nontrivial Rust code. To bridge this gap, we introduce VCoT-Lift, a framework that lifts low-level solver reasoning into high-level, human-readable verification steps. By exposing solver-level reasoning as an explicit Verification Chain-of-Thought, VCoT-Lift provides a concrete ground truth for fine-grained evaluation. Leveraging VCoT-Lift, we introduce VCoT-Bench, a comprehensive benchmark of 1,988 VCoT completion tasks for rigorously evaluating LLMs' ability to reconstruct the entire verification process. VCoT-Bench measures performance along three orthogonal dimensions: robustness to varying degrees of missing proofs, competence across different proof types, and sensitivity to proof locations. Evaluation of ten state-of-the-art models reveals severe fragility, indicating that current LLMs fall well short of the reasoning capabilities exhibited by automated theorem provers.

## Summary

### The problem
Rust is a systems language used in places like the Linux kernel. As LLMs write more code, people want to *formally verify* it: prove mathematically that a program meets its specification for all inputs. Verus is a tool for this in Rust. A Verus program has three parts: normal Rust code, a specification (what must be true before and after, written as `requires` and `ensures`), and *proof hints* (loop invariants, assertions and lemma functions) that help the checker. Under the hood, Verus turns the program into logic formulas and asks the Z3 solver (an automated theorem prover) to check them.

Earlier work asks LLMs to write the proof hints and only checks one thing: does the program verify or not? The authors argue this hides the real question. A model might pass by luck or by copying patterns, without actually reasoning through the proof. To look inside, you need the solver's own reasoning. But Z3 proof traces are made for machines. For a tiny example program the trace was 10,003 lines, and 81.69% of it was trivial steps such as "x = x".

### What they did
**Step 1: VCoT-Lift.** This tool turns a Z3 proof into a *Verification Chain of Thought* (VCoT): the step-by-step reasoning written as readable Verus proof code. It uses LLMs in a four-stage pipeline:
- *Proof Transformer*: an LLM reads the whole Z3 proof and the Verus program and writes extra Verus proof steps (assertions, lemmas, invariants). It needs the whole proof at once because the steps are tightly linked.
- *Proof Checker*: checks completeness. The authors sorted the 36 Z3 proof rules into high, medium and low importance, and the checkers only look at the 8 high-level rules, grouped into five categories, one checker each. A checker must map each Z3 step to a Verus step, and an "abstraction filter" lets it ignore trivial or repeated steps. It only says "complete" or "incomplete". If incomplete, the transformer redoes the whole proof. This loop repeats.
- *Proof Pruner*: removes trivial or redundant steps and must justify each removal.
- *Proof Repair*: runs the real Verus verifier and fixes syntax and logic errors using its error messages, which keeps the result sound (it really verifies).

**Step 2: ground truth.** They applied VCoT-Lift to the 150 verified programs of Verus-Bench (an existing benchmark). The result, VCoT-Bench-Org, has far more proof detail: on average 6.5x more proof lines, 13.4x more assertions and 1.94x more lemma functions.

**Step 3: tasks.** They cut "holes" in these full proofs. A hole is a *semantic block*: one lemma function, all invariants of one loop, or the assertions between two lines of code. The LLM must fill them back in. This gives 1,988 tasks in three sets:
- *Ratio* (1,159 tasks): remove 10% to 100% of the blocks.
- *Type* (439 tasks): remove all invariants, all assertions, or all lemmas.
- *Location* (the rest): remove blocks from the front, middle or end of the proof.

**Step 4: scoring.** Syntax is checked by Verus without full verification. Meaning is judged by GPT-5 mini as an LLM judge, which matched the authors' own consensus 92.7% of the time on a 100-task sample. Overall accuracy gives more weight to semantic correctness than syntax.

**Step 5: models.** Ten LLMs, zero-shot: GPT-5.2, GPT-5 mini, Claude Sonnet 4.5, Claude Haiku 4.5, Gemini 3.1 Pro, Gemini 3 Flash, DeepSeek V3.2, DeepSeek R1, Qwen 3 8B (thinking and non-thinking modes) and gpt-oss 20B.

### What they found
- **Models are fragile.** With only 10% of blocks missing, the best model (Claude Sonnet 4.5) scored 71.58% and the weakest (gpt-oss) 32.89%. With 100% missing, Claude fell to 17.22% and Qwen 3 thinking to 0.66%. The authors read this as reliance on nearby patterns, not real deduction.
- **A cliff at about 40% removal.** Accuracy drops fast from 10% to 40% removed, then slowly.
- **Assertions are hardest.** Claude Sonnet 4.5 got 39.55% on assertions, 51.54% on lemmas and 68.71% on invariants. Invariants separate models best (68.71% down to 10.03%).
- **Middle of the proof is hardest.** Claude went from 69.04% (front) to 46.35% (middle). The middle needs connecting reasoning that tracks program state.
- **Bigger or "thinking" is not always better.** Qwen 3 non-thinking beat its thinking version, and Gemini 3 Flash beat Gemini 3.1 Pro overall (and on middle blocks, 47.69%). Looking at failed Qwen traces, long reasoning drifted away from the target proof and invented lemmas that do not exist.
- Larger models generally did better, and open-source DeepSeek V3.2 matched Claude Haiku 4.5.

The authors suggest VCoTs could later be training data (curriculum-style removal, rewards for correct middle steps). They did not test that.

### Limits
The paper has no separate limitations section. Things worth noting: the benchmark is built from only 150 programs (Verus-Bench), all in Verus. The ground truth and the pruning are produced by LLMs, and meaning is judged by an LLM judge, so errors there are possible (the judge was about 93% accurate). Models were tested zero-shot with default settings, and the main table uses greedy decoding (Best-of-10 is in the appendix). The 100%-removal result is inflated by small programs, as the authors note.

## Why it matters to me
Fits angle 1 (AI + software engineering) and LLM evaluation: a benchmark that tests whether LLMs truly reason about code correctness, not just pass a check. Nothing direct in my current work pages, but the benchmark-building style is close to multilingual web-agents.
