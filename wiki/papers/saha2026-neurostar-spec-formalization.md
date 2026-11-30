---
title: "NeuroSTAR: Automata-guided Neuro-symbolic Specification Formalization"
authors: ["Joy Saha", "Trey Woodlief", "Sebastian Elbaum", "Matthew B. Dwyer"]
venue: "arXiv (cs.FL)"
year: 2026
arxiv: "https://arxiv.org/abs/2609.03161"
doi:
url: "https://arxiv.org/pdf/2609.03161"
pdf: "raw/papers/saha2026-neurostar-spec-formalization.pdf"
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]"]
topics: ["[[formal-methods]]", "[[neurosymbolic-ai]]"]
updated: 2026-11-10
---

# NeuroSTAR: Automata-guided Neuro-symbolic Specification Formalization

**Authors:** Joy Saha, Trey Woodlief, Sebastian Elbaum, Matthew B. Dwyer
**Published:** arXiv (cs.FL), 2026 · [arXiv](https://arxiv.org/abs/2609.03161) · [where I got it](https://arxiv.org/pdf/2609.03161)
**Read:** full paper

## Abstract
> Automated translation of natural language (NL) descriptions into Linear Temporal Logic over finite traces (LTLf) is a prerequisite for automated formal verification of a system's dynamic behavior. Several LLM-based methods have recently shown potential for this task. However, they struggle with the nuance of natural language descriptions, which can lead LLMs to only partially capture the intended meaning. To address this limitation, we propose NeuroSTAR (Automata-guided Neuro-symbolic Specification Formalization), an NL-to-LTLf framework that builds on two insights. First, it leverages multiple generators to obtain diverse LTLf candidates. Second, it uses an automata-theoretic semantic comparison based on DFA traces to identify behavioral disagreements that guide formula refinement. We evaluate NeuroSTAR and show that it improves NL-to-LTLf translation performance by 8-18 percentage points relative to the prior state-of-the-art (SoTA) on unambiguous benchmarks. We further study its applicability to a body of driving law text, a complex, realistic, and reference-free domain critical for autonomous-vehicle specification. This study shows that NeuroSTAR can capture the necessary temporal semantics in 83.9% of the driving law sections, which demonstrates the effectiveness of automata-guided reference-free refinement in formalization.

## Summary

### The problem
To check automatically that a system (a robot, a self-driving car) behaves correctly, you need its rules written in a formal language, not in English. One common choice is *LTLf* (Linear Temporal Logic over finite traces). It states rules about sequences of events, such as "always stop until the ambulance has passed". The basic units are *atomic propositions* (APs): yes/no facts like `ego_stopped`. Most real requirements exist only as English text, so people want an LLM to translate the English into LTLf.

LLMs usually produce formulas that parse, but they often miss the meaning. English is vague ("first go to A, then B": does B count if it held earlier?). Earlier tools either learn patterns from training data or ask one LLM once. None of them use the fact that LTLf has exact semantics, which can be computed on.

### What they did
**Benchmark audit.** While replicating the previous best method, ADARULE, the authors checked the four datasets used in earlier work (ConfoNL, SynthNL, LangNL, SpecNL). They found:
- 76% of LangNL's test pairs were exact duplicates of training pairs.
- Some formulas were wrong or trivially true/false.
- Some sentences had two valid readings (temporal ambiguity, anaphoric ambiguity, i.e. unclear "there"/"it").

They filtered the data and built "strict" versions that drop ambiguous pairs. Up to 48% of entries were removed, and 4.3% of the rest were reworded.

**The NeuroSTAR loop.**
1. Several LLM generators (Gemini 3.5 Flash and Kimi K2.5, each at temperatures 0.1 and 0.9) each write a candidate LTLf formula from the English text and a list of allowed APs. Formulas with bad syntax or made-up APs are sent back for repair.
2. Each candidate is compiled into a *DFA* (a small state machine that accepts exactly the event sequences the formula allows). Set operations on DFAs give "difference automata". They describe traces that one candidate accepts and all others reject, and the reverse.
3. A few concrete example traces (5 per set; picked by an optimizer to cover as many transitions as possible) are taken from those differences.
4. LLM judges (Kimi K2.5, majority vote) look at each trace and answer: is this behaviour intended by the English text? Judging one concrete trace is easier than writing a whole formula.
5. The verdicts become feedback ("remove this behaviour", "add that one"), and the generators try again with the full anonymised candidate set shown.
6. It stops when enough candidates are stable under feedback and the "middle" formula is close to another candidate, or after a maximum number of rounds.

**Baselines:** ADARULE (retrieves learned guidelines), LfF (learns from failures), and plain 5-shot prompting with the same LLMs.

**Real-world test.** They used 108 sections of the Virginia driving code (average 273 words each, versus 9 for ConfoNL). No correct formulas exist for these. An LLM (Claude Sonnet 4.6) built a library of 352 APs. For each output they took the shortest trace that violates the formula and had three human raters (two, plus a third on disagreement) judge whether it also violates the law as written.

### What they found
- Accuracy (formula equivalent to the ground truth, checked with the Spot tool) on filtered data: ConfoNL 87.8% (ADARULE 77.6%, 5-shot 86.2%), SpecNL 92.9% (tied with ADARULE), LangNL 94.1% (tied with ADARULE). On SynthNL, ADARULE wins, 78.9% to 75.8%. The authors say its training lets it memorise the eight patterns the synthetic data comes from.
- On strict (unambiguous) data: ConfoNL 96.4% (ADARULE 88.1%) and SynthNL 100% (ADARULE 81.6%).
- The abstract's "8-18 points" gain is against the prior best method, ADARULE. Against plain few-shot prompting the gain is small: 1.6 points on ConfoNL, 3.0 on strict ConfoNL.
- Driving laws are much harder than existing benchmarks. Candidates from different LLMs agreed in behaviour for only 25% of laws, versus 87% for ConfoNL.
- 107 of 108 laws converged, all by iteration 8. One was trivially true. Of the other 106, 89 (83.9%) had a valid violating trace. The formulas handled "unless/except" clauses, "until" obligations, vehicle classes, and several road users at once.

### Limits
- The driving-law check is only a necessary condition: one violating trace per law is judged. It does not show the whole formula is right. Raters were authors.
- Main failure: the AP list was missing needed facts, so, for example, all "aggressive driving" cases collapsed into one AP. Numeric limits (speeds, fines) and place-specific rules were also lost.
- If all generators make the same wrong formula, the loop stops and returns it.
- Results depend on tuned thresholds and trace budgets, and on possible leftover errors in the cleaned datasets.
- The method is a pipeline of several LLM calls. Gains over simple few-shot prompting on the old benchmarks are modest.

## Why it matters to me
Mostly adjacent: it is LLMs plus formal methods for verifying autonomous vehicles. It touches angle 1 (AI helping with software specs and checking) and the "LLM guesses, symbolic tool checks" pattern. Nothing direct to multilingual web-agents or my other work.
