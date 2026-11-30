---
title: "A First-Principles Evaluation of Graph-Based Network Intrusion Detection Systems"
authors: ["Rui Zhao", "Wajih Ul Hassan"]
venue: "ACM CCS"
year: 2026
arxiv:
doi: "https://doi.org/10.1145/3830454.3846576"
url: "https://dartlab.org/assets/pdf/gids-eval.pdf"
pdf: "raw/papers/zhao2026-graph-nids-evaluation.pdf"
full_text_read: yes
professors: ["[[wajih-ul-hassan-university-of-virginia]]"]
topics: ["[[graph-learning]]", "[[systems-security]]"]
updated: 2026-11-10
---

# A First-Principles Evaluation of Graph-Based Network Intrusion Detection Systems

**Authors:** Rui Zhao, Wajih Ul Hassan
**Published:** ACM CCS, 2026 · [DOI](https://doi.org/10.1145/3830454.3846576) · [where I got it](https://dartlab.org/assets/pdf/gids-eval.pdf)
**Read:** full paper

## Abstract
> Graph-based network intrusion detection systems (GIDS) report strong benchmark detection metrics, but those metrics establish little about deployability. We approach the problem from first principles: rather than inheriting the preprocessing, windowing, and thresholding conventions of each published system, we ask what a controlled comparison requires and impose it uniformly. The result is GIDS-Eval, an evaluation framework that decomposes a GIDS into six interchangeable stages and turns those conventions into explicit experimental variables, so reported performance can be attributed to individual stages instead of whole pipelines. We survey nine representative GIDS, reimplement five of them within GIDS-Eval, and evaluate them on four datasets under one matched protocol. We identify nine recurring evaluation gaps and quantify the impact of each: two crafted edges achieve full evasion against three of the eight detector–dataset pairs with anything to hide; the snapshot window alone accounts for a mean 38.3% relative swing in average precision (AP); aligning preprocessing across systems moves AP by up to 61.8 percentage points for a single detector; and none of the 18 detector–dataset pairs we replay can alert as events arrive. We introduce GIDS-Lite, an encoder-free control built in the same framework, which ranks first by AP on two of the four datasets at up to 575× lower runtime. Architectural complexity is therefore not a consistent driver of detection quality under our matched protocol on current benchmarks, but it does enlarge the runtime, calibration, and attack surfaces operators must defend.

## Summary

### The problem
A *network intrusion detection system* watches network traffic and raises an alert when an attacker is active. Newer systems, called *graph-based* (GIDS), turn traffic into a graph: machines are nodes and connections are edges. They then use *graph neural networks* (neural nets that learn from a node's neighbours) and *temporal models* (which track how the graph changes over time). The goal is to catch attacks that span many steps, such as an attacker moving from one machine to the next.

These papers report very high scores on public datasets. But each paper uses its own preprocessing, its own time window for cutting traffic into graphs, its own way of picking the alert threshold, and its own metrics. So scores cannot be compared across papers. Nobody can tell whether the fancy graph and temporal parts help at all. High benchmark scores also say little about whether the system would work in a real network. Two earlier studies came close: one re-ran five GIDS as black boxes, and one showed that a simple model matches complex systems for *provenance-based* detection (detection from logs of what programs did on a machine). Neither explained what drives the results for network traffic.

### What they did
1. **A framework, GIDS-Eval.** They split every GIDS into six stages: feature extraction, graph building, featurization (attaching numbers to nodes and edges), encoding, decoding (turning learned vectors into an anomaly score), and the training loss. One config file picks a module for each stage. Stages are cached, so changing one stage reruns only what depends on it.
2. **Systems.** They surveyed nine GIDS and re-implemented five (Argus, Euler, Pikachu, VGRNN, Anomal-E) by wrapping the authors' released code, without changing the detector logic. They checked the wrappers against the original code.
3. **Datasets.** Four: Campus (a large campus gateway trace with injected attack campaigns), LANL (login and flow data with red-team activity), OpTC (a simulated enterprise), and CI-2017 (lab traffic with scripted attacks). Train, validation and test splits keep time order.
4. **Experiments.** 1,370 jobs in total. 960 of them are a grid of 240 component combinations on each dataset. The rest are sweeps for nine "evaluation gaps" (EG1 to EG9), each changing one factor at a time.
5. **A control, GIDS-Lite.** It has no graph or temporal encoder. It builds a vector for each network event and scores it with PCA (a classic method that compresses data) by how badly the event is reconstructed. One fixed setting, chosen on validation data only, is used on all datasets.
6. **Metrics.** Mainly *average precision* (AP, which rewards ranking attacks above normal events and suits rare attacks). Also *campaign detection rate* (CDR), the share of attack campaigns with at least one alert.

### What they found
- **Snapshot window (EG1).** Changing only the time window used to build graphs swings AP by a mean of 38.3%. 11 of 16 detector-dataset pairs swing by more than 20%. Argus on OpTC drops from 0.760 AP at a 6-minute window to 0.033 at 150 minutes. The best window differs across systems and datasets.
- **Threshold choice (EG2, EG3).** Two systems set the alert threshold from a random sample, so different random seeds change which attacks are caught. True-positive rate varies by up to 70.4 points for Euler on Campus. One system (Pikachu) picks its threshold from the test data itself. With a threshold fixed beforehand, its campaign detection on LANL falls from 59.6% to 0%.
- **Edge features (EG4).** In Argus, adding edge features is not reliably helpful. On OpTC it cuts AP from 0.760 to 0.033. Attack and benign edge features are almost identical (cosine similarity 0.979 to 1.000).
- **Cost (EG5).** Runs reach 49.3M input events, 17.3 hours and 102.2 GB of memory. Reduced-size tests do not predict full-size cost.
- **Attack robustness (EG6).** Using an existing evasion attack that inserts a few benign-looking "covering" edges, the authors hide detections. In 8 of 12 detector-dataset pairs the detector flags some attack edges. In 6 of those 8, every flagged edge is hidden with 20 inserted edges or fewer, and in 3 with only 2. The original papers tested clean traffic only.
- **Components (EG7).** Across the 240-config grid, no single feature type, encoder, temporal model or training target wins everywhere. On LANL, removing the graph encoder is the best choice.
- **Preprocessing (EG8).** Giving all systems the same preprocessing changes AP by up to 61.8 points for one detector (for example Euler on LANL goes from 0.035 to 0.423).
- **Real-time (EG9).** None of 18 pairs can alert as events arrive. 14 are batch-only and 4 are near real time. Median wait to form a graph is 40 minutes at 1x replay.
- **GIDS-Lite.** It ranks first by AP on two of four datasets, with up to 575x lower runtime than the slowest system. Pikachu and VGRNN win the other two. It also lacks the graph-scoring path that the evasion attack uses.

The authors' conclusion is not that simple always wins. Extra graph and temporal complexity must be shown to pay for itself under a shared protocol.

### Limits
- Only five of nine systems were re-implemented; others lacked code or were too slow or supervised.
- Robustness was tested with one attack. The authors say that cannot settle how robust these systems are.
- Datasets mix several factors (network, logging, attack type), and Campus attacks are injected scripts, so it is unclear why a model wins on one dataset.
- They did not evaluate alert explanations. VGRNN is a general dynamic-graph model, not a purpose-built detector.
- The result holds for current benchmarks; GIDS-Lite is a control, not a proposed detector.

## Why it matters to me
Angle 2 (security and reliability of AI systems, evaluation): a careful look at how weak evaluation and attacks undermine ML-based security tools, from the group of [[wajih-ul-hassan-university-of-virginia]]. Nothing direct for my work pages.
