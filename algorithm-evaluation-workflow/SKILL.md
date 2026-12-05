---
name: algorithm-evaluation-workflow
description: "Use when evaluating algorithms, LLM benchmarks, ASR CER/RTF, AUC, PCOC, ranking quality, model comparisons, calibration, cost-performance and Pareto frontiers."
---

# algorithm-evaluation-workflow

Deliver fair, reproducible and statistically grounded evaluations.

## Required or Conditional Skills

- `writing-plans`
- `dispatching-parallel-agents`
- `experiment-analysis`
- `analytics-dashboard`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Protocol

- Skill: writing-plans
- Action: Define datasets, ground truth, metrics and evaluation conditions.
- Quality gate: Metrics, units and comparison rules are explicit.

### Stage 2: Data and baselines

- Skill: writing-plans
- Action: Collect source data and verify baseline comparability.
- Quality gate: Data provenance and known limitations are recorded.

### Stage 3: Benchmark

- Skill: dispatching-parallel-agents
- Action: Run comparable independent evaluations when tools permit.
- Quality gate: Execution results or public source evidence are available.

### Stage 4: Statistics

- Skill: experiment-analysis
- Action: Analyze uncertainty, errors, subgroups and causal limitations.
- Quality gate: Statistical conclusions match evidence strength.

### Stage 5: Visualization

- Skill: analytics-dashboard
- Action: Visualize comparisons, calibration and Pareto frontiers.
- Quality gate: Charts preserve units and comparable evaluation conditions.

### Stage 6: Verification

- Skill: verification-before-completion
- Action: Cross-check numbers and prevent evaluation leakage.
- Quality gate: Results can be traced to data and calculation methods.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `evaluation-protocol.md`
- `results.csv`
- `analysis.md`
- `visualization.md`
- `verification.md`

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
