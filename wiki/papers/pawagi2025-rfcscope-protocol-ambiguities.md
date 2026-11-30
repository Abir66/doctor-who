---
title: "RFCScope: Detecting Logical Ambiguities in Internet Protocol Specifications"
authors: ["Mrigank Pawagi", "Lize Shao", "Hyeonmin Lee", "Yixin Sun", "Wenxi Wang"]
venue: "ASE"
year: 2025
arxiv:
doi: "https://doi.org/10.1109/ase63991.2025.00106"
url: "https://wenxiwang.github.io/papers/rfcscope/rfcscope_paper.pdf"
pdf: "raw/papers/pawagi2025-rfcscope-protocol-ambiguities.pdf"
full_text_read: yes
professors: ["[[wenxi-wang-university-of-virginia]]", "[[yixin-sun-university-of-virginia]]"]
topics: ["[[ai-for-software-engineering]]"]
updated: 2026-11-10
---

# RFCScope: Detecting Logical Ambiguities in Internet Protocol Specifications

**Authors:** Mrigank Pawagi, Lize Shao, Hyeonmin Lee, Yixin Sun, Wenxi Wang
**Published:** ASE (IEEE/ACM International Conference on Automated Software Engineering), 2025 · [DOI](https://doi.org/10.1109/ase63991.2025.00106) · [where I got it](https://wenxiwang.github.io/papers/rfcscope/rfcscope_paper.pdf)
**Read:** full paper

## Abstract
> Internet protocol specifications, published as Requests for Comments (RFCs) by the IETF organization, are essential to ensuring the interoperability, security, and reliability of the Internet. However, ambiguities in these specifications, particularly logical ambiguities such as inconsistencies and under-specifications, can lead to critical misinterpretations and implementation errors. Unfortunately, such ambiguities remain largely overlooked and challenging to detect with existing tools.
>
> In this paper, we present the first systematic study of verified technical errata from Standards Track RFCs over the past 11 years, identifying seven distinct subtypes of logical ambiguities. Building on these insights, we introduce RFCScope, the first scalable framework for detecting logical ambiguities in RFCs. RFCScope employs large language models (LLMs) through a modular pipeline that constructs targeted cross-document context, partitions specifications to preserve semantic integrity, applies bug-type-aware prompts for detection, and filters out false positives using structured reasoning validation.
>
> RFCScope uncovers 31 new logical ambiguities spanning all seven subtypes across 14 recent RFCs. Eight of these have been confirmed by RFC authors, with three officially verified as technical errata. Our results demonstrate that RFCScope offers a practical solution for improving the clarity, consistency, and reliability of protocol standards through ambiguity detection.

## Summary

### The problem
Internet protocols (the rules that let computers talk to each other, such as DNS or QUIC) are written down in documents called RFCs ("Requests for Comments"), published by the IETF, the Internet's standards body. Engineers build software from these documents. If an RFC contradicts itself, or leaves something out, two teams can read it differently and build systems that do not work together, or that have security holes.

Earlier tools mostly caught *linguistic* ambiguity: a sentence that can be read two ways, found with hand-written grammar rules. The authors focus on *logical* ambiguity, which is harder. It comes in two kinds. *Inconsistency* means the text says contradictory things. *Under-specification* means something needed is missing or undefined. These problems often spread over several sections, several RFCs, or hidden assumptions, so a tool has to read a lot of text at once. RFCs are long and often do not fit in an LLM's input window, and LLMs also make up plausible but wrong claims.

### What they did
**Step 1: a study of real errata.** Errata are official error reports filed against published RFCs. The authors read all 273 errata from Standards Track RFCs over 11 years that were marked both "verified" and "technical". By hand, they sorted them into seven subtypes:
- Inconsistency (202 cases): I-1 direct inconsistency within or across documents (119), I-2 indirect inconsistency, where the conflict must be inferred (70), I-3 conflict with commonly accepted knowledge (13).
- Under-specification (37 cases): U-1 undefined terms (7), U-2 incomplete constraints, shown by implementation experience (15), U-3 indirect under-specification (10), U-4 missing or wrong references (5).
They also found that these errors often come from dependencies across sections, references to other documents, unstated domain assumptions, and feedback from real implementations.

**Step 2: RFCScope, an LLM pipeline with four parts.**
1. *Context Constructor.* Pulls in the other RFC sections and referenced documents that matter. It uses GPT-4o to match references and make keyphrases, and GPT-4o Search to summarize references that are not RFCs.
2. *Partitioner.* Cuts the RFC plus its context into pieces that fit the model's window (a 175,000-token limit per piece, within a 200,000-token window). It cuts at section boundaries and only goes as deep as needed.
3. *Analyzer.* Uses OpenAI's o3-mini reasoning model. Its prompts contain the seven subtypes, examples from the study, and instructions on what not to report. It must give evidence and its reasoning steps.
4. *Evaluator.* A second LLM pass that re-checks the Analyzer's reasoning and drops reports that look wrong, so hallucinated reports get filtered out.
Finally, the authors manually check what is left (about 5 minutes per report).

**Step 3: evaluation.** They ran it on the 20 most recent RFCs available at the time (for example RFC 9460 on DNS service bindings). They checked findings with their group, then contacted RFC authors. If the authors encouraged it, they filed an official erratum.

### What they found
- The Analyzer produced 281 reports. The Evaluator removed 144, leaving 137. Manual inspection removed 106 more, leaving **31 new ambiguities in 14 of the 20 RFCs**. None had been reported as errata before.
- The 31 cover all seven subtypes: 17 inconsistencies (5 direct, 10 indirect, 2 against common knowledge) and the rest under-specifications.
- **Eight were confirmed by RFC authors.** Three were confirmed and officially verified as technical errata (Errata 8431, 8426 and 8590). Two were confirmed as worth clarifying but not formal errata. Three were explained as intentional design choices.
- *Ablation* (removing one part at a time to see what it adds): removing any of the Analyzer's domain knowledge, the Context Constructor or the Partitioner cuts the number of findings. The Partitioner matters most, then the Context Constructor, then the domain knowledge.
- *Baseline:* the only comparable earlier method (Mahbub et al., which prompts GPT-4 generically) found just 1 ambiguity on the same RFCs. The authors say this is because it has no guidance on the bug types and no step-by-step reasoning.

### Limits
- The Evaluator may throw out real bugs. The authors read 71 discarded reports across ten RFCs and found one possibly valid bug. So precision looks good, but some misses likely remain. They plan a second Evaluator.
- The seven subtypes come from past errata, so other kinds of flaw are less likely to be found.
- Reference summaries are written by an LLM and may add noise.
- Checking by hand and with RFC authors is slow. Only 8 of 31 findings had a confirmation at the time of writing, since authors are contacted gradually.
- The comparison has only one baseline. Final precision is not reported as a single figure: the 31 are what survives manual review.

## Why it matters to me
An LLM pipeline for finding bugs in specifications, with a step to filter out hallucinations. That fits the "AI for software engineering" and "reliability of AI systems" angles in [[profile]]. Nothing direct to my work pages.
