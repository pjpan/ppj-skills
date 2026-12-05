---
name: llm-training-workflow
description: "Use when designing, running or evaluating LLM post-training experiments including SFT, RL, GRPO, RLHF, OPD, online distillation and ablation studies."
---

# llm-training-workflow

Produce reproducible and evidence-based LLM experiments.

## Required or Conditional Skills

- `brainstorming`
- `writing-plans`
- `executing-plans`
- `systematic-debugging`
- `experiment-analysis`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Hypothesis

- Skill: brainstorming
- Action: Define hypothesis, baseline, variables and success thresholds.
- Quality gate: Hypothesis is falsifiable and baseline is defined.

### Stage 2: Experiment design

- Skill: writing-plans
- Action: Define dataset, model, GPU budget, controls, seeds and configs.
- Quality gate: Experiment protocol and resource limits are explicit.

### Stage 3: Training

- Skill: executing-plans
- Action: Execute approved training and collect logs and checkpoints.
- Quality gate: Actual execution evidence and metrics exist.

### Stage 4: Diagnosis

- Skill: systematic-debugging
- Action: Investigate instability, OOM, reward collapse or other failures.
- Quality gate: Root cause is supported by evidence, or stage is not needed.

### Stage 5: Analysis

- Skill: experiment-analysis
- Action: Analyze convergence, reward, KL, generalization and uncertainty.
- Quality gate: Claims are supported by measured results.

### Stage 6: Verification

- Skill: verification-before-completion
- Action: Check data leakage, holdout performance and reproducibility.
- Quality gate: Verification results and limitations are documented.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `hypothesis.md`
- `experiment-plan.md`
- `config.yaml`
- `metrics.json`
- `analysis.md`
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
