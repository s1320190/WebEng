## Why

The project is still a TBD Django codebase, but the agentic setup already shapes how future work will be planned, implemented, and verified. Reviewing and refining that setup now reduces drift, prevents generic guidance from becoming stale, and gives contributors a clear operating model before Django-specific architecture lands.

## What Changes

- Add a project-specific agentic setup review that evaluates `AGENTS.md`, OpenCode commands, OpenSpec workflows, and local configuration against the needs of a future Django project.
- Refine agent-facing guidance so it remains useful while the Django product details are TBD, including explicit uncertainty handling, expected discovery steps, and safe boundaries for generated or tool-managed files.
- Document the intended workflow for proposal, implementation, verification, and handoff in a way that future Django decisions can be folded in without replacing the setup.
- Identify gaps in current commands, skills, dependency guidance, and verification commands that would block reliable Django development.

## Capabilities

### New Capabilities
- `agentic-project-setup`: Defines requirements for maintaining, reviewing, and refining the repository's agent-facing configuration and workflow guidance for a TBD Django project.

### Modified Capabilities

## Impact

- Affected files are expected to include `AGENTS.md`, `openspec/config.yaml`, local OpenCode command or skill documentation under `.opencode/`, and possibly supporting project documentation such as `README.md`.
- No application runtime APIs are introduced by this change.
- The change should avoid editing dependency lockfiles, virtual environments, or generated package directories unless a concrete setup issue requires it.
