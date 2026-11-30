---
title: "Documentation vs. Code Patterns: What Drives LLM-Based Exception Oracle Generation?"
authors: ["Soneya Binta Hossain", "Matthew B. Dwyer", "Tasfia Tasnim"]
venue: "ASE (IEEE/ACM International Conference on Automated Software Engineering)"
year: 2026
arxiv: "https://arxiv.org/abs/2608.00884"
doi: "https://doi.org/10.1145/3832783.3837464"
url: "https://arxiv.org/pdf/2608.00884"
pdf: "raw/papers/hossain2026-exception-oracle-generation.pdf"
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[software-testing]]"]
updated: 2026-10-24
---

# Documentation vs. Code Patterns: What Drives LLM-Based Exception Oracle Generation?

**Authors:** Soneya Binta Hossain, Matthew B. Dwyer, Tasfia Tasnim
**Published:** ASE 2026 (41st IEEE/ACM International Conference on Automated Software Engineering, Munich) · [arXiv](https://arxiv.org/abs/2608.00884) · [DOI](https://doi.org/10.1145/3832783.3837464) · [where I got it](https://arxiv.org/pdf/2608.00884)
**Read:** full paper

## Abstract
> LLM-based test oracle generation (TOG) methods report high accuracy on exception oracle generation, but it remains unclear what evidence drives these predictions. In particular, do models use explicit exceptional-behavior documentation such as Javadoc @throws clauses, or do they rely on recurring patterns in tests, code, and documentation?
> We investigate this question through a large-scale intervention-based study of three TOG systems spanning classifier-based and generative architectures and model sizes from roughly 110M to 7B parameters, evaluated on three real-world benchmarks comprising two generated-test datasets and a new benchmark of developer-written tests. We first remove Javadoc @throws clauses and find that accuracy changes only marginally, with the largest drop below one percentage point. This indicates that structured exception documentation is not the primary driver of exception-oracle prediction. We then apply attribution-guided substitution ablations to identify the signals that predictions depend on. The results show that high accuracy can be driven by shortcut signals: some models are highly sensitive to a small number of structural tokens, while others distribute reliance across many lexical cues.
> These findings challenge the assumption that strong exception-oracle accuracy reflects robust use of exception semantics. Future TOG systems should therefore be evaluated not only by whether they predict the correct oracle type, but also by whether their predictions are grounded in meaningful exception-triggering evidence.

## Summary

### The problem
A *test oracle* is the part of a test that says what the right result is. For example, "this call should return 5" or "this call should throw an error". An *exception oracle* is the second kind: it says the test should expect the program to throw an exception (an error signal such as `IndexOutOfBoundsException`). In Java, these appear as `assertThrows(...)`, `@Test(expected=...)` or a try-catch block. Writing them by hand is slow, because the developer has to guess when the code should fail.

Recent tools use machine learning to write oracles automatically ("test oracle generation", TOG). Three of them are TOGA, TOGLL and Doc2OracLL. They report very high accuracy at deciding whether a test needs an exception oracle. But nobody had checked why they are so accurate. The obvious guess is that they read the *Javadoc* (Java's standard doc comments) of the method under test. Javadoc `@throws` lines say things like "throws IndexOutOfBoundsException if the index is invalid". If instead the models lean on accidental patterns, the high accuracy may not carry over to new code.

### What they did
They ran a set of controlled experiments on three released, already-trained systems, used exactly as the original authors released them:
- **TOGA**: a classifier built on CodeBERT, a small code model. It labels an input as "exception" or "assertion".
- **TOGLL**: a generative model (CodeParrot, about 110M parameters) that reads the test code, the method under test and its documentation.
- **Doc2OracLL**: a larger generative model (CodeLlama, 7B parameters) that is built to use documentation.

Three Java datasets:
- **SF110** and **OE25**: tests written by EvoSuite, a tool that generates tests automatically, over many open-source projects. These tests follow very regular templates.
- **OE25dev**: new in this paper. It holds 77,299 test instances taken from real developer-written tests in the same 25 projects as OE25. Of these, 2,899 expect an exception. The authors built it because developer tests are messier and more varied than generated ones.

The accuracy metric is simple. Among tests whose true label is "exception", it counts how often the tool says "exception" rather than "assertion". It does not check the exact exception type or whether the code compiles.

The four research questions:
1. **RQ1:** How accurate is each tool? Each run was repeated three times, and the results were identical every time.
2. **RQ2:** Delete every `@throws` / `@exception` line from the Javadoc, rerun, and see how accuracy changes.
3. **RQ3:** Find out which input pieces the model actually depends on. They used *Gradient x Input attribution*, a way to score how much each input token (a word or symbol piece) pushed the model toward its answer. They ranked tokens by score and swapped them one by one for a generic placeholder. They counted how many swaps it took to flip the prediction from "exception" to something else, and noted what kind of token caused the flip: *structural* (newlines, tabs, braces, semicolons) or *semantic* (exception-related words, invalid values, etc.). They checked that this quick method agrees with full decoding (99.97-99.98% agreement on flips).
4. **RQ4:** Repeat RQ3 on both models and both OE25 and OE25dev, to see whether the findings hold up.

### What they found
- **RQ1:** The two generative tools are near perfect. TOGLL gets 100% on SF110, 99.98% on OE25 and 100% on OE25dev. Doc2OracLL gets 100%, 99.7% and 91.55%. TOGA does much worse: 11.81%, 18.66% and 36.36%. SF110 numbers are not a fair head-to-head, since the tools were tested under different settings there.
- **RQ2:** Removing Javadoc `@throws` clauses barely matters. Over all exception tests, the largest drop is 0.16 percentage points (Doc2OracLL on OE25). Looking only at tests whose Javadoc had such clauses, the largest drop is 0.54 points. Many results do not change at all. So the models are not mainly reading this documentation.
- **RQ3 (TOGLL on OE25):** The predictions are fragile. At a middle layer of the model, 96.89% of correct predictions flip after at most 30 swaps. The median is just 4 swaps. The token that causes the flip is structural in 97.81% of cases, and a plain newline alone causes 82% of flips. Exception-related words (like `Throwable`) account for a tiny share of flips. So TOGLL appears to exploit formatting regularities in generated tests, not the meaning of the code.
- **RQ4:** Reliance on cues shows up in both models and on developer-written tests too, but its form differs. TOGLL stays concentrated and structural: it flips after 3-4 swaps on OE25dev too, with 93.61% structural tokens, and newline is again about 81% of flips. Doc2OracLL is much harder to flip (median about 200 swaps, roughly 90% of eligible tokens), and only about 23% of its flip tokens are structural. Its reliance is spread across hundreds of different words and symbols, with no single dominant shortcut. The exact tokens differ between datasets (near-zero correlation), but the style of reliance is stable for each model.

The authors' advice: judge oracle generators not only by accuracy but by whether predictions rest on real evidence (the condition that triggers the exception, the method's behaviour). They suggest training and testing with hard negatives and counterfactual cases, and reporting cue-sensitivity numbers such as flip rate and median flip step.

### Limits
- Java only, and only three released fine-tuned systems. Newer large instruction-tuned or proprietary models might behave differently.
- The accuracy metric only checks the "exception vs. assertion" decision. It does not check exact exception type, compilability or usefulness for finding bugs.
- The swap analysis shows what a prediction is sensitive to, not a full explanation. The results depend on the attribution method, layer, swap budget and the authors' token categories. The perturbed inputs are no longer valid code.
- SF110 numbers are not directly comparable across tools, and several tools score at or near 100%, which leaves little room to see differences.

## Why it matters to me
Fits the AI-for-software-engineering and reliability angle: it asks whether LLM-based testing tools are right for the right reasons, a question that also applies to code agents. Nothing direct from my own work pages, but the habit of testing with interventions (remove a signal, see what changes) is useful for evaluating agents.
