---
name: Wenxi Wang
other_names: 
university: "[[university-of-virginia]]"
department: [CS]
position: assistant
shared_background: unknown
topics: ["[[ai-for-software-engineering]]", "[[formal-methods]]", "[[software-testing]]", "[[llm-evaluation]]", "[[neurosymbolic-ai]]"]
fit: high
status: researched
taking_students: yes
priority: 2
email_type: generic
papers_per_year: 2
homepage: https://wenxiwang.github.io
scholar: 
dblp:
email: wenxiw@virginia.edu
sources: [https://wenxiwang.github.io, https://wenxiwang.github.io/lab.html, https://wenxiwang.github.io/recruit.html, raw/2026-11-10-university-of-virginia-faculty.md, raw/2026-11-10-wenxi-wang-university-of-virginia-recruiting.md]
updated: 2026-11-10
---

# Wenxi Wang

## Summary
Assistant Professor in CS at [[university-of-virginia]], leads the Hiprel Lab. Works where LLMs meet formal verification and testing: benchmarks for verifiable code generation, LLMs reasoning about Rust proofs, constrained code generation, LLM-based mutation testing. Explicitly hiring Fall 2027 PhDs, but prefers students with SAT/SMT or formal-verification experience.

## Quick look
**go** (as of 2026-11-10). AI + software engineering, angle 1: VeriContest, a benchmark for verifiable code generation (NeurIPS D&B 2026, last), Constrained Code Generation with Discrete Diffusion (NeurIPS 2026, last), VCoT-Bench on LLMs reasoning like theorem provers for Rust verification (ICML 2026, last), Re-evaluating Detection of Equivalent Mutants Using LLMs (ISSTA 2026, last). Assistant professor (small bonus). OpenAlex split; ~4 top-venue items in 2026 on the homepage. Homepage: "seeking self-motivated PhD students for Fall 2027" (https://wenxiwang.github.io, as of 2026-11-10). Leans formal/verification, so some theorem-proving depth expected.

`papers_per_year` is a rough OpenAlex count (all work types); blank where the author record was split or unreliable.

## Position and contact
- Assistant Professor, Dept. of Computer Science, UVA (https://wenxiwang.github.io). Tenure track (assistant title; no teaching-only sign).
- At UVA since: unknown (first listed student starts Fall 2024, so likely 2024; unverified).
- Department: CS. Also LESS Lab faculty (https://less-lab-uva.github.io/team/).
- Email: wenxiw@virginia.edu.
- PhD: UT Austin, advisor Sarfraz Khurshid. Undergrad: unknown.
- Shared background: unknown.

## Research
- **Verifiable code generation** ([[ai-for-software-engineering]], [[formal-methods]]): VeriContest benchmark (competitive-programming tasks with formal specs), constrained code generation with discrete diffusion (with [[ferdinando-fioretto-university-of-virginia]]).
- **LLMs for verification reasoning** ([[llm-evaluation]], [[neurosymbolic-ai]]): VCoT-Bench, can LLMs reason step by step like provers for Rust (Verus) proofs.
- **LLMs for testing** ([[software-testing]]): equivalent-mutant detection re-evaluation (ISSTA 2026 Distinguished Paper), differential inline testing (CASCON 2026).
- **Specs and protocols**: RFCScope, LLMs finding logical ambiguities in RFCs (ASE 2025, with [[yixin-sun-university-of-virginia]]).
- **ML for SAT solving**: NeuroBack (ICLR 2024, first author, PhD work).
- Output: homepage lists ~4 items in 2026, 1 in 2025, 1 in 2024 (selected list; OpenAlex record split), so `papers_per_year` is rough.

## What they want from students
- Recruit page prefers experience with SAT/SMT or formal verification tools (Kissat, Z3, Verus, Dafny, Lean, Coq, Alloy). Otherwise values "strong C/C++ programming skills and a solid background in discrete mathematics." LLM or GNN experience is a plus (https://wenxiwang.github.io/recruit.html, as of 2026-11-10).
- Homepage: wants students who "share similar research interests with me"; asks applicants to fill out a form; may not reply to everyone (https://wenxiwang.github.io).
- Hard requirements: none stated. I lack the preferred formal-methods tools; I have C/C++ and LLM experience.

## Recruiting
- "We are hiring Fall'27 PhDs !!" and "I am looking for self-motivated PhD (Fall 2027) and internship students (all year round)" (https://wenxiwang.github.io, as of 2026-11-10). Saved: `raw/2026-11-10-wenxi-wang-university-of-virginia-recruiting.md`.
- `taking_students: yes` (as of 2026-11-10).

## Papers
> [!paper]- VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation (NeurIPS D&B 2026)
> ![[xie2026-vericontest-verifiable-codegen]]

> [!paper]- Constrained Code Generation with Discrete Diffusion (NeurIPS 2026)
> ![[shao2026-constrained-code-diffusion]]

> [!paper]- Re-evaluating Detection of Equivalent Mutants using LLMs: We Should Properly Measure How Far We Are (ISSTA 2026)
> ![[tandon2026-equivalent-mutants-llms]]

> [!paper]- Can LLMs Reason Like Automated Theorem Provers for Rust Verification? VCoT-Bench (ICML 2026)
> ![[xie2026-vcot-bench-rust]]

> [!paper]- RFCScope: Detecting Logical Ambiguities in Internet Protocol Specifications (ASE 2025)
> ![[pawagi2025-rfcscope-protocol-ambiguities]]

## Lab
**People (as of 2026-11-10)** (https://wenxiwang.github.io/lab.html)
- PhD: Zichen (Grayson) Xie (from Summer 2025), Lize Shao (Summer 2025), Xiaoyan Guo (Summer 2026).
- MS: Ao (David) Guo, Derek Joseph Hansen. Undergrads: Jerry Li, Carter Opperman. Summer interns (UIUC+ program): Arjun Tandon, Mehmet Firat Dundar, Milkiyas Gebremichael Gebru. No postdocs.

**Where past students went**
- Mrigank Pawagi (intern 2025–26): PhD at UPenn. Tianyi Huang (intern): PhD at NUS. Chaitanya Rajendra Shahane (MS): AI engineer in industry.
- No PhD graduates yet (new lab).

**Patterns**
- Young, growing lab: about one new PhD per year since 2025, many MS/undergrad/intern members. PhD length: not found.

**Shared-background students**: none found.

**Reviews and warning signs**: none found (Reddit, GradCafe, news). New lab, so no track record on PhD outcomes yet.

## Fit
- **Overlap:** angle 1, AI + software engineering, directly: LLM code generation and how to evaluate it (VeriContest, VCoT-Bench), LLMs for testing (equivalent mutants). Benchmark-building matches how I like to work.
- **Gaps:** her core method is formal verification (Verus, SMT, theorem proving). I have no formal-methods or SAT/SMT experience, which her recruit page names as preferred. Her lab leans verification-heavy more than agent-systems.
- **Bonuses:** assistant professor (small bonus); explicitly hiring Fall 2027.
- **Warnings:** new lab with no PhD graduates yet; skills gap on her stated preference.
- **Verdict:** high fit on interests, priority 2 because of the formal-methods preference I don't meet. If I want her, picking up some Dafny/Verus before emailing would help.

## Email pointers
`email_type: generic` (nothing of mine is formal verification).
- **VeriContest**: interests me as a benchmark for whether LLM-written code can be trusted; fits my AI + SE theme and my benchmark work in multilingual web-agents.
- **Re-evaluating Detection of Equivalent Mutants using LLMs**: its point that LLM results didn't generalize to new datasets matches my interest in evaluating LLM tools honestly.
- Possible weak hook (use only if it reads naturally): in LLMSniffer we worked with LLM-written CodeChef solutions; VeriContest is also built on competitive-programming tasks.
- Fill her form as well as emailing (homepage).

## Outreach
