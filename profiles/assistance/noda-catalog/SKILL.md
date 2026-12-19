---
name: noda-catalog
description: Find catalog nodes, concepts, patterns, and compatible ports for the current Studio project.
---

Use the authorized Direct projectContextId supplied by Assistance. Start with `search_available_nodes` for the selected project version and `get_node_details` for a returned code. Use a focused query and a small limit. To discover candidate names from a short or vague (including Persian) request, use `search_catalog` with that same handle and `includeInstallable: false`, then confirm the candidate with Direct node details.
When proposing a connection in an existing visual graph, check the candidate edge with `check_port_compatibility` using the graph ID and authorized project handle. Read [catalog search](references/catalog-search.md) for examples.
