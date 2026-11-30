---
title: "Catch Me If You Can: Detector-Resistant Evasion via Semantics-Preserving Command Re-Realization"
authors: ["Muhammad Shoaib", "Hare Sudhan Muthusamy", "Tareq Alkhatib", "Wajih Ul Hassan"]
venue: "IEEE Symposium on Security and Privacy (S&P 2026)"
year: 2026
arxiv:
doi:
url: "https://dartlab.org/assets/pdf/spectra.pdf"
pdf: "raw/papers/shoaib2026-catch-me-evasion.pdf"
full_text_read: yes
professors: ["[[wajih-ul-hassan-university-of-virginia]]"]
topics: ["[[systems-security]]"]
updated: 2026-11-10
---

# Catch Me If You Can: Detector-Resistant Evasion via Semantics-Preserving Command Re-Realization

**Authors:** Muhammad Shoaib, Hare Sudhan Muthusamy, Tareq Alkhatib, Wajih Ul Hassan
**Published:** IEEE Symposium on Security and Privacy (S&P), 2026 · [where I got it](https://dartlab.org/assets/pdf/spectra.pdf)
**Read:** full paper

## Abstract
> Red teams require evasion techniques to test Security Information and Event Management (SIEM) detection rules, yet existing approaches are (1) manual, (2) rely on string-level obfuscations (such as encoding schemes and quoting tricks) that are easily reversed by de-obfuscators, and (3) provide limited rule coverage. This leaves unexplored semantic-preserving evasions that achieve identical effects through different utilities, preventing assessment of whether rules detect attack intent or merely surface patterns. We present SPECTRA, an automated evasion generator that preserves attack effects while transforming command-line realization through functionally equivalent utilities and argument structures. By reasoning over semantic representations rather than syntactic patterns, SPECTRA automatically generates more durable and effective evasions. On Windows Sigma process_creation rules, SPECTRA achieves 72.9% rule coverage compared to 37.6% for AMIDES (the state-of-the-art method), with only 4.5% of evasions reversed by de-obfuscators versus 78.1% for AMIDES (17.4 times more resistant). When evaluated against the state-of-the-art evasion detector at its zero-false-positive operating point, SPECTRA achieves a detection rate of only 22.7% compared to 69.9% for AMIDES. SPECTRA also outperforms five general-purpose LLMs across metrics.

## Summary

### The problem
Companies watch their computers with a *SIEM* (Security Information and Event Management system). It collects logs of what programs run and raises an alert when a log entry matches a *detection rule*. *Sigma* is a common format for writing such rules. A typical rule says: "alert if a process starts with a command line containing `certutil -urlcache`".

*Red teams* are security staff who play the attacker to test these defences. They need to know: does a rule catch the attacker's *intent*, or only one particular way of typing the command? To test this, they write evasions, which are commands that do the same harm but no longer match the rule.

Existing methods have three weaknesses:
- They are manual. An analyst reads each rule and handcrafts variants. The best earlier system, AMIDES, made evasions for only 37.6% of the 292 Windows rules in its benchmark, so 62.4% went untested.
- They only change the surface of the string: Base64 encoding, extra quotes, carets in CMD. Free *de-obfuscators* (tools that undo such tricks) restore the original text, and the rule fires again. 78.1% of AMIDES evasions were undone this way. A learned *evasion detector* from the same work also flagged 69.9% of them.
- They set off other rules by accident. AMIDES evasions caused 79 unintended alerts.

### What they did
They built SPECTRA (Semantics-Preserving Command Transformations for Rule Avoidance). It does not disguise the text. It swaps in a different Windows program that does the same job. For example, a rule watches for `certutil` downloading a file. SPECTRA produces a `curl.exe` command with the right flags that downloads and saves the same file.

Inputs are a Sigma rule, a command that triggers it (taken from public attack logs such as Mordor and Splunk attack_data), and a reference library of documented Windows utilities (LOLBAS, ss64 and Microsoft docs). It works in four steps:
1. **Rule Effect Extractor.** A trained tagger (a BiLSTM-CRF, a small neural sequence model) splits the command into flags and values, such as paths and URLs. A classifier maps them to basic actions like "fetch from network" or "write file". The result is an *effect graph*, a summary of what the command does. It also records an *avoid set*, the literal strings from the rule that must not reappear. Two extractor runs must agree, or the command is dropped.
2. **Reference Processor.** It does the same for the documented utilities. It also learns each utility's *argument schema*, meaning which flags are required and what values they take, from both examples and documentation text, and keeps only schemas where the two views agree.
3. **Effect Matching Engine.** It indexes utilities by their effects and looks up those that can do what the seed command does. It prefers a different program, not a near-copy.
4. **Evasion Synthesizer.** It ranks candidates, picks one, fills in concrete arguments without the avoid-set strings, and checks the result. It retries up to three times.

They tested on the same 292 Windows Sigma `process_creation` rules that AMIDES used. They compared against AMIDES and five general-purpose LLMs (DeepSeek-V3, Claude 3.7 Sonnet, Gemini Flash 2.0, GPT-4.1, o4-mini) given the same prompt.

### What they found
- **Coverage:** SPECTRA made evasions for 213 rules (72.9%), against 110 (37.6%) for AMIDES. 97.2% of its commands passed a basic Windows syntax check.
- **De-obfuscation:** Only 36 of 804 SPECTRA commands (4.5%) were undone, against 400 of 512 (78.1%) for AMIDES. That is 17.4 times more resistant.
- **Side alerts:** Both systems bypassed the target rule every time. SPECTRA caused 31 alerts in total, against 79. It fully evaded 208 rules (71.2%), against 108 (37.0%), and had 4.9 times fewer alerts per fully evaded rule.
- **Detector:** At the AMIDES detector's zero-false-positive setting, it flagged 22.7% of SPECTRA evasions, against 69.9% of AMIDES ones. That detector was tuned on AMIDES-style data.
- **They run:** The commands were actually executed on Windows. 94.9% of individual evasions ran without a syntax or usage error.
- **Same meaning:** By the paper's own effect extractor, 93.1% of seed and variant pairs have the same effects. There was no human labelling.
- **Ablations:** Removing each component one at a time made results worse overall. Gaining coverage without the quality checks raised brittleness and side alerts.
- **New rules:** On 10 random rules from a newer Sigma release, with no retuning, SPECTRA produced evasions for 8. Seven of these ran correctly and none was caught by the AMIDES detector.
- **LLMs:** Several LLMs returned an answer for every rule, so their raw coverage was higher. SPECTRA was still better on valid commands, side alerts and fully evaded rules.

### Limits
- Only Windows `process_creation` rules are tested. Rules over several linked events (process trees, provenance graphs) are out of scope.
- Other rule types (file, registry, network), other rule languages (Elastic, Splunk) and Linux would need new adapters. These are not tested.
- It only swaps single utilities. It does not build wrappers such as `cmd /c` or pipes.
- Semantic equivalence is judged by the paper's own extractor (95.2% precision on a check), not by humans or full execution checks.
- The LLM baselines used default settings and old model versions. The authors say tuned prompts or fine-tuning could do better.
- The tool helps attackers as well as defenders. The authors have an ethics section on this, and suggest behaviour-based detection as the defence.

## Why it matters to me
Mostly a "maybe" area for me: traditional systems security with no AI-agent angle, since it uses small trained models rather than LLMs. The red-team testing idea is loosely related to angle 2 (attacks, testing and evaluation).
