# Engineering Governance

## Development Rules

- Keep the project runnable after every milestone.
- Preserve working behavior unless a milestone explicitly replaces it.
- Avoid broad rewrites while the existing feature can be migrated safely.
- Do not add placeholder code, pseudo-code, TODO comments, or incomplete modules.
- Keep business logic independent from UI, visualization, and file formats.
- Prefer typed dataclasses for data moving across module boundaries.
- Raise project-specific exceptions with actionable messages.
- Use logging for application diagnostics and keep printing in entry points only.

## Milestone Gate

Every milestone should include:

1. Design summary.
2. Affected files.
3. Complete implementation.
4. Verification commands.
5. Summary of improvements.
6. Approval checkpoint before the next milestone.

## Quality Gates

Early milestones:

- `python main.py`
- `pytest`
- targeted algorithm correctness checks

Later milestones:

- `ruff check .`
- `black --check .`
- `isort --check-only .`
- coverage reporting
- GUI smoke test
- visualization export smoke test

## Testing Strategy

Unit tests should cover:

- graph validation
- graph mutation services
- algorithm correctness
- algorithm registry metadata
- event bus delivery
- import/export round trips
- command undo and redo

Integration tests should cover:

- console demo workflow
- repository loading and saving
- analytics service workflows
- simulation service workflows
- report generation

Performance tests should be added after algorithm APIs stabilize. They should
compare manual implementations with NetworkX on representative graph sizes and
record runtime without making routine test runs slow.

## Error Handling

Use project exceptions for expected domain failures:

- invalid node
- duplicate node
- missing edge
- invalid edge weight
- unreachable path
- unsupported file format
- import validation failure

Unexpected failures should be logged with context and allowed to surface during
development. GUI handlers can convert them to user-facing dialogs once the GUI
milestone begins.

## Documentation Rules

- Public modules should have Google-style docstrings.
- README content should describe runnable capabilities, not planned features.
- Architecture docs may describe planned features, but must label milestones
  clearly.
- Algorithm docs should include complexity and validation strategy.

## Configuration Rules

Environment files:

- `development.yaml`
- `testing.yaml`
- `production.yaml`

Configuration should cover:

- log level
- autosave behavior
- default workspace path
- visualization theme
- export directory
- simulation seed

Hard-coded constants should move into typed settings only when the related
feature is implemented. Avoid creating unused settings.
