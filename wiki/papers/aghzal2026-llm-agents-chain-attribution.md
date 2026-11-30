---
title: "Understanding LLM Agents Requires a Chain of Attribution: On the Interplay Between Mechanistic Interpretability and Behavioral Approaches"
authors: ["Mohamed Aghzal", "Mor Geva", "Wajih Ul Hassan", "Gregory J. Stein", "Ziyu Yao"]
venue: "Preprints.org (preprint, not peer-reviewed)"
year: 2026
arxiv:
doi: "https://doi.org/10.20944/preprints202610.2861.v1"
url: "https://www.preprints.org/manuscript/202610.2861"
pdf:
full_text_read: no
professors: ["[[wajih-ul-hassan-university-of-virginia]]"]
topics: ["[[ai-agents]]", "[[ai-security]]"]
updated: 2026-11-10
---

# Understanding LLM Agents Requires a Chain of Attribution: On the Interplay Between Mechanistic Interpretability and Behavioral Approaches

**Authors:** Mohamed Aghzal, Mor Geva, Wajih Ul Hassan, Gregory J. Stein, Ziyu Yao
**Published:** Preprints.org (preprint, not peer-reviewed), 2026 · [DOI](https://doi.org/10.20944/preprints202610.2861.v1) · [where I got it](https://www.preprints.org/manuscript/202610.2861)
**Read:** abstract only (full paper not read)

## Abstract
> Not copied: the preprints.org page and PDF returned "403 / Access Denied" to my fetches, so the exact abstract text was not available. Re-fetch from the DOI link above to paste it word for word.

## Summary
Based on the abstract only; full paper not read. The points below come from a search-engine description of the abstract and a figure caption, not from the paper itself.

This is a position paper (an argument, not an experiment). It says *mechanistic interpretability* (MI: studying a model's internal parts to explain why it produces an output) works on controlled, simplified tasks but is not enough to explain LLM agents in complex settings. The authors propose combining MI with *behavioral* methods (explaining a system from its inputs and outputs). Their framework, a "chain of attribution", traces an agent's action to the component and time step that produced it, then to the input that drove it, and finally to the internals of that component's language model. They claim this gives explanations that can be traced, are causal, and can be acted on. A worked example is *indirect prompt injection* (an attacker hides instructions in content the agent reads, such as a web page or tool output). The pipeline runs: behavioral evaluation, locate the step and component, find the responsible input span, explain the internal mechanism, then intervene (filter, steer or monitor) and redeploy.

## Why it matters to me
Touches agent security (prompt injection) and understanding why agents fail, which links to the agent angle in my profile and to multilingual web-agents. Co-authors Hassan (security) and Yao (web agents) are both professors on my list.
