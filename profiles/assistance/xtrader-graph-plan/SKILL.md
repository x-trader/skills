---
name: xtrader-graph-plan
description: Prepare and review an operation-level proposal for a Studio visual graph edit.
---

Follow the built-in Assistance `plan-graph-edit` procedure for submitting and applying a plan. Read the existing graph using `get_graph` with the authorized Studio context handle and inspect relevant node schema using `get_node_details`. Check the proposed connections with `check_port_compatibility`. Describe the intended edits as small operations, then present the complete proposed graph in the shape requested by `plan_graph_change`. Read [reviewing changes](references/reviewing-changes.md) before preparing the proposal.
