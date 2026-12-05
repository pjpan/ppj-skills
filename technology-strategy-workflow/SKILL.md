---
name: technology-strategy-workflow
description: "Use when researching technology trends, preparing strategic technical plans, roadmaps, capability architectures, GPU resource plans or management decision reports."
---

# technology-strategy-workflow

Connect industry evidence to measurable strategic decisions.

## Required or Conditional Skills

- `brainstorming`
- `strategy-memorandum`
- `system-design`
- `writing-plans`
- `project-tracker`
- `ppj-report-review`
- `verification-before-completion`

Load each dependency when its stage applies. Native Skill rules and approval requirements remain in force.

## Workflow Stages

### Stage 1: Industry research

- Skill: Native Agent tools
- Action: Collect current primary sources and relevant industry evidence.
- Quality gate: Claims have dated and traceable sources.

### Stage 2: Capability gap

- Skill: brainstorming
- Action: Assess current capabilities against strategic needs.
- Quality gate: Gaps distinguish verified evidence from assumptions.

### Stage 3: Strategy

- Skill: strategy-memorandum
- Action: Define strategic choices, priorities and expected value.
- Quality gate: Priorities have rationale, trade-offs and success metrics.

### Stage 4: Target architecture

- Skill: system-design
- Action: Translate strategic choices into target capability architecture.
- Quality gate: Capabilities address identified gaps.

### Stage 5: Roadmap

- Skill: writing-plans
- Action: Define milestones, owners, dependencies, GPU and staffing needs.
- Quality gate: Milestones include measurable acceptance criteria.

### Stage 6: Tracking

- Skill: project-tracker
- Action: Define progress tracking and decision checkpoints.
- Quality gate: Progress, risks and dependencies can be monitored.

### Stage 7: Executive review

- Skill: ppj-report-review
- Action: Review logic, evidence, value and decision requirements.
- Quality gate: Management report is decision-oriented and evidence-grounded.

## Expected Artifacts

Create only artifacts relevant to the approved task.

- `industry-research.md`
- `gap-analysis.md`
- `strategy.md`
- `target-architecture.md`
- `roadmap.md`
- `resource-plan.md`
- `review.md`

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
