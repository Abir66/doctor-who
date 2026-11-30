---
title: "Re-evaluating Detection of Equivalent Mutants using LLMs: We Should Properly Measure How Far We Are"
authors: ["Arjun Tandon", "Mehmet Firat Dundar", "Milkiyas Gebremichael Gebru", "Darko Marinov", "Yiling Lou", "Wenxi Wang"]
venue: "ISSTA (Proc. ACM Softw. Eng., Vol. 3, ISSTA159), Distinguished Paper Award"
year: 2026
arxiv:
doi: "https://doi.org/10.1145/3832250"
url: "https://wenxiwang.github.io/papers/LLM4Mutant-evel.pdf"
pdf: "raw/papers/tandon2026-equivalent-mutants-llms.pdf"
full_text_read: yes
professors: ["[[wenxi-wang-university-of-virginia]]"]
topics: ["[[software-testing]]", "[[ai-for-software-engineering]]"]
updated: 2026-11-10
---

# Re-evaluating Detection of Equivalent Mutants using LLMs: We Should Properly Measure How Far We Are

**Authors:** Arjun Tandon, Mehmet Firat Dundar, Milkiyas Gebremichael Gebru, Darko Marinov, Yiling Lou, Wenxi Wang
**Published:** ISSTA 2026 (Distinguished Paper Award) · [DOI](https://doi.org/10.1145/3832250) · [where I got it](https://wenxiwang.github.io/papers/LLM4Mutant-evel.pdf)
**Read:** full paper

## Abstract
> Mutation testing is a widely used approach for measuring test-suite quality. A critical problem in mutation testing is equivalent mutant detection (EMD), i.e., determining if a mutant semantically behaves the same as the original code despite some syntactic differences. A recent study has shown that LLM-based EMD techniques hold great promise, reporting substantial improvements over traditional compiler- and machine-learning–based approaches. In this work, we revisit those recent results and evaluate the generalization capabilities of the proposed LLM-based EMD techniques across two additional datasets that differ from the prior dataset in mutation operators, programming languages, or source projects. Contrary to prior findings, the proposed LLM-based EMD techniques suffer substantial performance degradation on the two additional datasets. Through an extensive analysis, we identify a key factor underlying the differences as original-method–level data leakage (i.e., the same original method appearing in both training and test sets), indicating that prior results under within-method evaluation do not generalize to cross-method evaluation. We find that the studied LLMs tend to rely on a method-wise majority-voting shortcut rather than reasoning about the semantic effects of mutations. Based on these findings, we call for the adoption of realistic cross-method evaluation and the development of mutation-centric semantic reasoning in future LLM-based EMD research.

## Summary

### The problem
*Mutation testing* is a way to measure how good a test suite is. You make many small edits to a program (each edited copy is a *mutant*, for example turning `<` into `<=`) and run the tests on each one. If a test fails, the mutant is "killed". If all tests still pass, the mutant "survived", which suggests the tests are weak. The share of killed mutants is the *mutation score*.

The trouble is *equivalent mutants*. These look different from the original code but behave exactly the same on every input. No test can ever kill them. They pull the mutation score down unfairly and waste computing time. Finding them automatically is called *equivalent mutant detection* (EMD). It has been studied for decades, with compiler tricks, constraint solving and machine learning.

A 2024 study (the paper calls it "Tian-24") reported that language models beat all older approaches. For example, it reported F1 score gains of 12.75% to 75.18% over the older baselines. *F1* is a single score from 0 to 100 that balances precision and recall. This paper asks whether those results hold up. Tian-24 used one Java dataset of 3,302 mutants.

### What they did
The team ran three kinds of checks.

1. **Reproduction.** They took Tian-24's released code and data and re-ran it. They covered 8 open-source models (CodeBERT, GraphCodeBERT, PLBART, CodeT5, UniXCoder, CodeT5+, StarCoder, Code Llama) and 5 ways to use them. These ranged from freezing the model and training a small classifier on top, to fine-tuning, to just prompting. They had to fix dependency problems. They also found a bug: the epoch setting in the Tian-24 script was ignored, so Code Llama had trained for one epoch only.
2. **Replication on new data.** They tested the same techniques on two other human-labeled datasets: EMIW (1,988 Java mutants from 7 real projects) and LLMorpheus (671 JavaScript mutants). Both had to be rebuilt to get whole methods instead of single lines. Each was split 50/50 into training and test sets, as in Tian-24.
3. **Factor analysis.** They compared Tian-24 and EMIW (both Java) to see why scores differ. They tested four explanations one at a time: duplicate mutants across train and test, input length, which mutation operators were used, and *original-method-level data leakage*. The last one means mutants of the same original method land in both training and test sets. Tian-24 averages 62 mutants per original method, against 1.67 for EMIW. They then built a stricter *cross-method* split, where each original method is entirely in train or entirely in test. They also looked at what the models actually predicted per method. Finally, they tried two recent models, DeepSeek-V3.2 and GPT-5.4 mini, with and without step-by-step "reasoning" mode.

### What they found
- **Reproduction worked.** Scores on the Tian-24 data matched the original, mostly above 80 F1. For Code Llama with instruction fine-tuning, fixing the epoch bug raised the score from 47.76 to 66.26.
- **Results do not carry over.** On new data, the trained approaches collapsed. CodeT5 with a frozen model scored 80.52 on Tian-24, but 47.18 on EMIW and 46.75 on LLMorpheus. On EMIW all seven frozen-model variants had the same score because they labeled every mutant "not equivalent". Fine-tuned models fell from the mid-80s to about 47-69. Plain prompting held steady, since it needs no training, but at a low level of about 47-53.
- **Duplicates, input length and mutation operators are not the cause.** Removing 243 duplicate mutants changed F1 by under 2 points on average. Short and long inputs scored alike. Using only operators that both datasets share left scores at about 47-60.
- **Leakage is the cause.** In Tian-24, 98.11% of original methods (52 of 53) appear in both train and test. In EMIW the share is 17.00%. On the cross-method split, GraphCodeBERT dropped from 86.74 to 65.60 F1. Rankings between models changed. The earlier edge over older techniques (compiler-based 39-51, ML-based 62-72, tree-based network 70) mostly disappears. More training data helped a little: with an 80/20 split the best model (fine-tuned CodeT5) reached 78.21, still below its 85.99.
- **The shortcut.** Most Tian-24 methods have nearly all-equivalent or nearly all-non-equivalent mutants: 22 of 52 shared methods have no equivalent mutants and 8 have only equivalent ones. CodeT5 predicted, for every one of the 1,530 test mutants, the majority label its method had in training. So it was recognizing the method, not judging the mutation. 51 of 52 methods kept the same majority label in the test set, so this shortcut scores well when methods are shared.
- **Newer LLMs.** With reasoning on, DeepSeek-V3.2 and GPT-5.4 mini scored 82-86 F1 on the cross-method splits, beating every older model there. Without reasoning they scored about 47-57. So reasoning models do generalize better, though they still scored below the fine-tuned models on the leaky within-method split (about 75-78).
- The authors say this is not a verdict against LLMs. The failure comes from how the evaluation was set up. They call for cross-method evaluation as a standard, and for methods that reason about what each individual mutation changes.

### Limits
- Only two Java datasets and one JavaScript dataset, and mutants come from only a few mutation tools (Major, StrykerJS).
- Main experiments use only open-source models from Tian-24, for comparability. The newer models are tested only briefly.
- Labels in MutantBench and the other datasets may be wrong. The authors found 9 mutants labeled both equivalent and non-equivalent. They used the labels as given.
- They changed the original code a little (dependencies, logging), which could cause small differences.
- Some models may have seen the Tian-24 data during pre-training. The authors argue this is unlikely for EMIW and LLMorpheus.
- Repeated fine-tuning runs showed low variation (standard deviation 0.00-3.60), so the main finding looks stable.

## Why it matters to me
A clear example of checking an LLM-for-software-testing claim for leaks and shortcuts. It touches my interest in AI + software engineering and LLM evaluation, and the lesson (hold out whole units, not random items) applies to detectors like LLMSniffer. Direct link to Prof. Wenxi Wang's work on testing and LLMs.
