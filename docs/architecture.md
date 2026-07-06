# Target Architecture

## Architecture Goals

The application should evolve into a layered desktop platform where the domain
and graph algorithms can run independently from the GUI. This keeps the project
testable, reusable, and suitable for later command-line, notebook, or web
interfaces.

## Clean Architecture Layers

```text
Presentation Layer      CustomTkinter UI, dialogs, panels, keyboard shortcuts
Application Layer       services, commands, event bus, dependency container
Domain Layer            models, algorithm contracts, analytics result types
Infrastructure Layer    NetworkX adapter, repositories, import/export, logging
```

Dependency rule:

- Presentation depends on application services and view models.
- Application services coordinate workflows but do not own UI details.
- Domain models and algorithm contracts do not import UI, Plotly, or NetworkX
  adapters directly.
- Infrastructure implements persistence, rendering exports, and concrete graph
  storage.

## Proposed Package Layout

```text
app/
    core/
        command.py
        constants.py
        dependency_container.py
        enums.py
        events.py
        interfaces.py
        registry.py
        settings.py
    algorithms/
        traversal/
        shortest_path/
        mst/
        connectivity/
        centrality/
        flow/
    analytics/
        accessibility.py
        bottlenecks.py
        congestion.py
        infrastructure.py
        resilience.py
    config/
        development.yaml
        production.yaml
        testing.yaml
    models/
        edge.py
        graph.py
        node.py
        results.py
        simulation.py
    repository/
        graph_repository.py
    services/
        analytics_service.py
        graph_service.py
        import_export_service.py
        report_service.py
        simulation_service.py
    simulation/
        emergency.py
        engine.py
        flood.py
        road_closure.py
        scheduler.py
        traffic.py
    ui/
        app.py
        dashboard.py
        dialogs.py
        sidebar.py
        toolbar.py
    utils/
        exceptions.py
        validation.py
    visualization/
        animation.py
        export.py
        renderer.py
        themes.py
```

The first implementation milestone should create only the backend subset needed
for a working console demo:

```text
app/
    core/
        events.py
        registry.py
    models/
        graph.py
        results.py
    services/
        graph_service.py
    algorithms/
        traversal/
        shortest_path/
    utils/
        exceptions.py
        validation.py
tests/
main.py
pyproject.toml
requirements.txt
```

## Dependency Direction

```mermaid
flowchart TD
    UI["presentation: CustomTkinter"] --> App["application: services and commands"]
    UI --> Viz["visualization shell"]
    App --> Domain["domain: models and result contracts"]
    App --> Algorithms["domain algorithms"]
    App --> Analytics["domain analytics"]
    App --> Simulation["domain simulation"]
    App --> Infra["infrastructure: repositories and import/export"]
    Algorithms --> Domain
    Analytics --> Domain
    Simulation --> Domain
    Infra --> Domain
    Viz --> Domain
```

Rules:

- UI modules call services and render result objects.
- GUI modules never mutate NetworkX directly.
- Services own workflow coordination.
- Repositories own persistence and workspace file operations.
- Algorithms accept graph-like inputs and return typed dataclass results.
- Visualization accepts graph snapshots and result overlays.
- Models do not import UI, services, visualization, or algorithms.
- Utility exceptions and validators are shared across backend modules.

## Core Patterns

### Repository Pattern

`GraphRepository` should own loading and saving graph workspaces. The service
layer should ask the repository for graph data and should not know whether the
graph came from JSON, GraphML, GEXF, CSV, or an autosave file.

### Command Pattern

Graph mutations should eventually be represented as commands:

- `AddNodeCommand`
- `UpdateNodeCommand`
- `RemoveNodeCommand`
- `AddEdgeCommand`
- `UpdateEdgeCommand`
- `RemoveEdgeCommand`

Each command should support `execute` and `undo` so the GUI can provide reliable
undo and redo without duplicating business logic.

### Registry Pattern

Algorithms should register metadata separately from UI code. The GUI should ask
an `AlgorithmRegistry` which algorithms are available, what parameters they
require, and what result type they return.

### Event Bus

Application services should publish events rather than calling UI panels
directly. Initial event names:

- `GraphChanged`
- `NodeUpdated`
- `AlgorithmCompleted`
- `VisualizationUpdated`
- `ThemeChanged`
- `SimulationStarted`
- `SimulationFinished`

### Dependency Injection

A small dependency container should create and share services. This keeps
construction logic out of the GUI and makes tests able to replace repositories,
renderers, or settings with controlled implementations.

## Core Domain Models

Recommended initial dataclasses:

- `LocationNode`: identifier, display name, category, optional coordinates, and
  metadata.
- `RoadEdge`: source, target, distance or travel-time weight, capacity, status,
  and metadata.
- `GraphSnapshot`: immutable graph view for algorithms and visualization.
- `PathResult`: source, target, path nodes, total cost, algorithm name, and
  optional visited order.
- `TraversalResult`: start node, visited order, tree edges, and algorithm name.
- `ConnectivityResult`: connected flag, components, bridges, articulation
  points, and summary statistics.
- `ScenarioResult`: scenario name, affected roads or nodes, before metrics,
  after metrics, and recommendations.

## Service Boundaries

`GraphService` should provide graph lifecycle operations:

- create the sample smart-city graph
- add, update, and remove nodes
- add, update, and remove edges
- validate node existence and edge weights
- publish graph change events
- expose safe graph snapshots for algorithms and visualization

`ImportExportService` should handle JSON, CSV, GraphML, and GEXF while keeping
format-specific parsing out of graph algorithms.

`AnalyticsService` should coordinate smart-city metrics such as accessibility,
bottlenecks, resilience, critical infrastructure, and recommendations.

`SimulationService` should run seeded scenarios and return deterministic result
objects suitable for playback, visualization, and reports.

`ReportService` should assemble analytics, charts, recommendations, and scenario
summaries into HTML first. PDF export can be layered on once HTML reporting is
stable.

## Algorithm Strategy

Manual implementations should be used where they add educational and portfolio
value: BFS, DFS, Dijkstra, Bellman-Ford, Floyd-Warshall, A*, Prim, and Kruskal.
NetworkX should be used as a validation oracle in tests and as a production
fallback for advanced algorithms such as community detection, maximum flow, and
minimum cut.

Every algorithm should:

- avoid printing
- validate required nodes and edge weights
- return a dataclass result
- include deterministic ordering where practical
- register metadata in the algorithm registry
- have pytest comparisons against NetworkX behavior

## Visualization Strategy

Plotly should become the primary renderer after Phase 2 exposes graph snapshots.
The renderer should support:

- node hover details
- edge hover details
- node coloring by category or metric
- edge thickness by weight or congestion
- highlighted paths and traversals
- light and dark themes
- HTML export first
- PNG and SVG export after image export dependencies are configured

## GUI Strategy

The CustomTkinter application should be built after backend and visualization
boundaries are stable. The first GUI milestone should include:

- left navigation sidebar
- graph dashboard
- search field
- algorithm toolbar
- analytics panel
- status bar
- settings dialog
- about dialog
- keyboard shortcuts
- undo and redo wiring through commands

The GUI should never mutate NetworkX directly. All mutations should go through
`GraphService` or command objects owned by the application layer.

## Configuration And Logging

Configuration should be environment-specific:

- `development.yaml`
- `testing.yaml`
- `production.yaml`

No user-facing behavior should depend on hard-coded paths or magic constants
once the configuration milestone begins.

Logging should use named loggers and a central configuration function. Rotating
file handlers are appropriate for packaged desktop builds, while console logging
is sufficient during early backend milestones.
