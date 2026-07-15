## Context

The repository is a minimal Python project managed with `uv`. It has `AGENTS.md` with generic Python commands, local OpenSpec configuration, and local OpenCode commands/skills for the OpenSpec workflow. The eventual application is expected to be Django, but the Django project, app layout, testing stack, and product requirements are not present yet.

This change treats the agentic setup as project infrastructure. The implementation should improve guidance that agents and contributors already use, while avoiding premature Django architecture decisions.

## Goals / Non-Goals

**Goals:**
- Make agent-facing guidance accurate for the current repository state and resilient to the future Django transition.
- Establish a repeatable review checklist for local agent configuration, OpenSpec workflow files, project commands, and safe file boundaries.
- Capture TBD handling so agents investigate before assuming Django settings, apps, database choices, or deployment details.
- Clarify verification commands and dependency management expectations for current Python tooling and future Django additions.

**Non-Goals:**
- Create the Django project or choose Django app architecture.
- Add production deployment, database, authentication, or frontend requirements.
- Replace generated OpenSpec/OpenCode command implementations wholesale when a smaller documentation refinement is sufficient.
- Modify `node_modules`, `.venv`, lockfiles, or generated files unless the review finds a concrete, necessary setup defect.

## Decisions

- Keep the source of truth in `AGENTS.md` and `openspec/config.yaml`, with optional supporting notes in `README.md` only when they help humans as well as agents. This avoids scattering core guidance across many local command files.
- Refine local OpenCode command or skill docs only for repository-specific gaps that affect workflow correctness. Generated OpenSpec instructions should otherwise remain close to upstream to reduce maintenance cost.
- Use explicit TBD language rather than inventing Django conventions. Agents must inspect existing files first, ask when product or architectural choices are material, and only introduce Django-specific commands after the project exists.
- Define safe edit boundaries around `.venv/`, `node_modules/`, generated artifacts, and dependency lockfiles. This protects tool-managed content while still allowing intentional changes to first-party configuration and documentation.
- Prefer verification guidance that works today, then describe how to update it when Django is introduced. Current commands should reference `uv run black .`, `uv run pylint main.py`, and the known caveat that pytest is not currently installed.

## Risks / Trade-offs

- Overly broad agent instructions could become noise -> keep additions concise and actionable.
- Too much Django-specific guidance before the project exists could bias future architecture -> mark unknowns explicitly and require discovery before implementation.
- Editing local generated OpenSpec/OpenCode assets could make future updates harder -> limit edits to project-specific configuration unless a command is demonstrably wrong.
- Verification guidance may become stale once Django dependencies are added -> include review tasks that update commands alongside dependency and project layout changes.
