---
title: "Accurate and Scalable Detection and Investigation of Cyber Persistence Threats"
authors: ["Qi Liu", "Muhammad Shoaib", "Mati Ur Rehman", "Kaibin Bao", "Veit Hagenmeyer", "Wajih Ul Hassan"]
venue: "IEEE Transactions on Dependable and Secure Computing (TDSC)"
year: 2026
arxiv: "https://arxiv.org/abs/2407.18832"
doi: "https://doi.org/10.1109/TDSC.2026.3689905"
url: "https://dartlab.org/assets/pdf/cpd-final.pdf"
pdf: "raw/papers/liu2026-cyber-persistence-threats.pdf"
full_text_read: yes
professors: ["[[wajih-ul-hassan-university-of-virginia]]"]
topics: ["[[systems-security]]"]
updated: 2026-11-10
---

# Accurate and Scalable Detection and Investigation of Cyber Persistence Threats

**Authors:** Qi Liu, Muhammad Shoaib, Mati Ur Rehman, Kaibin Bao, Veit Hagenmeyer, Wajih Ul Hassan
**Published:** IEEE TDSC, 2026 · [arXiv](https://arxiv.org/abs/2407.18832) · [DOI](https://doi.org/10.1109/TDSC.2026.3689905) · [where I got it](https://dartlab.org/assets/pdf/cpd-final.pdf)
**Read:** full paper (published TDSC version)

## Abstract
> In Advanced Persistent Threat (APT) attacks, achieving stealthy persistence within target systems is often crucial for an attackerś success. This persistence allows adversaries to maintain prolonged access, often evading detection mechanisms. Recognizing its pivotal role in the APT lifecycle, this paper introduces Cyber Persistence Detector (CPD), a novel system dedicated to detecting cyber persistence through provenance analytics. CPD is founded on the insight that persistent operations typically manifest in two phases: the "persistence setup" and the subsequent "persistence execution". By causally relating these phases, we enhance our ability to detect persistent threats. First, CPD discerns setups signaling an impending persistent threat and then traces processes linked to remote connections to identify persistence execution activities. A key feature of our system is the introduction of pseudo-dependency edges (pseudo-edges), which effectively connect these disjoint phases using data provenance analysis, and expert-guided edges, which enable faster tracing and reduced log size. These edges empower us to detect persistence threats accurately and efficiently. Moreover, we propose a novel alert triage algorithm that further reduces false positives associated with persistence threats. Evaluations conducted on well-known datasets demonstrate that our system reduces the average false positive rate by by 93% compared to state-of-the-art methods.

## Summary

### The problem
An *APT* (advanced persistent threat) is a long, patient attack, often by a well-funded group. The attacker gets in, then makes sure they can come back later even after a reboot or a password change. This is called *persistence*. Examples are a Windows Registry "run key" that launches a program at log-on, or a scheduled task. The SolarWinds attack used scheduled tasks this way. The paper cites MITRE data saying persistence appeared in about 75% of attacks in 2022.

Attackers work "low and slow": get in, set up persistence, disconnect, wait, then reconnect. The setup and the later reconnection happen far apart in time, so they look like unrelated events in the logs.

Existing tools handle this badly.
- *Rule-based detectors* (SIEM rules from Elastic, Sigma, Google Chronicle) alert whenever a sensitive feature is touched. A normal user adding a startup program triggers the same alert as an attacker. Analysts then drown in false alarms: they spend about 30 minutes per alert and up to 99% can be false. To cut noise, rules often allowlist whole folders, which lets real attacks slip through.
- *Provenance-based detectors* (PIDS) turn system audit logs into a *provenance graph* (a graph of which process started, read or wrote which file, and which network connection). They trace cause and effect through it. But the setup and the later execution look disconnected, so these tools see two small, low-scoring fragments instead of one attack. Learning-based ones also need training data and can be fooled.

### What they did
They built **CPD (Cyber Persistence Detector)**. It rests on one observation from studying the MITRE ATT&CK catalogue of persistence techniques: every working persistence attack has two phases. First a *setup* (e.g. creating a run key) and then an *execution* (e.g. a remote connection started because of that key). Setup alone is just preparation. The execution shows the attacker's real intent.

CPD works in three stages and needs no training data:
1. **Find setups.** Hand-written detection rules, based on MITRE, flag any persistence setup in the logs. This stage is deliberately over-sensitive.
2. **Link setup to execution with a pseudo-edge.** For processes that make or receive remote connections (reverse shells, SSH, PowerShell), CPD traces backward through the provenance graph. If the process matches a persistence execution pattern and lines up with an earlier setup, CPD adds a *pseudo-dependency edge* joining the two. This gives one connected attack graph. If no remote connection ever follows a setup, no alert is raised. That removes most benign cases, like a user's own startup entry.
3. **Triage alerts.** The rest are scored. The idea is that persistence is only one step of a longer attack chain. CPD looks near the alert for other attack steps (discovery, privilege escalation, lateral movement and so on) and combines them into a threat score. Alerts are ranked so analysts can handle the top ones within their budget.

A second idea is **expert-guided edges**. Normal logs miss some links between processes, because inter-process messages (Windows ALPC) are not logged. Collecting ALPC logs fixes that but takes a lot of storage. Instead CPD adds edges using expert knowledge of how Windows creates processes and applies policy. This lets it skip ALPC logs.

Implementation: Elasticsearch for searching logs, Python NetworkX for graphs, Sysmon and Windows Security Audit logs on Windows, Auditd on Linux.

Evaluation data: the public DARPA E5 (Fivedirections) and DARPA OpTC datasets, which contain few real persistence attacks (OpTC: 3 instances, only one complete; they used 50 of its 500 machines). Also ATLASv2, which has no real persistence attack but has alerts from a commercial EDR (VMware Carbon Black). They also built three new datasets by running MITRE's published emulation plans for the APT29 and Sandworm groups on a Windows domain network. They compared against SIEM rules (Elastic, Sigma, Chronicle), the commercial VMware CBC EDR, and five learning-based PIDS (KAIROS, FLASH, MAGIC, ORTHRUS, VELOX), which they fine-tuned and ran five times each.

### What they found
- **Fewer false alarms.** CPD cut the average false positive rate by 93% against the baselines. Against the open-source SIEM rules, it went from thousands of false alerts per dataset to dozens. The stage 3 triage alone removed on average 83% of the false positives left after stage 2.
- **Missed attacks.** Elastic's rules missed all three persistence instances in OpTC. They allowlist whole directories such as `C:\Program Files\` and use hard-coded strings. CPD caught all three in stage 1 and dropped the two incomplete ones in stage 2, leaving only the true one. Sigma produced too many alerts, partly because the repository has many near-duplicate rules. Chronicle had fewer alerts but a few misses.
- **Versus a commercial EDR.** Without even using stage 3, CPD had 80% fewer false positives than VMware CBC on ATLASv2.
- **Versus learning-based PIDS** on OpTC host 0501: KAIROS, FLASH and MAGIC flagged the setup but not the execution. ORTHRUS and VELOX missed both, in every run. CPD used at most half the memory and was at least 39 times faster.
- **Log size.** Expert-guided edges cut log volume by 37% on average compared to collecting ALPC logs.
- **Speed.** Over 95% of rules matched in under half a second. Over 90% of pseudo-edges were built in under 11 seconds. Over 95% of alerts were investigated in under 140 seconds on OpTC (under 42 seconds on the other datasets).
- **Readable output.** CPD produces a short attack graph with the setup on top and execution below, joined by the pseudo-edge. The paper shows a WMI event-subscription attack as an example.

### Limits
- CPD does not cover all persistence techniques. It cannot detect attacks that happen before the OS loads (bootkits), as with other provenance-based tools that trust the OS. Cloud persistence would need a different approach. macOS is untested. The authors argue the uncovered ones are not in the top 10 most misused techniques.
- It relies on MITRE ATT&CK, so its rules and indicator list must be updated by hand when new techniques appear (the authors say this takes minutes). It does not guarantee finding novel persistence techniques.
- Real persistence attacks are rare in public datasets, so the test set is small. The authors built emulated data themselves. No direct comparison with older heuristic PIDS (Holmes, RapSheet) was possible, because those were evaluated on data without persistence attacks.
- The ranking metrics (cPrecision@k, NDCG@k) are only shown for CPD, since the baselines do not rank alerts. The authors say this gives only a limited picture. One author overlap with FLASH is declared.

## Why it matters to me
Nothing direct. It is system-security work on [[wajih-ul-hassan-university-of-virginia]]'s side (provenance-based attack detection), close to the [[systems-security]] topic. The false-positive-reduction angle is loosely related to detection work like LLMSniffer.
