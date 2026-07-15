## 1. Audit Current Setup

- [ ] 1.1 Inspect `AGENTS.md`, `README.md`, `openspec/config.yaml`, and local `.opencode/commands/` and `.opencode/skills/` files for current agent-facing guidance.
- [ ] 1.2 Classify setup files as first-party guidance, generated workflow assets, dependency-managed content, or runtime project files.
- [ ] 1.3 Identify stale, missing, or over-specific guidance for the current Python project and future TBD Django project.

## 2. Refine Guidance

- [ ] 2.1 Update `AGENTS.md` with concise guidance for the current uv-managed Python state, future Django uncertainty, safe edit boundaries, and verification expectations.
- [ ] 2.2 Update `openspec/config.yaml` with project context and artifact rules that reinforce discovery-first planning and minimal scoped changes.
- [ ] 2.3 Update `README.md` only if a short human-facing note is needed to explain the agentic workflow or current project status.
- [ ] 2.4 Adjust local OpenCode command or skill documentation only if the audit finds a project-specific correctness gap.

## 3. Verify And Handoff

- [ ] 3.1 Review the changed guidance against each `agentic-project-setup` requirement and scenario.
- [ ] 3.2 Run applicable formatting or linting checks when implementation changes executable or linted files; otherwise document that the change is documentation/configuration only.
- [ ] 3.3 Run `openspec validate --change "review-refine-agentic-setup"` and resolve validation issues.
- [ ] 3.4 Summarize updated files, skipped generated areas, verification results, and any Django decisions intentionally left TBD.
