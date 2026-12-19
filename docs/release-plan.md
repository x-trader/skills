# Release Plan

## v0.1.0

- MCP-only instruction skills
- AgentReady-first design
- Direct fallback guidance
- Type guidance
- Node data guidance
- Visual graph guidance

## v0.2.0

- More examples
- Eval prompts
- Client-specific installation notes

## v0.3.0

- Expand execution guidance if AgentReady execution tools become available

## Publishing an Assistance update

The Assistance versions of the skills live in `profiles/assistance`. Each
directory holds its instructions and Markdown references. Update
`requirements.json` whenever an instruction starts or stops requiring a named
tool. Declare the tool under its owning MCP surface. The graph plan profile
also requires the Assistance approval tool.

After merging the changes, push a new semver tag such as `v0.2.0` on the
reviewed commit. The release workflow checks the profile files and publishes the
GitHub release. The backend update workflow imports the tagged commit into a
reviewable pull request.
