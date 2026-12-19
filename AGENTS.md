# Agent Instructions

When working with Noda through MCP, use the skills in `plugins/noda-mcp/skills`.

Default endpoint:

```text
/mcp/agent-ready/v1
```

Direct endpoint:

```text
/mcp
```

Do not use Direct MCP tools unless AgentReady v1 lacks the required capability.

Recommended skill activation order:

1. `noda-session`
2. `noda-governance`
3. `noda-catalog`
4. `noda-types` when type details, object/enum types, compatibility, or type mutation are involved
5. `noda-nodes` when node schema, form data, input values, generic params, or array port types are involved
6. `noda-core-nodes` when working with Core visual scripting nodes (arithmetic, logic, flow control, data manipulation, IO ports)
7. `noda-visual-graphs` when VisualNode, FlowGraph, nested visual nodes, public port nodes, or port kinds are involved
8. `noda-graph-plan`
9. `noda-backtests` for backtest execution or result analysis
10. `noda-direct` only when needed
