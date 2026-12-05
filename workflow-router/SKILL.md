---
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
