# Refactoring Plan

## Milestone Policy

The project must remain runnable after every milestone. Each milestone should
have a clear design, a limited file list, complete implementation, verification,
and a short approval checkpoint before moving forward.

No milestone should introduce placeholder modules, pseudo-code, or TODO
comments. If a feature is too large for the current milestone, its architecture
should be documented and the implementation should wait.

## Milestone 1: Assessment And Architecture

Status: complete.

Deliverables:

- current-state assessment
- target clean architecture
- staged migration plan
- governance rules for future milestones

Files:

- `docs/phase-1-assessment.md`
- `docs/architecture.md`
- `docs/refactoring-plan.md`
- `docs/engineering-governance.md`

Acceptance criteria:

- Existing script remains unchanged.
- Current strengths, weaknesses, and risks are documented.
- The next implementation milestone is small enough to keep the project
  runnable.

## Milestone 2: Backend Foundation

Objective: separate graph business logic from console interaction and rendering
while preserving the sample smart-city graph and current demo behavior.

Affected files:

- `main.py`
- `smart_city.py`
- `app/__init__.py`
- `app/core/events.py`
- `app/core/registry.py`
- `app/models/graph.py`
- `app/models/results.py`
- `app/services/graph_service.py`
- `app/algorithms/traversal/__init__.py`
- `app/algorithms/traversal/bfs.py`
- `app/algorithms/shortest_path/__init__.py`
- `app/algorithms/shortest_path/dijkstra.py`
- `app/utils/exceptions.py`
- `app/utils/validation.py`
- `tests/test_graph_service.py`
- `tests/test_algorithms.py`
- `pyproject.toml`
- `requirements.txt`

Implementation steps:

1. Create the backend package structure.
2. Add typed dataclasses for locations, roads, graph snapshots, traversal
   results, and path results.
3. Add custom exceptions for invalid nodes, invalid weights, and unreachable
   paths.
4. Move sample graph construction into `GraphService`.
5. Implement BFS with a queue from `collections.deque`.
6. Implement Dijkstra with deterministic tie handling and explicit validation.
7. Add a small algorithm registry for BFS and Dijkstra metadata.
8. Add an event bus with subscribe, unsubscribe, and publish behavior.
9. Keep `smart_city.py` as a compatibility facade or thin legacy wrapper.
10. Add `main.py` as the preferred non-interactive console entry point.
11. Add pytest coverage for graph creation, validation, BFS, Dijkstra, shortest
    path, and event publication.

Acceptance criteria:

- `python main.py` runs a deterministic console demo.
- Existing graph has 8 nodes and 14 edges.
- BFS from `Central Hub` returns a deterministic traversal.
- Dijkstra from `Central Hub` returns distance 12 for `Airport`.
- Backend methods return dataclasses and do not print.
- Invalid node names raise meaningful project exceptions.
- Tests pass.

## Milestone 3: Import, Export, And Repository

Objective: introduce persistence without coupling algorithms to file formats.

Affected modules:

- `app/repository/graph_repository.py`
- `app/services/import_export_service.py`
- `app/models/graph.py`
- `tests/test_import_export_service.py`

Supported formats:

- JSON
- CSV
- GraphML
- GEXF

Acceptance criteria:

- A graph can round-trip through JSON without losing weights or categories.
- CSV import validates required columns.
- GraphML and GEXF are delegated to NetworkX format support.
- Format errors raise project exceptions with actionable messages.

## Milestone 4: Command, Undo, And Redo

Objective: make graph mutations reversible for future GUI use.

Initial commands:

- add node
- update node
- remove node
- add edge
- update edge
- remove edge

Acceptance criteria:

- Commands mutate only through `GraphService`.
- Undo and redo restore exact graph snapshots.
- Events are published after successful command execution.

## Milestone 5: Algorithm Expansion

Objective: implement the required graph algorithm catalog with tests and
registry metadata.

Implementation order:

1. DFS
2. Bellman-Ford
3. Floyd-Warshall
4. A*
5. Prim MST
6. Kruskal MST
7. connected components
8. cycle detection
9. bridges
10. articulation points
11. degree centrality
12. betweenness centrality
13. closeness centrality
14. eigenvector centrality
15. PageRank
16. community detection
17. maximum flow
18. minimum cut

Acceptance criteria:

- Manual algorithms are validated against NetworkX where practical.
- Advanced algorithms may delegate to NetworkX behind typed result wrappers.
- Algorithms return typed result objects.
- Negative-weight behavior is documented and tested.
- Algorithm registry exposes parameter requirements.

## Milestone 6: Interactive Visualization

Objective: replace static Matplotlib output with Plotly rendering.

Implementation steps:

1. Add graph snapshot conversion for visualization.
2. Add Plotly renderer.
3. Support path and traversal overlays.
4. Add light and dark themes.
5. Export HTML.
6. Add PNG and SVG export after image export dependencies are configured.

Acceptance criteria:

- Generated HTML opens independently.
- Hover text includes node and edge details.
- Path overlays are visually distinct.
- Renderer does not import CustomTkinter.

## Milestone 7: Desktop GUI

Objective: build a CustomTkinter application over the stable backend.

Implementation steps:

1. Add application shell.
2. Add sidebar navigation.
3. Add toolbar and search.
4. Add graph dashboard.
5. Add property inspector.
6. Add analytics panel.
7. Add simulation controls.
8. Add settings and about dialogs.
9. Add keyboard shortcuts.
10. Wire undo and redo through command history.

Acceptance criteria:

- GUI launches from `python main.py --gui`.
- Graph operations go through services and commands.
- User-facing errors are shown without crashing the app.
- Algorithm list is discovered from the registry.

## Milestone 8: Smart City Analytics

Objective: add domain-specific transport analysis.

Initial analytics:

- emergency routing
- hospital accessibility
- airport connectivity
- bottleneck detection
- critical infrastructure detection
- road closure impact
- congestion metrics
- infrastructure health score
- network resilience
- accessibility metrics

Acceptance criteria:

- Each analytic returns a structured result and recommendation text.
- Tests cover representative normal and failure scenarios.
- Analytics do not depend on GUI or Plotly.

## Milestone 9: Simulation Engine

Objective: simulate traffic and infrastructure disruption scenarios.

Initial scenarios:

- peak-hour congestion
- emergency vehicle routing
- road closures
- flood impact
- bridge failures
- dynamic rerouting

Acceptance criteria:

- Simulations are deterministic when seeded.
- Scenario results can be visualized and reported.
- Metrics are collected separately from playback rendering.

## Milestone 10: Reporting, Packaging, And CI

Objective: prepare the project for public portfolio use.

Implementation steps:

1. Add HTML reports.
2. Add PDF export.
3. Add CSV report export.
4. Expand README.
5. Add examples.
6. Add screenshots.
7. Add GitHub Actions CI.
8. Add license.

Acceptance criteria:

- `pytest` passes.
- `ruff`, `black`, and `isort` pass.
- README explains installation, usage, algorithms, and architecture.
- Reports include metrics, charts, recommendations, and simulation summaries.
