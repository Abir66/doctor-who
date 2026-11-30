---
title: "LoCaL: Countering Surface Bias in Code Evaluation Metrics"
authors: ["Simantika Bhattacharjee Dristi", "Matthew B. Dwyer"]
venue: "FSE (Proceedings of the ACM on Software Engineering)"
year: 2026
arxiv: "https://arxiv.org/abs/2509.15397"
doi: "https://doi.org/10.1145/3797089"
url: "https://arxiv.org/pdf/2509.15397"
pdf: "raw/papers/dristi2026-local-surface-bias.pdf"
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[llm-evaluation]]"]
updated: 2026-11-10
---

# LoCaL: Countering Surface Bias in Code Evaluation Metrics

**Authors:** Simantika Bhattacharjee Dristi, Matthew B. Dwyer
**Published:** FSE (Proceedings of the ACM on Software Engineering), 2026 · [arXiv](https://arxiv.org/abs/2509.15397) · [DOI](https://doi.org/10.1145/3797089) · [where I got it](https://arxiv.org/pdf/2509.15397)
**Read:** full paper (the arXiv v2 preprint, titled "Analyzing and Mitigating Surface Bias in Code Evaluation Metrics"; the published version has a new title)

## Abstract
> With the increasing popularity of large language models (LLMs) and LLM-based agents, reliable and effective code evaluation metrics (CEMs) have become crucial for progress across several software engineering tasks. While popular benchmarks often provide test cases to assess the correctness of generated code, crafting and executing test cases is expensive. Reference-based CEMs provide a cheaper alternative by scoring a candidate program based on its functional similarity to a reference. Although prior research has focused on reporting the weak correlation between these CEMs and functional correctness, the causes are only assumed, and plausible solutions remain unexplored. In this work, we critically evaluate four state-of-the-art reference-based CEMs, revealing their strong bias towards surface-level features rather than code functionality. Despite this surface bias, current evaluation datasets for these CEMs rarely include code pairs that are surface-similar yet functionally dissimilar, or functionally similar yet surface-dissimilar.
> To mitigate this gap, we propose LoCaL (Looks Can Lie), a CEM evaluation benchmark, with 3117 code pairs at both the method and program levels. Each pair is labeled with a functional similarity score and aims to target regions where CEMs are likely to perform poorly. The functional similarity scores are calculated through differential fuzzing, which eliminates the need for predefined test cases and, at the same time, improves the reliability of the scores by executing an order of magnitude more tests than prior work. We find that all four CEMs show significant performance degradation on LoCaL, compared to the baselines. Finally, based on our findings, we draw the implication that exposing CEMs to LoCaL-like data might facilitate the development of metrics that are robust to surface bias.

## Summary

### The problem
When an AI model writes code, we need to judge whether the code is right. The standard way is to run test cases, but writing and running tests is expensive, and many problems have none. So researchers use *code evaluation metrics* (CEMs): cheap scores that compare the generated code to a reference solution without running anything. The four studied here are CodeBLEU and CrystalBLEU (which count matching chunks of code tokens), CodeBERTScore (which compares neural-network embeddings of the two programs), and CodeScore (a model trained to predict how functionally similar two programs are). CodeBLEU alone was used in 93 papers from 2021 to 2025, per the authors' literature search.

Earlier work showed these scores agree poorly with whether code actually works, but only guessed why. The authors' guess is *surface bias*: the metrics reward code that looks alike, not code that behaves alike. Two programs can differ by one flipped operator and behave completely differently, while a short rewrite can look nothing like the original and behave identically. No existing test set had many such cases, so the weakness went unmeasured.

### What they did
1. **Measuring the bias (RQ1).** They took 1,000 pairs of slow and fast programs that do the same thing (functional similarity 1.0) from the PIE dataset. They computed a "surface similarity" for each pair (average of text edit distance and syntax-tree similarity). A good metric should give the same score to all these pairs, so it should show zero correlation with surface similarity. They measured Spearman correlation (how well two rankings agree).
2. **Telling equal from unequal (RQ2).** CrystalBLEU's paper defined "distinguishability": the average score on equivalent pairs divided by the average score on non-equivalent pairs (higher is better). The original test made non-equivalent pairs by pairing solutions to unrelated problems, which look very different. The authors redid it with non-equivalent pairs made by *mutation* (small automatic code edits, via the MutPy tool) that look almost identical but behave differently.
3. **Building LoCaL, "Looks Can Lie" (3,117 pairs).** Starting from HumanEval and MBPP (function-level) and APPS and PIE (whole-program), they made two kinds of variants of each reference solution: optimized versions (look different, same behavior) and mutated versions (look the same, different behavior). They used *differential fuzzing* (feeding the same generated inputs to both programs and comparing outputs) with the Atheris fuzzer to compute a functional similarity score: the share of inputs on which the two programs agree. An LLM helped write input rules so inputs are valid, and humans checked them. Each pair got 1,000 to 2,000 inputs, versus roughly 100 test cases in the earlier CodeScore data.
4. **Checking coverage and difficulty (RQ3, RQ4).** They defined two hard corners: "similar form, different semantics" (SFD) and "different form, similar semantics" (DFS), and compared how many pairs of LoCaL and CodeScore's test set land there. They then measured each metric's mean absolute error (average gap from the true score) on both.
5. **Training test (RQ5).** As a small exploratory study, they retrained CodeScore on 2,026 pairs while replacing 0% to 100% of them with LoCaL pairs (five runs each).

### What they found
- **All four metrics lean on looks.** Correlation with surface similarity was about 0.88 for CodeBLEU and CodeBERTScore, about 0.59 for CrystalBLEU, and about 0.35 for CodeScore, though ideally it would be zero.
- **Distinguishability collapses.** With look-alike non-equivalent pairs, it dropped by 95.3% for CrystalBLEU, 82.8% for CodeBLEU, 54.9% for CodeScore and 28.0% for CodeBERTScore, to below 1 (meaning non-equivalent pairs scored higher). CrystalBLEU's earlier claim of superiority holds only when the non-equivalent pairs look very different. CodeBERTScore stays near 1 mostly because it gives high scores to everything (average 0.71 even on dissimilar non-equivalent pairs).
- **LoCaL reaches the hard corners.** 29.2% of LoCaL pairs fall in SFD and 25.3% in DFS, versus 0% and 6.9% for CodeScore's test set. About 60% of mutated variants land in SFD and 51% of optimized variants land in DFS.
- **LoCaL is harder.** Error rose 9.38 times for CodeScore, 2.96 for CodeBLEU, 2.70 for CrystalBLEU and 1.39 for CodeBERTScore compared with CodeScore's own test set. CodeScore scored 0.08 error on its own data but failed on unseen LoCaL data. Whole-program pairs were harder than function-level ones.
- **Training on LoCaL helps.** Mixing LoCaL into CodeScore's training cut combined error by about 40% (LoCaL only) and error on held-out LoCaL pairs by about 85%, at the cost of about 9.1% more error on the original baseline set. Even 10 to 20% LoCaL gave a big gain.

### Limits
- Python only. The authors want a Java version.
- The SFD/DFS thresholds are fitted to the data and could shift with different samples.
- Only four metrics, and only reference-based ones; LLM-judge metrics are not studied.
- The training study is small and exploratory (2,026 training pairs), the authors say, with noticeable run-to-run variance. LoCaL is meant as an evaluation set, not training data.
- Fuzzing scores are random-based and the larger test counts limit scale; they ran each fuzzing process five times to reduce this.
- Not every pair in LoCaL is proven equivalent or different; scores are estimates from fuzzing.

## Why it matters to me
Direct link to the AI + software engineering and LLM evaluation angles: it shows how a common way of scoring AI-written code can be misleading, and how to build a more honest benchmark with fuzzing. It also connects to the idea of testing code that LLMs produce.
