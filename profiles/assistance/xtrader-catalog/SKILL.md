---
name: xtrader-catalog
description: Find catalog nodes, concepts, patterns, and compatible ports for the current Studio project.
---

Use the Studio project name already supplied by Assistance. For exploratory discovery, call `search_catalog` with that name as `request.projectName`, a focused `query`, `includeInstallable: false`, and a small limit. Treat search results as candidates and use exact returned node codes.
Use `resolve_intent_concepts` to refine vague intent. For a proposed connection, verify source and target port schema and call `check_port_compatibility` with the returned type references. Use [catalog search](references/catalog-search.md) for examples.
