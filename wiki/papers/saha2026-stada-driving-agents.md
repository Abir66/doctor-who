---
title: "STADA: Specification-based Testing for Autonomous Driving Agents"
authors: ["Joy Saha", "Trey Woodlief", "Sebastian Elbaum", "Matthew B. Dwyer"]
venue: "arXiv (preprint)"
year: 2026
arxiv: "https://arxiv.org/abs/2603.10940"
doi: ""
url: "https://arxiv.org/pdf/2603.10940"
pdf: "raw/papers/saha2026-stada-driving-agents.pdf"
full_text_read: yes
professors: ["[[matthew-dwyer-university-of-virginia]]", "[[sebastian-elbaum-university-of-virginia]]"]
topics: ["[[software-testing]]", "[[autonomous-systems-evaluation]]"]
updated: 2026-11-10
---

# STADA: Specification-based Testing for Autonomous Driving Agents

**Authors:** Joy Saha, Trey Woodlief, Sebastian Elbaum, Matthew B. Dwyer
**Published:** arXiv preprint, 2026 · [arXiv](https://arxiv.org/abs/2603.10940) · [where I got it](https://arxiv.org/pdf/2603.10940)
**Read:** full paper

## Abstract
> Simulation-based testing has become a standard approach to validating autonomous driving agents prior to real-world deployment. A high-quality validation campaign will exercise an agent in diverse contexts comprised of varying static environments, e.g., lanes, intersections, signage, and dynamic elements, e.g., vehicles and pedestrians. To achieve this, existing test generation techniques rely on template-based, manually constructed, or random scenario generation. When applied to validate formally specified safety requirements, such methods either require significant human effort or run the risk of missing important behavior related to the requirement.
>
> To address this gap, we present STADA, a Specification-based Test generation framework for Autonomous Driving Agents that systematically generates the space of scenarios defined by a formal specification expressed in temporal logic (LTLf). Given a specification, STADA constructs all distinct initial scenes, a diverse space of continuations of those scenes, and simulations that reflect the behaviors of the specification. Evaluation of STADA on a variety of LTLf specifications formalized in SCENEFLOW using three complementary coverage criteria demonstrates that STADA yields more than 2x higher coverage than the best baseline on the finest criteria and a 75% increase for the coarsest criteria. Moreover, it matches the coverage of the best baseline with 6 times fewer simulations. While set in the context of autonomous driving, the approach is applicable to other domains with rich simulation environments.

## Summary

### The problem
Self-driving cars are tested in simulators (here CARLA, a free driving simulator) before they go on real roads. Safety rules such as "yield to a car already at the intersection" or "keep a safe distance when passing a bike" are written as formal rules with a precondition and a postcondition. The precondition describes the situation ("another car is at the intersection before me"). The postcondition says what the car must then do ("I yield"). To test such a rule, you first have to build a simulation where the precondition actually happens. Only then can you check the postcondition.

Existing ways to make test scenarios do this badly. Hand-written or fixed scenarios take human effort and cover only one way the precondition can happen (one number of cars, one timing). Random generation or LLM-written scenarios produce many tests, but most never reach the precondition, so they test nothing about the rule.

### What they did
STADA takes a rule written in *LTLf* (linear temporal logic over finite traces: a way to say "this holds now, that happens later, this holds until that happens" over a finite recording). The rules come from an earlier tool, SceneFlow, which describes the road scene as a graph of objects (ego car, other cars, bikes, lanes) and their spatial relations (behind, to the right of, at an intersection). The *ego* is the car under test. NPCs are the other simulated cars and objects. Steps:

1. **Split the precondition into cases.** STADA breaks the rule into distinct "relational graphs". Each graph is one structurally different way to make the precondition true. For example, "or" is split into "only left", "only right" and "both". The user also gives a node budget: how many vehicles of each type to allow. Graphs that contradict themselves (a car both ahead of and behind another) are dropped, and duplicates are removed.
2. **Build an initial scene.** For each graph, it writes a program in Scenic (a scene description language) that places the cars, lanes and signs. The program has hard constraints, for example "ego within 10 to 16 metres of car 1".
3. **Plan paths.** It picks end points for each vehicle, finds several feasible routes on a waypoint graph, and greedily chooses routes that are far apart from each other so the tests differ (for example lane changes and overtaking).
4. **Run the simulation.** The ego is driven by the agent under test. NPCs use CARLA's basic autopilot. Their speed is adjusted each step, slowing down if ahead of the ego and speeding up if behind, so they stay close. Most traffic rules only matter when cars are near each other.
5. **Measure coverage** of the precondition's cases with three measures, from fine to coarse. cov1 counts how many distinct cases were hit. cov2 counts "one-flip" cases, where exactly one condition changes (like the MC/DC idea in classic testing: each condition should matter on its own). cov3 only asks whether any case was hit.

They tested 8 SceneFlow rules taken from Virginia traffic law, plus one relaxed variant, giving 20 graphs. The agents under test were InterFuser and TransFuser++, two top CARLA Leaderboard driving agents. For each graph STADA made 2 initial scenes times 2 paths, so 80 simulations in total. Baselines: (a) CARLA-base, random placement of the same number of cars; (b) CARLA-10x, the same with 10 times more cars (brute force); (c) ScenicNL, an LLM (GPT-4) that writes Scenic from a natural-language description of the rule.

### What they found
- **Coverage (RQ1).** On cov1, STADA covered 12 of 15 feasible cases (80%) for both agents. CARLA-10x got 5 of 15 (33%), CARLA-base 2 to 3 of 15 (13 to 20%), ScenicNL 1 to 2 of 15 (6 to 13%). That is a gain of 47 to 74 percentage points. It also won on cov2 and cov3.
- **Efficiency (RQ2).** STADA passed CARLA-10x's best coverage (33%) within about 10 to 12 simulations, and gained 50 to 55% coverage in the first 20 to 25. The abstract summarises this as matching the best baseline with 6 times fewer simulations. More cars did not help: a crowded road can even block lane changes.
- **Rare things.** For the rule needing a stop-sign intersection, STADA built one in every run. ScenicNL mostly produced signalised intersections, since those dominate CARLA maps. Only 3 of ScenicNL's 8 generated programs even compiled.
- **Hard cases.** One rule needed both cars to enter an intersection in the same frame. Nobody covered it, so the authors relaxed "next" to "eventually". STADA then covered it, with gaps of 3 to 8 frames (0.15 to 0.4 s); nobody else did. Overtaking a bike was covered only by STADA, and overtaking via the opposing lane by nobody, because the agents refuse to leave their lane even when the route says so.

### Limits
- Small study: 8 rules, one map (Town10HD), clear noon weather, two agents, 80 runs. Each case was run only a few times.
- The agents themselves sometimes stop the precondition from happening (they won't overtake), so "coverage" depends on the agent as well as the test generator.
- STADA assumes preconditions have no "always" operator (G), and can only control the ego's route, not its behaviour.
- The paper checks coverage of the precondition only. It does not report bugs found in the agents.
- No strong direct competitor exists, so the baselines are partly home-made. The LLM baseline got one prompt per rule and a handwritten description.

## Why it matters to me
Nothing direct. It is formal-methods-based test generation for self-driving cars, far from LLM agents. It does connect loosely to my interest in testing and reliability of AI systems, and the "generate tests that actually hit the rule" idea is the kind of thing that applies to agent evaluation too (multilingual web-agents).
