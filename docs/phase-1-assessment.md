# Phase 1 Assessment

## Current State

The project currently consists of a single executable Python script,
`smart_city.py`, plus one generated Matplotlib image. The script creates a small
undirected weighted NetworkX graph, prints basic degree and connectivity
analysis, runs BFS and Dijkstra, and renders the graph to `smart_city_network.png`.

This is a useful proof of concept. It demonstrates the core domain idea and
already uses NetworkX appropriately for graph storage and validation. However,
it is still structured as an academic script rather than a production-quality
application.

## Strengths

- Uses NetworkX, a mature and appropriate graph library.
- Keeps graph edge weights explicit through the `weight` attribute.
- Includes a manual Dijkstra implementation, which is useful for learning and
  future algorithm validation.
- Uses logging for lifecycle events instead of only printing.
- Uses deterministic graph layout with `seed=42`, improving reproducibility.
- Provides a clear initial smart-city domain model with hospitals, airport,
  residential zones, market, university, and technology park.

## Weaknesses

- Business logic, user interaction, algorithm execution, visualization, and
  persistence are mixed in one class.
- Methods print directly to the console, which makes testing and GUI reuse hard.
- Input handling is interactive only, with no validation before algorithm calls.
- Exceptions are swallowed with a broad `except`, hiding real failure causes.
- BFS uses `list.pop(0)`, which is inefficient for larger graphs.
- Dijkstra does not explicitly handle disconnected graphs or negative weights.
- There are no dataclasses for domain concepts such as locations, roads, paths,
  or analysis results.
- There is no package structure, test suite, dependency declaration, formatter
  configuration, or application entry point separation.
- Visualization is static Matplotlib output and calls `plt.show()`, which blocks
  automation and is unsuitable for the target desktop experience.
- The generated image path is hard-coded relative to the current working
  directory.
- Console output includes non-ASCII symbols that can fail on legacy Windows
  encodings; the broad `except` in `shortest_path` currently hides that root
  cause.
- The project is not currently a Git repository in this folder.

## Risks To Address First

- Refactoring too much at once could break the existing demo behavior.
- GUI work before backend separation would duplicate logic and create fragile
  coupling.
- Adding many algorithms without result models and tests would make correctness
  difficult to verify.
- Replacing Matplotlib with Plotly should happen after graph services expose
  clean, serializable data.
- Console formatting should be separated from algorithm execution so encoding
  issues cannot make valid graph operations look like pathfinding failures.

## Recommended Phase 2 Scope

Phase 2 should create the backend foundation while preserving the existing demo
graph and behavior:

1. Create the `app/` package with modules for models, services, algorithms,
   visualization, config, and utilities.
2. Move graph construction and mutation into a `GraphService`.
3. Add domain dataclasses for nodes, edges, paths, and analysis results.
4. Replace print-based methods with return values.
5. Add meaningful custom exceptions for invalid nodes, invalid weights,
   disconnected paths, and import/export failures.
6. Keep `smart_city.py` or `main.py` as a thin compatibility entry point.
7. Add pytest coverage for graph creation, BFS order, Dijkstra distances,
   shortest path, and connectivity.

## Definition Of Done For Phase 2

- Existing graph can still be created and analyzed.
- Algorithms return typed results instead of printing.
- Console demo still works through a thin entry point.
- Tests can run with `pytest`.
- No GUI code depends directly on NetworkX internals.
