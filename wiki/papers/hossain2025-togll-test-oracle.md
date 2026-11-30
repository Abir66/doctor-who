---
title: "TOGLL: Correct and Strong Test Oracle Generation with LLMs"
authors: ["Soneya Binta Hossain", "Matthew B. Dwyer"]
venue: ICSE
year: 2025
arxiv: https://arxiv.org/abs/2405.03786
doi: https://doi.org/10.1109/ICSE55347.2025.00098
url: https://arxiv.org/pdf/2405.03786
pdf: raw/papers/hossain2025-togll-test-oracle.pdf
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]", "[[software-testing]]"]
updated: 2026-10-24
---

# TOGLL: Correct and Strong Test Oracle Generation with LLMs

**Authors:** Soneya Binta Hossain, Matthew B. Dwyer
**Published:** ICSE (International Conference on Software Engineering), 2025 · [arXiv](https://arxiv.org/abs/2405.03786) · [DOI](https://doi.org/10.1109/ICSE55347.2025.00098) · [where I got it](https://arxiv.org/pdf/2405.03786)
**Read:** full paper

## Abstract
> Test oracles play a crucial role in software testing, enabling effective bug detection. Despite initial promise, neural methods for automated test oracle generation often result in a large number of false positives and weaker test oracles. While LLMs have shown impressive effectiveness in various software engineering tasks, including code generation, test case creation, and bug fixing, there remains a notable absence of large-scale studies exploring their effectiveness in test oracle generation. The question of whether LLMs can address the challenges in effective oracle generation is both compelling and requires thorough investigation.
> In this research, we present the first comprehensive study to investigate the capabilities of LLMs in generating correct, diverse, and strong test oracles capable of effectively identifying a large number of unique bugs. To this end, we fine-tuned seven code LLMs using six distinct prompts on a large dataset consisting of 110 Java projects. Utilizing the most effective fine-tuned LLM and prompt pair, we introduce TOGLL, a novel LLM-based method for test oracle generation. To investigate the generalizability of TOGLL, we conduct studies on 25 unseen large-scale Java projects. Besides assessing the correctness, we also assess the diversity and strength of the generated oracles. We compare the results against EvoSuite and the state-of-the-art neural method, TOGA. Our findings reveal that TOGLL can produce 3.8 times more correct assertion oracles and 4.9 times more exception oracles than TOGA. Regarding bug detection effectiveness, TOGLL can detect 1,023 unique mutants that EvoSuite cannot, which is ten times more than what TOGA can detect. Additionally, TOGLL significantly outperforms TOGA in detecting real bugs from the Defects4J dataset.

## Summary

### The problem
A software test has two parts. The *test prefix* runs some code (for example, push 10 onto a stack, then pop it). The *test oracle* checks the result. It is the part that says "the answer should be 10" or "popping an empty stack should throw an exception". Without a good oracle, a test runs the code but cannot tell whether it behaved correctly. There are two kinds. An *assertion oracle* checks an output value. An *exception oracle* checks that bad input triggers an error.

Writing oracles by hand is slow. Tools can generate them, but they have problems. EvoSuite, the standard search-based test generator, runs the code and writes assertions from the values it observed. These are *regression oracles*. They record what the code does now, so they cannot catch a bug that is already there. The best earlier neural tool, TOGA, learns to predict oracles from the method under test (MUT), its documentation and the test prefix. A prior study found that it produced an assertion only 38% of the time. When it did, 47% of its assertions were false positives (wrongly failing on correct code), and 81% of its exception oracles were. The authors ask whether modern code LLMs can do better. They want oracles that are *correct* (no false alarms) and *strong* (they catch real bugs).

### What they did
1. **Training data.** They took SF110, a set of 110 open-source Java projects. They ran EvoSuite on each and split every generated test so that it holds one assertion or one exception check. Each example was (test prefix, method under test, Javadoc comment if any) paired with the correct oracle. This gave 159,073 training samples (90% train, 5% validation, 5% test).
2. **Six prompts.** They fed the model different amounts of context: P1 prefix only; P2 prefix plus the Javadoc; P3 prefix plus the method signature; P4 prefix plus Javadoc plus signature; P5 prefix plus the whole method code; P6 prefix plus Javadoc plus whole method code.
3. **Seven models.** They fine-tuned (trained further on this task) seven small code LLMs, from 110M to 2.7B parameters: CodeGPT, CodeParrot, CodeGen (350M and 2B), PolyCoder (0.4B and 2.7B) and Phi-1. Each was trained with all six prompts, on 4 A100 GPUs.
4. **Pick TOGLL.** The best two models and top prompts were tried on a few unseen projects. The winner, named TOGLL, is CodeParrot-110M with prompt P6. It is smaller than CodeGen-350M but generalized better.
5. **Test on unseen code.** They used OracleEval25, 25 Java projects not used in training (202,434 assertion cases and 21,123 exception cases). They plugged each generated oracle into its test and ran it on the latest bug-free release. Any failure counts as a false positive.
6. **Strength.** They used *mutation testing* (automatically inserting small bugs, called mutants, into the code, then checking whether the tests notice). They ran PIT, a Java mutation tool, to create 69,793 mutants and compared TOGLL, EvoSuite and TOGA on the same test prefixes. They also ran the real-bug benchmark Defects4J, using TOGA's own setup for a fair comparison.

### What they found
- **Context helps, size does not.** On the validation set, average exact-match accuracy rose from about 55% (prefix only) to about 77% (with the method code). Adding the method signature mattered more than adding the Javadoc. The 110M model nearly matched the 2B and 2.7B models.
- **Correctness.** On the 25 unseen projects, the average success rate for assertions was 63% for TOGLL versus 16.4% for TOGA (3.8 times more). For exception oracles it was 93.4% versus 18.9% (4.9 times). TOGA produced no assertion about 62% of the time.
- **Diversity.** Only 9.5% of TOGLL's assertions exactly matched EvoSuite's. EvoSuite was TOGLL's training source, so this shows TOGLL did not just copy it. TOGLL used many more kinds of assertion (EvoSuite's training data was 72.8% assertEquals; TOGLL used it 40.9% of the time). It also checked different variables.
- **Mutants.** EvoSuite killed 15,985 mutants and TOGLL 13,318 (83% as many), even though TOGLL never runs the code. TOGA reached only 43% of EvoSuite's total. TOGLL killed 1,023 mutants that EvoSuite missed, against 105 for TOGA (9.7 times more). Two examples show EvoSuite asserting on a value unrelated to the mutated method, while TOGLL checked the method's result.
- **Real bugs (Defects4J).** Not counting bugs found by the test prefix alone, TOGLL found 64 bugs and TOGA found 31, a 106% gain.

### Limits
- About 5% of generated assertions do not compile. Some are junk strings.
- Assertion false positives are still 25% (7% for exceptions), better than TOGA's 47% and 81%. Many come from made-up numeric constants.
- About 3% of inputs were too long (over 600 tokens) for prompt P6.
- Only Java. Test prefixes come from EvoSuite, and TOGLL was trained on EvoSuite data. Results may not carry over to human-written tests or other languages.
- The Javadoc quality was not studied. The "unique bugs" examples were picked by hand and the authors call them anecdotal. Mutants are a stand-in for real bugs.

## Why it matters to me
AI for software testing matches my first interest angle (AI + software engineering, reliability of software). It also shows a small fine-tuned model beating a larger baseline, which is a useful pattern for system-building projects. Nothing directly linked to my LLMSniffer work beyond code-LLM familiarity.
