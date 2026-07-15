## ADDED Requirements

### Requirement: Agentic Setup Review Coverage
The repository SHALL define an agentic setup review that covers first-party agent guidance, OpenSpec configuration, local OpenCode workflow files, project documentation, dependency guidance, verification commands, and tool-managed file boundaries.

#### Scenario: Reviewing setup files
- **WHEN** a contributor reviews the agentic setup
- **THEN** the review identifies the relevant files and directories to inspect before proposing edits

#### Scenario: Avoiding generated-file churn
- **WHEN** a setup review finds generated or dependency-managed content such as `.venv/`, `node_modules/`, or lockfiles
- **THEN** the guidance distinguishes those files from first-party files and avoids editing them without a concrete reason

### Requirement: TBD Django Handling
The repository SHALL instruct agents to treat Django project details as unknown until corresponding project files or explicit user decisions exist.

#### Scenario: Django architecture is absent
- **WHEN** an agent is asked to perform Django-specific work before a Django project layout exists
- **THEN** the agent investigates the repository, states the missing context, and asks or proposes a focused change instead of assuming settings, apps, database, or deployment architecture

#### Scenario: Django project is introduced later
- **WHEN** Django project files, dependencies, or commands are added
- **THEN** the agentic guidance is updated to reflect the actual layout and verification workflow

### Requirement: Workflow Guidance
The repository SHALL document how agents use OpenSpec proposal, implementation, verification, and archive workflows for this project.

#### Scenario: Starting a non-trivial change
- **WHEN** a contributor or agent starts a non-trivial project change
- **THEN** the guidance directs them to create or use an OpenSpec change before implementation

#### Scenario: Implementing approved work
- **WHEN** an agent implements an OpenSpec change
- **THEN** the guidance requires reading the relevant artifacts, making minimal scoped edits, marking completed tasks, and reporting verification results

### Requirement: Verification Guidance
The repository SHALL provide current verification commands and known limitations for the codebase.

#### Scenario: Verifying current Python setup
- **WHEN** an agent finishes documentation or Python setup changes in the current repository
- **THEN** the guidance identifies applicable commands such as formatting and linting through `uv`, and calls out unavailable tests rather than pretending they exist

#### Scenario: Verification commands change
- **WHEN** the project adds Django, pytest, or other development dependencies
- **THEN** the agentic setup is revised to include the new verification commands and remove obsolete caveats

### Requirement: Uncertainty And Handoff
The repository SHALL require agents to surface material unknowns, blockers, and follow-up decisions instead of silently encoding assumptions into configuration.

#### Scenario: Product decisions are unknown
- **WHEN** a setup refinement depends on product scope or Django architecture that has not been decided
- **THEN** the agent records the uncertainty and defers the decision rather than hard-coding a default

#### Scenario: Work is partially complete
- **WHEN** implementation cannot complete because of an unresolved setup decision
- **THEN** the agent reports the blocker, leaves completed work intact, and identifies the next decision needed
