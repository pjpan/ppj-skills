---
name: agent-development-workflow
description: "Use when implementing complex software, autonomous Agents, multi-agent systems or features requiring decomposition, parallel development, testing and code review."
---

# agent-development-workflow

Deliver tested software through controlled Agent collaboration.

## Required or Conditional Skills

- `brainstorming`
- `writing-plans`
- `using-git-worktrees`
- `dispatching-parallel-agents`
- `subagent-driven-development`
- `executing-plans`
- `test-driven-development`
- `requesting-code-review`
- `receiving-code-review`
- `verification-before-completion`
- `finishing-a-development-branch`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Requirements

- Skill: brainstorming
- Action: Define scope, requirements, interfaces and acceptance criteria.
- Quality gate: Requirements and non-goals are explicit.

### Stage 2: Planning

- Skill: writing-plans
- Action: Build a dependency-aware task graph and test plan.
- Quality gate: Task dependencies and acceptance tests are defined.

### Stage 3: Isolation

- Skill: using-git-worktrees
- Action: Isolate development when a shared repository requires it.
- Quality gate: Workspace is safe and existing changes are preserved.

### Stage 4: Dispatch

- Skill: dispatching-parallel-agents
- Action: Assign independent tasks to isolated workers when supported.
- Quality gate: No conflicting file ownership or unresolved dependencies.

### Stage 5: Implementation

- Skill: subagent-driven-development
- Action: Implement tasks with TDD, or execute sequentially if needed.
- Quality gate: Each task provides tests and implementation evidence.

### Stage 6: Review

- Skill: requesting-code-review
- Action: Review requirements, correctness, security and maintainability.
- Quality gate: Blocking findings are resolved or disclosed.

### Stage 7: Integration

- Skill: verification-before-completion
- Action: Execute integration and regression tests.
- Quality gate: Required tests pass or remaining failures are disclosed.

### Stage 8: Delivery

- Skill: finishing-a-development-branch
- Action: Prepare the branch and deliver with authorized Git actions.
- Quality gate: Final status and test evidence are recorded.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `requirements.md`
- `architecture.md`
- `task-plan.md`
- `test-results.md`
- `review.md`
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
