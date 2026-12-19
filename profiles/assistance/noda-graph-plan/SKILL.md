---
name: noda-graph-plan
description: Prepare and review an operation-level proposal for a Studio visual graph edit.
---

Follow the built-in Assistance `plan-graph-edit` procedure for submitting and applying a plan. Read the graph revision with `get_graph` or `get_graph_summary` and inspect relevant node schema with `get_node_details`. Use `get_graph_page` if a full graph read is too large. For a proposed edge, run `check_port_compatibility` with the authorized project handle and graph ID.
Submit bounded operations to `plan_graph_change` with the exact `ifMatchRevision` from the graph read. Supported operations are `upsertNode`, `removeNode`, `upsertEdge`, and `removeEdge`. On a revision conflict, read the current graph and revise the proposal before asking for approval. See [reviewing changes](references/reviewing-changes.md).
