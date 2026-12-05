---
name: inference-debug-workflow
description: "Use when diagnosing vLLM, CUDA, GPU kernels, NCCL, FlashInfer, DeepGEMM, OOM, inference repetition, throughput or distributed inference failures."
---

# inference-debug-workflow

Resolve inference failures with reproducible root-cause evidence.

## Required or Conditional Skills

- `systematic-debugging`
- `test-driven-development`
- `requesting-code-review`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Evidence collection

- Skill: systematic-debugging
- Action: Collect GPU topology, versions, logs and launch configuration.
- Quality gate: Failure environment and observed symptoms are documented.

### Stage 2: Minimal reproduction

- Skill: systematic-debugging
- Action: Isolate the smallest reproducible failing case.
- Quality gate: Failure is reproduced or reproduction blocker is recorded.

### Stage 3: Regression test

- Skill: test-driven-development
- Action: Create a failing test that captures the observed defect.
- Quality gate: Test fails for the expected reason before implementation.

### Stage 4: Root-cause fix

- Skill: test-driven-development
- Action: Implement the smallest evidence-supported correction.
- Quality gate: Regression test passes and root cause is explained.

### Stage 5: Review

- Skill: requesting-code-review
- Action: Inspect correctness, compatibility and potential regressions.
- Quality gate: Review findings are resolved or explicitly recorded.

### Stage 6: Benchmark

- Skill: verification-before-completion
- Action: Measure correctness, TTFT, TPOT, throughput and GPU memory.
- Quality gate: Measured results and untested dimensions are documented.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `environment.md`
- `reproduction.md`
- `root-cause.md`
- `patch.diff`
- `benchmark.json`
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
