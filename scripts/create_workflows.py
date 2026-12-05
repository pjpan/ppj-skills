#!/usr/bin/env python3

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent

COMMON = """
## Execution Protocol

1. Read the user's objective, constraints and acceptance criteria.
2. Inspect the existing project before making changes.
3. Discover and load required Skills using the current Agent runtime.
4. Check tool availability, permissions and external dependencies.
5. Create a task plan with explicit stage dependencies.
6. Execute stages in dependency order.
7. Record evidence and artifacts after each stage.
8. Run the quality gate before proceeding.
9. Retry recoverable failures at most twice per stage.
10. Report unresolved blockers instead of fabricating results.

## Dependency Resolution

- Use native Skill discovery when available.
- Otherwise search the configured Skills directories.
- Read the actual SKILL.md before applying a dependency.
- If a Skill is unavailable, report it and use the workflow's
  explicit stage instructions as a fallback.
- Do not claim that an unavailable Skill has been invoked.
- Do not claim parallel execution when no subagent tool exists.
- Do not bypass runtime permissions or approval requirements.
- Use sequential execution when parallel execution is unsupported.
- Only invoke artifact template Skills when their activation
  requirements and runtime dependencies are satisfied.

## Persistent State

For substantial execution tasks, create:

.workflow/<run-id>/
    task.md
    plan.md
    state.json
    artifacts/
    logs/
    verification.md

Record the workflow name, current stage, stage status,
retry counts, evidence paths, blockers and decisions.

Valid stage states:

- pending
- running
- completed
- failed
- blocked
- skipped

Before resuming a previous run, inspect its state and verify
that existing artifacts are still valid.

For read-only or simple advisory tasks, do not create
unnecessary files.

## Quality Gates

- Completion requires observable evidence.
- Do not report unexecuted tests as passed.
- Do not invent metrics, logs, citations or experiment results.
- Separate verified facts, hypotheses and recommendations.
- Respect the user's resource budget and approval boundaries.
- Independent review requires an independent reviewer or
  explicitly identified independent evaluation evidence.
- If independent review is unavailable, label self-review clearly.

## Failure Recovery

When a gate fails:

1. Record the failure and evidence.
2. Determine the root cause.
3. Retry only when there is a justified corrective action.
4. Stop after two unsuccessful retries.
5. Report completed work, unresolved failures and next steps.

## Final Delivery

Report:

- Objective and selected workflow
- Skills actually loaded
- Execution results
- Evidence and artifact locations
- Quality gate results
- Missing dependencies and blockers
- Decisions and assumptions
- Recommended next actions
"""

WORKFLOWS = [
    {
        "name": "llm-training-workflow",
        "description": (
            "Use when designing, running or evaluating LLM "
            "post-training experiments including SFT, RL, GRPO, "
            "RLHF, OPD, online distillation and ablation studies."
        ),
        "goal": "Produce reproducible and evidence-based LLM experiments.",
        "skills": [
            "brainstorming",
            "writing-plans",
            "executing-plans",
            "systematic-debugging",
            "experiment-analysis",
            "verification-before-completion",
        ],
        "stages": [
            ("Hypothesis",
             "brainstorming",
             "Define hypothesis, baseline, variables and success thresholds.",
             "Hypothesis is falsifiable and baseline is defined."),
            ("Experiment design",
             "writing-plans",
             "Define dataset, model, GPU budget, controls, seeds and configs.",
             "Experiment protocol and resource limits are explicit."),
            ("Training",
             "executing-plans",
             "Execute approved training and collect logs and checkpoints.",
             "Actual execution evidence and metrics exist."),
            ("Diagnosis",
             "systematic-debugging",
             "Investigate instability, OOM, reward collapse or other failures.",
             "Root cause is supported by evidence, or stage is not needed."),
            ("Analysis",
             "experiment-analysis",
             "Analyze convergence, reward, KL, generalization and uncertainty.",
             "Claims are supported by measured results."),
            ("Verification",
             "verification-before-completion",
             "Check data leakage, holdout performance and reproducibility.",
             "Verification results and limitations are documented."),
        ],
        "artifacts": [
            "hypothesis.md", "experiment-plan.md", "config.yaml",
            "metrics.json", "analysis.md", "verification.md",
        ],
    },
    {
        "name": "inference-debug-workflow",
        "description": (
            "Use when diagnosing vLLM, CUDA, GPU kernels, NCCL, "
            "FlashInfer, DeepGEMM, OOM, inference repetition, "
            "throughput or distributed inference failures."
        ),
        "goal": "Resolve inference failures with reproducible root-cause evidence.",
        "skills": [
            "systematic-debugging",
            "test-driven-development",
            "requesting-code-review",
            "verification-before-completion",
        ],
        "stages": [
            ("Evidence collection",
             "systematic-debugging",
             "Collect GPU topology, versions, logs and launch configuration.",
             "Failure environment and observed symptoms are documented."),
            ("Minimal reproduction",
             "systematic-debugging",
             "Isolate the smallest reproducible failing case.",
             "Failure is reproduced or reproduction blocker is recorded."),
            ("Regression test",
             "test-driven-development",
             "Create a failing test that captures the observed defect.",
             "Test fails for the expected reason before implementation."),
            ("Root-cause fix",
             "test-driven-development",
             "Implement the smallest evidence-supported correction.",
             "Regression test passes and root cause is explained."),
            ("Review",
             "requesting-code-review",
             "Inspect correctness, compatibility and potential regressions.",
             "Review findings are resolved or explicitly recorded."),
            ("Benchmark",
             "verification-before-completion",
             "Measure correctness, TTFT, TPOT, throughput and GPU memory.",
             "Measured results and untested dimensions are documented."),
        ],
        "artifacts": [
            "environment.md", "reproduction.md", "root-cause.md",
            "patch.diff", "benchmark.json", "verification.md",
        ],
    },
    {
        "name": "agent-development-workflow",
        "description": (
            "Use when implementing complex software, autonomous Agents, "
            "multi-agent systems or features requiring decomposition, "
            "parallel development, testing and code review."
        ),
        "goal": "Deliver tested software through controlled Agent collaboration.",
        "skills": [
            "brainstorming",
            "writing-plans",
            "using-git-worktrees",
            "dispatching-parallel-agents",
            "subagent-driven-development",
            "executing-plans",
            "test-driven-development",
            "requesting-code-review",
            "receiving-code-review",
            "verification-before-completion",
            "finishing-a-development-branch",
        ],
        "stages": [
            ("Requirements",
             "brainstorming",
             "Define scope, requirements, interfaces and acceptance criteria.",
             "Requirements and non-goals are explicit."),
            ("Planning",
             "writing-plans",
             "Build a dependency-aware task graph and test plan.",
             "Task dependencies and acceptance tests are defined."),
            ("Isolation",
             "using-git-worktrees",
             "Isolate development when a shared repository requires it.",
             "Workspace is safe and existing changes are preserved."),
            ("Dispatch",
             "dispatching-parallel-agents",
             "Assign independent tasks to isolated workers when supported.",
             "No conflicting file ownership or unresolved dependencies."),
            ("Implementation",
             "subagent-driven-development",
             "Implement tasks with TDD, or execute sequentially if needed.",
             "Each task provides tests and implementation evidence."),
            ("Review",
             "requesting-code-review",
             "Review requirements, correctness, security and maintainability.",
             "Blocking findings are resolved or disclosed."),
            ("Integration",
             "verification-before-completion",
             "Execute integration and regression tests.",
             "Required tests pass or remaining failures are disclosed."),
            ("Delivery",
             "finishing-a-development-branch",
             "Prepare the branch and deliver with authorized Git actions.",
             "Final status and test evidence are recorded."),
        ],
        "artifacts": [
            "requirements.md", "architecture.md", "task-plan.md",
            "test-results.md", "review.md", "verification.md",
        ],
    },
    {
        "name": "system-architecture-workflow",
        "description": (
            "Use when designing system architecture, model platforms, "
            "infrastructure, distributed systems or technical interfaces."
        ),
        "goal": "Produce a traceable architecture with justified trade-offs.",
        "skills": [
            "brainstorming",
            "writing-plans",
            "system-design",
            "structured-technical-report",
            "verification-before-completion",
        ],
        "stages": [
            ("Requirements",
             "brainstorming",
             "Define functional requirements, SLA, constraints and non-goals.",
             "System requirements and assumptions are explicit."),
            ("Alternatives",
             "writing-plans",
             "Compare feasible options using cost, risk and performance.",
             "Alternatives and trade-offs have supporting evidence."),
            ("Architecture",
             "system-design",
             "Design components, data flows, APIs and failure boundaries.",
             "Architecture covers functional and nonfunctional needs."),
            ("Feasibility",
             "writing-plans",
             "Identify technical risks and perform authorized feasibility tests.",
             "Critical assumptions are tested or marked unverified."),
            ("Documentation",
             "structured-technical-report",
             "Produce diagrams, ADRs, interfaces and evolution roadmap.",
             "Decisions are traceable to requirements."),
            ("Verification",
             "verification-before-completion",
             "Check architecture against requirements and operational risks.",
             "Gaps and unresolved trade-offs are documented."),
        ],
        "artifacts": [
            "requirements.md", "architecture.md", "interfaces.md",
            "adr.md", "risk-register.md", "verification.md",
        ],
    },
    {
        "name": "algorithm-evaluation-workflow",
        "description": (
            "Use when evaluating algorithms, LLM benchmarks, ASR CER/RTF, "
            "AUC, PCOC, ranking quality, model comparisons, calibration, "
            "cost-performance and Pareto frontiers."
        ),
        "goal": "Deliver fair, reproducible and statistically grounded evaluations.",
        "skills": [
            "writing-plans",
            "dispatching-parallel-agents",
            "experiment-analysis",
            "analytics-dashboard",
            "verification-before-completion",
        ],
        "stages": [
            ("Protocol",
             "writing-plans",
             "Define datasets, ground truth, metrics and evaluation conditions.",
             "Metrics, units and comparison rules are explicit."),
            ("Data and baselines",
             "writing-plans",
             "Collect source data and verify baseline comparability.",
             "Data provenance and known limitations are recorded."),
            ("Benchmark",
             "dispatching-parallel-agents",
             "Run comparable independent evaluations when tools permit.",
             "Execution results or public source evidence are available."),
            ("Statistics",
             "experiment-analysis",
             "Analyze uncertainty, errors, subgroups and causal limitations.",
             "Statistical conclusions match evidence strength."),
            ("Visualization",
             "analytics-dashboard",
             "Visualize comparisons, calibration and Pareto frontiers.",
             "Charts preserve units and comparable evaluation conditions."),
            ("Verification",
             "verification-before-completion",
             "Cross-check numbers and prevent evaluation leakage.",
             "Results can be traced to data and calculation methods."),
        ],
        "artifacts": [
            "evaluation-protocol.md", "results.csv",
            "analysis.md", "visualization.md", "verification.md",
        ],
    },
    {
        "name": "technology-strategy-workflow",
        "description": (
            "Use when researching technology trends, preparing strategic "
            "technical plans, roadmaps, capability architectures, GPU "
            "resource plans or management decision reports."
        ),
        "goal": "Connect industry evidence to measurable strategic decisions.",
        "skills": [
            "brainstorming",
            "strategy-memorandum",
            "system-design",
            "writing-plans",
            "project-tracker",
            "ppj-report-review",
            "verification-before-completion",
        ],
        "stages": [
            ("Industry research",
             None,
             "Collect current primary sources and relevant industry evidence.",
             "Claims have dated and traceable sources."),
            ("Capability gap",
             "brainstorming",
             "Assess current capabilities against strategic needs.",
             "Gaps distinguish verified evidence from assumptions."),
            ("Strategy",
             "strategy-memorandum",
             "Define strategic choices, priorities and expected value.",
             "Priorities have rationale, trade-offs and success metrics."),
            ("Target architecture",
             "system-design",
             "Translate strategic choices into target capability architecture.",
             "Capabilities address identified gaps."),
            ("Roadmap",
             "writing-plans",
             "Define milestones, owners, dependencies, GPU and staffing needs.",
             "Milestones include measurable acceptance criteria."),
            ("Tracking",
             "project-tracker",
             "Define progress tracking and decision checkpoints.",
             "Progress, risks and dependencies can be monitored."),
            ("Executive review",
             "ppj-report-review",
             "Review logic, evidence, value and decision requirements.",
             "Management report is decision-oriented and evidence-grounded."),
        ],
        "artifacts": [
            "industry-research.md", "gap-analysis.md",
            "strategy.md", "target-architecture.md",
            "roadmap.md", "resource-plan.md", "review.md",
        ],
    },
    {
        "name": "skill-evolution-workflow",
        "description": (
            "Use when creating, modifying, testing, publishing or "
            "improving reusable Agent Skills and workflow Skills."
        ),
        "goal": "Create Skills whose value is established through controlled tests.",
        "skills": [
            "writing-skills",
            "test-driven-development",
            "template-creator",
            "verification-before-completion",
        ],
        "stages": [
            ("Capability gap",
             "writing-skills",
             "Identify repeated failures or reusable capability needs.",
             "Target behavior and failure modes are explicit."),
            ("Baseline",
             "test-driven-development",
             "Test Agent behavior without the proposed Skill.",
             "Actual baseline failures are recorded."),
            ("Authoring",
             "writing-skills",
             "Create minimal SKILL.md and required supporting resources.",
             "Skill format and triggering description are valid."),
            ("Controlled evaluation",
             "writing-skills",
             "Compare baseline and Skill-enabled execution on held-out tasks.",
             "Improvement is measured rather than assumed."),
            ("Template",
             "template-creator",
             "Extract a reusable artifact template only when applicable.",
             "Template is validated or stage is explicitly skipped."),
            ("Release verification",
             "verification-before-completion",
             "Check portability, dependencies, safety and regression results.",
             "Evidence supports release or candidate remains unvalidated."),
            ("Deployment",
             None,
             "Publish approved changes and synchronize configured Agent links.",
             "Git status and actual installation verification are recorded."),
        ],
        "artifacts": [
            "baseline.md", "SKILL.md", "evaluation.md",
            "compatibility.md", "verification.md",
        ],
    },
]

def save_new(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        if path.read_text(encoding="utf-8") == content:
            print("[OK]", path.relative_to(ROOT))
            return
        raise RuntimeError(f"Refusing to overwrite: {path}")

    path.write_text(content, encoding="utf-8")
    print("[CREATED]", path.relative_to(ROOT))

for workflow in WORKFLOWS:
    name = workflow["name"]

    content = [
        "---",
        f"name: {name}",
        "description: " + json.dumps(workflow["description"]),
        "---",
        "",
        f"# {name}",
        "",
        workflow["goal"],
        "",
        "## Required or Conditional Skills",
        "",
    ]

    content.extend(
        f"- `{skill}`" for skill in workflow["skills"]
    )

    content.extend([
        "",
        "Load each dependency when its stage applies. "
        "Native Skill rules and approval requirements remain in force.",
        "",
        "## Workflow Stages",
    ])

    for i, (title, skill, action, gate) in enumerate(
        workflow["stages"], 1
    ):
        content.extend([
            "",
            f"### Stage {i}: {title}",
            "",
            f"- Skill: {skill or 'Native Agent tools'}",
            f"- Action: {action}",
            f"- Quality gate: {gate}",
        ])

    content.extend([
        "",
        "## Expected Artifacts",
        "",
        "Create only artifacts relevant to the approved task.",
        "",
    ])

    content.extend(
        f"- `{artifact}`"
        for artifact in workflow["artifacts"]
    )

    content.append(COMMON)

    save_new(
        ROOT / name / "SKILL.md",
        "\n".join(content).strip() + "\n",
    )

router = """---
name: workflow-router
description: "Use when a substantial task requires multiple Skills, technical planning, research, implementation, debugging, evaluation, or verifiable multi-stage delivery."
---

# Workflow Router

## Purpose

Select and coordinate professional workflows without requiring
the user to manually specify every atomic Skill.

## Routing Rules

| Primary intent | Workflow |
|---|---|
| SFT, RL, GRPO, OPD, training experiment | llm-training-workflow |
| vLLM, CUDA, GPU kernel, inference failure | inference-debug-workflow |
| Software implementation, autonomous Agent, coding | agent-development-workflow |
| Architecture, system design, platform design | system-architecture-workflow |
| Benchmark, CER, RTF, AUC, PCOC, evaluation | algorithm-evaluation-workflow |
| Technology strategy, roadmap, capability planning | technology-strategy-workflow |
| Skill creation, testing, publication, evolution | skill-evolution-workflow |

## Routing Algorithm

1. Identify the user's primary requested outcome.
2. Identify explicit constraints and acceptance criteria.
3. Respect an explicitly selected workflow when applicable.
4. For simple questions, answer directly without a full workflow.
5. For substantial tasks, select one primary workflow.
6. For mixed tasks, use secondary workflows only for relevant stages.
7. Prefer diagnosis before implementation when a defect blocks progress.
8. Prefer evaluation when the requested deliverable is a comparison.
9. Check runtime permissions and Skill availability.
10. Load the selected workflow's actual SKILL.md.
11. Execute its applicable stages and quality gates.
12. Report the selected route and actual execution evidence.

## Execution Modes

- Light: direct answer or a minimal subset of stages.
- Standard: all applicable stages of the selected workflow.
- Deep: additional research, independent review and evaluation.

Choose based on task complexity, risk and resource budget.
Do not increase scope simply because more Skills are available.

## Cross-Runtime Compatibility

Use native Skill invocation where supported. Otherwise read
the corresponding SKILL.md from a configured Skills directory.

Never assume that the Agent supports subagents, shell access,
network access or artifact generation. Check first.

If required capabilities are unavailable, report the limitation
and complete the feasible subset of the workflow.

## Workflow Loading

Do not treat the routing table as a substitute for reading
the selected workflow. Load the complete workflow definition
before execution.
"""

save_new(
    ROOT / "workflow-router" / "SKILL.md",
    router + COMMON,
)

manifest = {
    "version": "1.0.0",
    "router": "workflow-router",
    "workflows": WORKFLOWS,
    "execution_engine": "agent-interpreted",
}

save_new(
    ROOT / "workflows.json",
    json.dumps(
        manifest,
        ensure_ascii=False,
        indent=2,
    ) + "\n",
)

print("\nCreated or verified 8 workflow Skills.")
print("Behavioral validation is still required.")
