# Install

This repository is a skills pack for agents that use Noda MCP.

## Setup

1. Clone this repository into your agent's skills directory.
2. Ensure the plugin path in `.agents/plugins/marketplace.json` resolves correctly for your agent runtime.
3. Verify the plugin loads:
   ```
   ls plugins/noda-mcp/skills/
   ```
   Expected output: ten skill directories.

## Activation

Skills are activated automatically when the task matches their `description` frontmatter. The recommended activation order is:

1. `noda-session`
2. `noda-governance`
3. `noda-catalog`
4. `noda-types` (when type details, object/enum types, compatibility, or type mutation are involved)
5. `noda-nodes` (when node schema, form data, input values, generic params, or array port types are involved)
6. `noda-core-nodes` (when working with Core visual scripting nodes — arithmetic, logic, flow control, data manipulation, IO ports)
7. `noda-visual-graphs` (when VisualNode, FlowGraph, nested visual nodes, public port nodes, or port kinds are involved)
8. `noda-graph-plan`
9. `noda-backtests` (for backtest execution or result analysis)
10. `noda-direct` (only when needed)

## Dependencies

- An agent runtime that supports Agent Skills
- Access to an Noda MCP server exposing `/mcp/agent-ready/v1` and optionally `/mcp`
