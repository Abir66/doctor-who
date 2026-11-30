---
title: "Constrained Code Generation with Discrete Diffusion"
authors: ["Lize Shao", "Michael Cardei", "Zichen Xie", "Ferdinando Fioretto", "Wenxi Wang"]
venue: "NeurIPS (Main Track)"
year: 2026
arxiv: "https://arxiv.org/abs/2605.16829"
doi:
url: "https://arxiv.org/abs/2605.16829"
pdf: "raw/papers/shao2026-constrained-code-diffusion.pdf"
full_text_read: yes
professors: ["[[wenxi-wang-university-of-virginia]]", "[[ferdinando-fioretto-university-of-virginia]]"]
topics: ["[[neurosymbolic-ai]]", "[[ai-for-software-engineering]]"]
updated: 2026-11-10
---

# Constrained Code Generation with Discrete Diffusion

**Authors:** Lize Shao, Michael Cardei, Zichen Xie, Ferdinando Fioretto, Wenxi Wang
**Published:** NeurIPS (Main Track), 2026 · [arXiv](https://arxiv.org/abs/2605.16829) · [where I got it](https://arxiv.org/pdf/2605.16829)
**Read:** full paper

## Abstract
> Discrete diffusion models are a powerful, emerging paradigm for code generation. They construct programs through iterative refinement of partially corrupted token sequences and enable parallel token refinement. Importantly, this paradigm exposes a global program state at each denoising step, which provides a natural intervention point for enforcing program-level functionality and security constraints, guiding the generation before the final code is committed. Building on this observation, the paper introduces Constrained Diffusion for Code (CDC), a training-free neurosymbolic inference framework that integrates constraint satisfaction directly into the reverse denoising process. CDC augments the base discrete diffusion sampler with constraint-aware denoising operators that combine mathematical optimization with program analysis to identify constraint-relevant regions of the intermediate program state and locally adjust the denoising trajectory, steering generation toward feasible programs while remaining close to the base model. Across code generation benchmarks, CDC consistently improves constraint satisfaction in functional correctness, security, and even syntax, outperforming discrete diffusion and autoregressive baselines with less corrective computation and more localized edits.

## Summary

### The problem
Most code-writing language models are *autoregressive*: they write one token (word piece) at a time, left to right. A newer kind, the *discrete diffusion* model, starts from a fully blanked-out program (every token is `[MASK]`) and fills it in over many rounds. Each round the model guesses the whole program at once, keeps some guesses, and re-blanks the rest. Examples are DiffuCoder, Dream-Coder and Dream.

These models are trained to produce likely-looking code. A likely-looking program can still fail its tests or contain a security hole (a *vulnerability*). The usual fixes act too late: *reranking* (generate many programs, pick the best), *rejection sampling* (throw away bad ones) and *re-prompting* (show the model the error and ask it to rewrite everything). They are costly. They also struggle when the good programs are rare under the model's own distribution. Checks like "does it pass the tests?" depend on the whole program, so they cannot be enforced one token at a time.

The authors' point: a diffusion model exposes a complete draft program at every round. That draft can be checked and fixed while the code is still being written.

### What they did
They propose **CDC (Constrained Diffusion for Code)**. It needs no extra training of the diffusion model. At each denoising round it does four things:

1. **Propose.** The model predicts a full program (a distribution over tokens at every position), which is decoded into a draft.
2. **Localize.** A *constraint evaluator* checks the draft and points to the tokens that cause the problem.
3. **Correct.** The predicted distribution is nudged to reduce the violation, but kept close to the model's original prediction (a KL-divergence term, a standard measure of how far two distributions are). Only the flagged region is changed.
4. **Continue.** Denoising goes on from the corrected state.

Two versions plug in different evaluators:

- **GradGuide (for functional correctness, "does it pass the tests?").** Running tests is not differentiable, so they train a small *surrogate* model, ahead of time, to predict test outcomes from the draft. One backward pass through the surrogate shows which tokens most affect the predicted failure (a *saliency* score). Those tokens, expanded to whole syntactic pieces, are the edit region. The distribution there is adjusted, and the region may be re-blanked and regenerated.
- **MDFI (Mid-Diffusion Feedback Injection, for security).** A *static analyzer* (a tool that inspects code without running it) runs on the partial program and reports vulnerability "witnesses": the offending node, whether the fix is a replacement or an insertion, and a hint. The affected code (its syntax-tree and data-flow neighborhood) is re-blanked for replacements. Fresh `[MASK]` slots are inserted for insertions. The hint is added to the context. The remaining denoising rounds then rewrite those spots.

Evaluation:
- **Functionality:** HumanEval-X C++ (164 tasks) and MBPP-C++ (397 tasks). Metrics are compile rate and pass@1 / pass@10 (the share of tasks where at least 1 or 10 samples pass all tests).
- **Security:** CWEval and LLMSecEval+. Metrics are func (works), sec (secure) and fs@k (both together, within k samples).
- **Backbones:** Dream 7B, DiffuCoder 7B, Dream-Coder 7B.
- **Baselines:** vanilla diffusion, CFG-CD (an earlier method that forces output to follow the language grammar), secure prompting, and autoregressive DeepSeek-Coder 6.7B and CodeLlama 7B with re-prompting.

### What they found
- **Tests (HumanEval-X C++, Dream-Coder 7B):** pass@1 rose from 34.1% to 65.2%. Compile rate rose from 67.1% to 79.2%.
- **Tests (MBPP-C++, same model):** pass@1 rose from 27.7% to 59.2%. Compile rate rose from 41.1% to 72.0%.
- **Other backbones:** Dream 7B went from 10.4% to 20.7% on HumanEval-X, and DiffuCoder from 24.4% to 37.2%. Gains at pass@10 were similar.
- **Grammar-only baseline:** CFG-CD often did not help correctness, and sometimes hurt it. On MBPP-C++ it dropped Dream-Coder from 27.7% to 25.7%. Valid syntax alone is not enough.
- **Versus autoregressive models:** CDC on Dream-Coder beat DeepSeek-Coder with re-prompting on HumanEval-X (65.2% vs 64.0% pass@1). On MBPP-C++ it came close to DeepSeek-Coder and well above CodeLlama.
- **Security (CWEval):** joint fs@1 went from 12.0% to 34.3%, roughly three times higher. Secure@1 went from 18.5% to 41.7%.
- **Security (LLMSecEval+):** sec@1 went from 54.7% to 80.7%, higher than every method in the table, including autoregressive re-prompting (64.7%). Joint fs@1 went from 14.7% to 24.7%.
- **Autoregressive re-prompting** still had the best fs@1 on both security benchmarks. CDC got close while using a weaker backbone.
- **Locality:** fixing a security problem changed a median of 12 tokens (CWEval) and 32 (LLMSecEval+). Autoregressive re-prompting rewrote 113 and 99. For functionality, CDC edited 32 and 35 tokens versus 123 and 98.

### Limits
The authors say:
- Results depend on the feedback source. The surrogate can give noisy or misleading estimates. The static analyzer can miss vulnerabilities or raise false alarms.
- Evaluation uses a fixed set of benchmarks, languages and models. Larger codebases, long contexts and real software-engineering workflows are untested.
- It still adds inference-time cost (surrogate, analysis, correction), although less than regenerating whole programs.

Also visible: the benchmarks are mostly small function-level tasks. The gains come from 7B-scale diffusion models that start from weak baselines. GradGuide needs a surrogate trained for each setting.

## Why it matters to me
Both professors, [[wenxi-wang-university-of-virginia]] and [[ferdinando-fioretto-university-of-virginia]], are senior authors, so this is a good paper to cite in outreach to either. It connects program analysis with optimization for safer code generation, in line with my security and LLM-for-code interests. Nothing directly tied to a `me/work/` page.
