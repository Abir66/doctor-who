---
title: "Effective and Efficient Threat Hunting with Small Language Models"
authors: ["Saleha Muzammil", "Rahul Reddy", "Vishal Kamalakrishnan", "Hadi Ahmadi", "Wajih Ul Hassan"]
venue: "RAID"
year: 2026
arxiv:
doi:
url: "https://dartlab.org/assets/pdf/slms-for-socs.pdf"
pdf: "raw/papers/muzammil2026-threat-hunting-slms.pdf"
full_text_read: yes
professors: ["[[wajih-ul-hassan-university-of-virginia]]"]
topics: ["[[ai-security]]", "[[systems-security]]"]
updated: 2026-11-10
---

# Effective and Efficient Threat Hunting with Small Language Models

**Authors:** Saleha Muzammil, Rahul Reddy, Vishal Kamalakrishnan, Hadi Ahmadi, Wajih Ul Hassan
**Published:** RAID, 2026 · [where I got it](https://dartlab.org/assets/pdf/slms-for-socs.pdf)
**Read:** full paper

## Abstract
> Analysts in Security Operations Centers query massive telemetry streams using Kusto Query Language (KQL), but writing correct KQL demands specialized expertise that bottlenecks scaling security teams. We investigate how Small Language Models (SLMs) can enable accurate, cost-effective translation from natural language queries (NLQs) to KQL. We propose a three-knob framework spanning prompting, fine-tuning, and architecture. First, we adapt NL2KQL for SLMs with lightweight retrieval and introduce error-aware prompting that targets common parser failures with a handful of mined tips, at a fraction of the tokens KQL's full rule set would require. Second, we apply LoRA fine-tuning with rationale distillation, augmenting each NLQ–KQL pair with a brief chain-of-thought to transfer teacher reasoning. This yields an informative negative result, as neither variant surpasses targeted prompting. Third, we propose a two-stage architecture pairing an SLM drafter with a low-cost LLM judge for schema-aware refinement. We evaluate nine models (five SLMs, four LLMs) on syntax correctness, semantic accuracy, table selection, filter precision, latency, and token cost. On Microsoft's NL2KQL Defender Evaluation dataset, our two-stage approach reaches 0.987 syntax and 0.906 schema-valid ("semantic") accuracy, exceeding every baseline we run under equivalent infrastructure, and it generalizes to independently authored queries over the same schema (0.964 syntax, 0.831 schema-valid). The only baselines within 0.05 schema-valid are NL2KQL+GPT-4o (0.878) and NL2KQL+GPT-5 (0.861), which cost $2.998 and $2.018 for 230 queries against $0.213 for ours, a 9.5–14× reduction at matched accuracy. These results establish SLMs as a practical foundation for natural-language querying in security operations.

## Summary

### The problem
A Security Operations Center (SOC) is the team that watches a company's computers for attacks. Analysts there search huge piles of logs (records of what devices, emails and users did). Many use *KQL* (Kusto Query Language), Microsoft's query language for logs in its Sentinel and Defender products. KQL is hard to write correctly. It looks like SQL but works differently, and a query must use the exact table and column names of a large schema (the list of tables and their columns).

The obvious fix is to let an AI turn a plain-English question (a *natural language query*, NLQ) into KQL. Earlier work, Microsoft's NL2KQL, does this with big LLMs. That is costly and slow, and companies often cannot send security logs to an outside API. The authors ask whether *small language models* (SLMs, here open models under 10 billion parameters that can run on one machine) can do the job. Mistakes matter here: a query that filters on a wrong column silently returns nothing, so a real attack goes unseen.

### What they did
They change three things ("knobs") one at a time and keep the rest fixed.

1. **Prompting.** They rebuilt NL2KQL with cheaper parts. For each question it retrieves the most relevant tables from the schema and a couple of example question/query pairs, then asks the model. They then ran Microsoft's KQL parser over the SLM's wrong outputs and counted which errors were most common (stray markdown, half-finished fragments, operators written in the wrong position). They wrote a few short tips targeting those errors ("error-aware prompting"). That costs far fewer tokens than pasting KQL's whole rulebook. A second, longer tip set was also tried.
2. **Fine-tuning.** They trained DeepSeek Coder 6.7B with *LoRA* (a cheap way to adjust a model by training only small add-on matrices). The training data was 800 question/query pairs written by Gemini 2.0 Flash and checked by the parser. In a second version each pair also got a short step-by-step explanation from Gemini (*rationale distillation*, copying a bigger model's reasoning).
3. **Two-stage design.** The SLM (DeepSeek Coder 6.7B) writes a draft. A cheap LLM (Gemini 2.0 Flash), called the "Oracle", then fixes the draft with minimal edits. It is given the relevant schema. They also tested an Oracle without the schema.

They tested nine models (five SLMs, four LLMs: GPT-5, GPT-4o, Gemini 2.0 Flash, Phi-4) on 230 question/query pairs from Microsoft's Defender benchmark. They also tested 83 queries written independently by practitioners (Sentinel-Queries). Metrics:
- *Syntax*: does the parser accept it?
- *Semantic* (really "schema-valid"): do all columns used exist in the named tables? This is not the same as meaning the right thing.
- *Table score*, *filter column* and *filter literal* scores: how closely the tables, columns and values match the reference query.
- Latency and cost for all 230 queries.

SLM cost uses Cloudflare's public per-token price as a stand-in for hosting.

### What they found
- **Alone, SLMs fail.** With no help, SLMs were schema-valid on about 0 to 3% of queries. They invent table and column names. Adding retrieved schema raised this to 0.28 to 0.71. DeepSeek Coder was best at 0.710.
- **Error-aware tips help some.** The first tip set raised DeepSeek's syntax score from 0.862 to 0.924 and schema-valid from 0.710 to 0.753. Syntax errors fell from 427 to 210. The longer second set did worse. The authors conclude that telling a small model the rules is not the same as the model being able to check them.
- **Fine-tuning did not beat prompting (negative result).** LoRA gave 0.726 schema-valid and the reasoning version 0.716, both below the tip-prompted 0.753, at higher cost. The authors think fine-tuning teaches surface patterns but not the judgment about which columns are valid in a big, changing schema.
- **Two-stage with schema wins.** 0.987 syntax and 0.906 schema-valid, the best of all configurations they ran. The Oracle without schema was worse (0.830 / 0.537), even below the draft. It needs the schema to check against.
- **Cost.** The only baselines close in accuracy were NL2KQL with GPT-4o (0.878) and GPT-5 (0.861). They cost $2.998 and $2.018 for 230 queries, against $0.213 for the two-stage system, about 14x and 9.5x cheaper.
- **Independent queries.** On the 83 practitioner queries: 0.964 syntax, 0.831 schema-valid. But literal values (IPs, hashes, timestamps) were matched poorly (0.100), and columns weakly (0.267).

### Limits
- The system does not reach the numbers Microsoft reported for the original NL2KQL (0.993 syntax, 0.972 schema-valid). The authors blame different embedding and example-generation models and fewer examples, and say the comparison is not exact.
- It is not the cheapest: plain Gemini 2.0 Flash NL2KQL costs half as much ($0.107) and answers in 2.4 s versus 12.3 s, at 0.094 lower schema validity. The two calls in a row make latency predictable but not low.
- "Semantic" only means schema-valid. A query can run and still hunt for the wrong thing. The wrong-literal result on independent queries is dangerous, since it silently misses threats.
- One model, Gemini, makes the examples, teaches the student and acts as judge, so a shared blind spot is possible. Only the Defender schema was tested. Ports to other query languages (EQL, SPL) are proposed but not tested. SLM cost is a stand-in price, not real hosting.

## Why it matters to me
Fits the "AI used for security" angle, and the practical-systems style (cheap model drafts, bigger model checks, a parser verifies) matches how I like to build agent pipelines. Close to Prof. Hassan's provenance-based threat detection work, but this paper is about LLM tooling rather than binary or systems security.
