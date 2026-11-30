---
title: "Doc2OracLL: Investigating the Impact of Documentation on LLM-Based Test Oracle Generation"
authors: ["Soneya Binta Hossain", "Raygan Taylor", "Matthew Dwyer"]
venue: FSE (Proceedings of the ACM on Software Engineering)
year: 2025
arxiv: https://arxiv.org/abs/2412.09360
doi: https://doi.org/10.1145/3729354
url: https://arxiv.org/pdf/2412.09360
pdf: raw/papers/hossain2025-doc2oracll-documentation-oracles.pdf
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[software-testing]]"]
updated: 2026-11-10
---

# Doc2OracLL: Investigating the Impact of Documentation on LLM-Based Test Oracle Generation

**Authors:** Soneya Binta Hossain, Raygan Taylor, Matthew Dwyer
**Published:** FSE (Proc. ACM Softw. Eng.), 2025 · [arXiv](https://arxiv.org/abs/2412.09360) · [DOI](https://doi.org/10.1145/3729354) · [where I got it](https://arxiv.org/pdf/2412.09360) (arXiv v2, March 2025)
**Read:** full paper

## Abstract
> Code documentation is a critical artifact of software development, bridging human understanding and machine-readable code. Beyond aiding developers in code comprehension and maintenance, documentation also plays a critical role in automating various software engineering tasks, such as test oracle generation (TOG). In Java, Javadoc comments offer structured, natural language documentation embedded directly within the source code, typically describing functionality, usage, parameters, return values, and exceptional behavior. While prior research has explored the use of Javadoc comments in TOG alongside other information, such as the method under test, their potential as a stand-alone input source, the most relevant Javadoc components, and guidelines for writing effective Javadoc comments for automating TOG remain less explored..
> In this study, we investigate the impact of Javadoc comments on TOG through a comprehensive analysis. We begin by fine-tuning 10 large language models using three different prompt pairs to assess the role of Javadoc comments alongside other contextual information. Next, we systematically analyze the impact of different Javadoc comment's components on TOG. To evaluate the generalizability of Javadoc comments from various sources, we also generate them using the GPT-3.5 model. We perform a thorough bug detection study using Defects4J dataset to understand their role in real-world bug detection. Our results show that incorporating Javadoc comments improves the accuracy of test oracles in most cases, aligning closely with ground truth. We find that Javadoc comments alone can achieve comparable or even better performance when using the implementation of MUT. Additionally, we identify that the description and the return tag are the most valuable components for TOG. Finally, our approach, when using only Javadoc comments, detects between 19% and 94% more real-world bugs in Defects4J than prior methods, establishing a new state-of-the-art. To further guide developers in writing effective documentation, we conduct a detailed qualitative study on when Javadoc comments are helpful or harmful for TOG.

## Summary

### The problem
A *test* has two parts: the inputs that run the code, and a check on the result. That check is the *test oracle* (for example, "this call should throw an error", or "the result should be 5"). Writing oracles is hard to automate, because the tool must know what the code is *supposed* to do.

Recent tools use an LLM to write oracles. Many feed it the code of the method being tested (the *method under test*, or MUT). That has a trap. If the method has a bug, the model reads the buggy code and writes an oracle that accepts the bug. The paper gives an example from the Joda-Time library: the method returns null for an unknown time zone, but its documentation says it should throw an exception. An oracle written from the code checks for null and misses the bug. One written from the documentation checks for the exception and catches it.

So documentation looks like a better source of intended behavior. In Java, this is the *Javadoc comment*: a structured comment above a method with a description, `@param` (inputs), `@return` (output), `@throws` (errors) and `@see` (links). But earlier work had not studied Javadoc on its own, did not say which parts matter, and did not tell developers how to write comments that help. Also, 60% of the data in one earlier study had no Javadoc, which hides its benefit.

### What they did
They call the study Doc2OracLL. It answers five research questions.

- **Data.** The SF110 benchmark: 110 open-source Java projects. They kept only methods that have Javadoc, about 55,000 samples, split 90% training, 5% validation and 5% test. Each sample has a test prefix (the test code up to the check), the method, the Javadoc, and the real oracle written by developers.
- **Models.** Ten code LLMs, from 110 million to 7 billion parameters (CodeParrot, CodeGen, PolyCoder, Phi-1, CodeLlama, CodeGemma and others). They *fine-tuned* each one (trained it further on this task) on four A100 GPUs.
- **Prompt pairs (RQ1).** Three pairs of prompts that differ only in whether Javadoc is included: (1) test prefix only, (2) prefix plus method signature, (3) prefix plus the full method body. That gives 60 model and prompt combinations. Accuracy is *exact match* with the developer's oracle.
- **Javadoc parts (RQ2).** They removed the description, `@param`, `@return`, `@throws` and `@see` one at a time, and the description with `@return` together, and watched accuracy.
- **Generated Javadoc (RQ3).** Since 56% of SF110 methods lack Javadoc, they had GPT-3.5 write a description and `@return` tag from the code and checked whether that helps too.
- **Real bugs (RQ4).** On *Defects4J* (a collection of real bugs from 17 Java projects), they used five of the models on 374 samples. A bug counts as found if the generated oracle passes on the fixed program and fails on the buggy one. They compared with TOGA (an earlier neural oracle generator) and nl2postcondition (GPT-4 turns Javadoc and code into checks).
- **Helpful or harmful (RQ5).** The authors read many samples by hand and sorted them into reasons Javadoc helps or hurts.

### What they found
- **Javadoc helps (RQ1).** Average accuracy rose from 57.95% (prefix only) to 78.11% with Javadoc, about 20 points. In the prefix-only comparison, 23% of samples moved to a match and only 3.3% moved away.
- **Javadoc alone is nearly enough.** The prompt with prefix plus Javadoc only scored about as well as the prompt with the full method code. A method signature alone was also about as good as Javadoc, because names and types carry hints. Of the oracles that did not match the developer's, 65% were still correct and still caught bugs, so exact match undersells Javadoc.
- **Which parts matter (RQ2).** The description and the `@return` tag matter most. Removing the description cost about 10 points, removing `@return` about 5, and removing both about 25. Removing `@param`, `@throws` or `@see` changed accuracy by under 1 point on average. If the prompt must be short, keep the first two.
- **Generated Javadoc works (RQ3).** Adding GPT-3.5 Javadoc to the prefix raised accuracy by about 10 points (to 67.8% on average). The helpful ones had a description and a `@return` tag, matching RQ2.
- **Bug finding (RQ4).** Javadoc-only oracles found 68 unique Defects4J bugs. TOGA found 57 (73 for this approach when given the same inputs). nl2postcondition with GPT-4 found 47, or 35 without the method code. That is 19% to 45% more than prior work that sees the code, and 94% more than prior work with the code removed. This approach also wrote one oracle per sample, while nl2postcondition wrote ten.
- **Bad Javadoc (RQ5).** Of 144 cases where Javadoc made things worse for a clear reason: 55.6% were vague or incomplete (for example `@inheritDoc`, or a name repeated), 15.3% were irrelevant (such as "DOCUMENT ME!"), and 3.5% were so long they hit the model's input limit. The rest, 25.7%, had no clear reason. The advice for developers: describe what goes in and what comes out.

### Limits
- Only Java and Javadoc, and mostly one training set (SF110); Defects4J is the check on other data.
- Exact match undercounts correct oracles; the Defects4J test is the better measure.
- The manual analysis was done by the three authors. They cross-checked only a random subset of each other's labels.
- Comparisons with TOGA and nl2postcondition are not exact: they differ in inputs and in how many oracles each makes.
- The authors call it a first step. Linking Javadoc across related classes (`@inheritDoc`, `@see`) is left for future work.

## Why it matters to me
Part of the AI plus software engineering angle: LLMs that help test and check software, and what input makes them reliable. It is a sibling of [[hossain2025-togll-test-oracle]] and [[hossain2026-exception-oracle-generation]]. Nothing direct to my current work pages.
