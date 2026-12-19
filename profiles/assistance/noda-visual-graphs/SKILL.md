---
name: noda-visual-graphs
description: Explain the structure, public ports, and connections of an existing Studio visual graph.
---

Use the Studio project context handle to read the selected graph with `get_graph`. If it is too large, use `get_graph_summary` and `get_graph_page` with the revision and next offset returned by the tool. Use `get_node_details` when you need the exact schema of a returned node code. Inspect direction, port kind, and type before suggesting a connection. See [visual graph structure](references/graph-structure.md). For edits, use the Assistance `plan-graph-edit` procedure.
