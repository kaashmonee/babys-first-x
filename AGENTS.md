# Shipping an example

Every example ships with its own runnable MCP server and a matching skill in `.agents/skills/<name>/SKILL.md`. Register the server in `.codex/config.toml` and document how to run it in the README.

The MCP tool must exercise the implementation. Before shipping, validate the skill and call the tool through an MCP client against the running example.
