---
name: postgres-hello
description: Run or verify the babys-first-x PostgreSQL hello extension through its MCP tool. Use for greetings from this extension, checking its SQL default, or testing a change to its C implementation.
---

# PostgreSQL hello

Use the `hello` tool on the `postgres_hello` MCP server. Return the greeting from PostgreSQL verbatim.

- For a named greeting, pass the exact name as `{"name": "Ada"}`.
- For the default greeting, pass `{}` so PostgreSQL executes `hello()`. An empty string is a supplied name.
- To verify a change, call both forms and compare the results with `postgres/hello/hello.c` and `postgres/hello/hello--1.0.sql`.

If the server is unavailable, check that Codex started in the trusted repo root and that `uv` is on the path. If the database connection fails, check the `PGHOST`, `PGUSER`, and `PGDATABASE` settings. An undefined function usually means the extension is missing from that database or its schema is outside the search path. Use the README's disposable Docker setup for a fresh demo.
