---
name: system-architecture-workflow
description: "Use when designing system architecture, model platforms, infrastructure, distributed systems or technical interfaces."
---

# system-architecture-workflow

Produce a traceable architecture with justified trade-offs.

## Required or Conditional Skills

- `brainstorming`
- `writing-plans`
- `system-design`
- `structured-technical-report`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Requirements

- Skill: brainstorming
- Action: Define functional requirements, SLA, constraints and non-goals.
- Quality gate: System requirements and assumptions are explicit.

### Stage 2: Alternatives

- Skill: writing-plans
- Action: Compare feasible options using cost, risk and performance.
- Quality gate: Alternatives and trade-offs have supporting evidence.

### Stage 3: Architecture

- Skill: system-design
- Action: Design components, data flows, APIs and failure boundaries.
- Quality gate: Architecture covers functional and nonfunctional needs.

### Stage 4: Feasibility

- Skill: writing-plans
- Action: Identify technical risks and perform authorized feasibility tests.
- Quality gate: Critical assumptions are tested or marked unverified.

### Stage 5: Documentation

- Skill: structured-technical-report
- Action: Produce diagrams, ADRs, interfaces and evolution roadmap.
- Quality gate: Decisions are traceable to requirements.

### Stage 6: Verification

- Skill: verification-before-completion
- Action: Check architecture against requirements and operational risks.
- Quality gate: Gaps and unresolved trade-offs are documented.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `requirements.md`
- `architecture.md`
- `interfaces.md`
- `adr.md`
- `risk-register.md`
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
