---
name: skill-evolution-workflow
description: "Use when creating, modifying, testing, publishing or improving reusable Agent Skills and workflow Skills."
---

# skill-evolution-workflow

Create Skills whose value is established through controlled tests.

## Required or Conditional Skills

- `writing-skills`
- `test-driven-development`
- `template-creator`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Capability gap

- Skill: writing-skills
- Action: Identify repeated failures or reusable capability needs.
- Quality gate: Target behavior and failure modes are explicit.

### Stage 2: Baseline

- Skill: test-driven-development
- Action: Test Agent behavior without the proposed Skill.
- Quality gate: Actual baseline failures are recorded.

### Stage 3: Authoring

- Skill: writing-skills
- Action: Create minimal SKILL.md and required supporting resources.
- Quality gate: Skill format and triggering description are valid.

### Stage 4: Controlled evaluation

- Skill: writing-skills
- Action: Compare baseline and Skill-enabled execution on held-out tasks.
- Quality gate: Improvement is measured rather than assumed.

### Stage 5: Template

- Skill: template-creator
- Action: Extract a reusable artifact template only when applicable.
- Quality gate: Template is validated or stage is explicitly skipped.

### Stage 6: Release verification

- Skill: verification-before-completion
- Action: Check portability, dependencies, safety and regression results.
- Quality gate: Evidence supports release or candidate remains unvalidated.

### Stage 7: Deployment

- Skill: Native Agent tools
- Action: Publish approved changes and synchronize configured Agent links.
- Quality gate: Git status and actual installation verification are recorded.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `baseline.md`
- `SKILL.md`
- `evaluation.md`
- `compatibility.md`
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
