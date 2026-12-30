---
name: postgres-hello
description: Run or verify the babys-first-x PostgreSQL hello extension through its MCP tool. Use for greetings from this extension, checking its SQL default, or testing a change to its C implementation.
---

# PostgreSQL hello

Use the `hello` tool on the `postgres_hello` MCP server. Return the greeting from PostgreSQL verbatim.

- For a named greeting, pass the exact name as `{"name": "Ada"}`.
- For the default greeting, pass `{}` so PostgreSQL executes `hello()`. An empty string is a supplied name.
- To verify a change, call both forms and compare the results with `postgres/hello/hello.c` and `postgres/hello/hello--1.0.sql`.

The project MCP config launches `sh .dis/mcp` from the trusted repo root. If the tool is unavailable, check `dis status` and run `dis up` if the container is stopped. Verify the database with `dis run psql -c 'SELECT hello();'`. The checkout is mounted at `/src` and the extension is compiled at startup. After editing the C code, restart the disposable environment with `dis down` followed by `dis up` before testing.
