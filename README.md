# Smart City Network

Smart City Network is a Python-based transportation network analysis project.
It models key locations in a city as graph nodes, roads as weighted edges, and
uses graph algorithms to analyze connectivity, traversal, and shortest routes.

The current version is a runnable proof of concept. The repository also includes
architecture and migration documentation for evolving it into a production-style
desktop Smart City Network Analysis Platform.

## Current Features

- Weighted smart-city road network built with NetworkX
- Degree analysis
- Handshaking theorem verification
- Breadth-first search traversal
- Manual Dijkstra distance calculation
- NetworkX shortest path calculation
- Connectivity check
- Matplotlib graph visualization
- Highlighted shortest path in the generated network image

## Project Structure

```text
.
+-- smart_city.py
+-- README.md
+-- docs/
    +-- architecture.md
    +-- engineering-governance.md
    +-- phase-1-assessment.md
    +-- refactoring-plan.md
```

## Requirements

- Python 3.10 or newer
- NetworkX
- Matplotlib

Install dependencies:

```powershell
pip install networkx matplotlib
```

If your system uses the Python launcher on Windows, use:

```powershell
py -m pip install networkx matplotlib
```

## How To Run

From PowerShell:

```powershell
cd "C:\Users\HP\Downloads\dms project"
python smart_city.py
```

If `python` is not recognized, run:

```powershell
py smart_city.py
```

When prompted, enter a source and destination location.

Example:

```text
Enter source location: Central Hub
Enter destination location: Airport
```

Valid locations:

- Central Hub
- Hospital
- University
- Tech Park
- Airport
- Market
- Residential A
- Residential B

The script prints graph analysis in the terminal and opens a Matplotlib window
with the smart-city network visualization.

## Example Output

For `Central Hub` to `Airport`, the current shortest route is:

```text
Central Hub -> Airport
Distance: 12 km
```

## Documentation

The `docs/` folder contains the engineering plan for the production version:

- `phase-1-assessment.md`: current strengths, weaknesses, and technical debt
- `architecture.md`: target Clean Architecture design and module boundaries
- `refactoring-plan.md`: milestone-by-milestone migration plan
- `engineering-governance.md`: development rules, quality gates, and testing
  strategy

## Roadmap

Planned milestones:

1. Backend package structure with typed models and services
2. Algorithm registry and event bus
3. Import/export support for JSON, CSV, GraphML, and GEXF
4. Undo and redo through command objects
5. Expanded graph algorithms
6. Interactive Plotly visualization
7. CustomTkinter desktop GUI
8. Smart-city analytics
9. Simulation engine
10. Reporting, packaging, and CI

## Notes

This repository is being developed incrementally. The current runnable entry
point is `smart_city.py`; the full desktop application architecture is planned
in the documentation and will be implemented milestone by milestone.

## License

No license has been added yet. Add a license before distributing or accepting
external contributions.
