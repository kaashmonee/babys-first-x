# babys-first-x

Hello worlds for things I want to understand by building them. Every example ships with an MCP server and a skill.

## PostgreSQL extension

The [first experiment](postgres/hello) adds a SQL function that runs C code inside PostgreSQL. The [MCP server](postgres/hello/server.py) exposes it as the `hello` tool. The [postgres-hello skill](.agents/skills/postgres-hello/SKILL.md) shows an agent how to use it.

### Try it with `.dis`

Install [dis](https://github.com/candacelabs/dis) and start Docker. From the repo root, run

```sh
dis up
dis run psql -c 'SELECT hello();' -c "SELECT hello('Postgres');"
```

The [.dis environment](.dis/Dockerfile) mounts the checkout at `/src`. On startup it builds the extension in `/tmp/hello`, starts PostgreSQL 16 on a local socket, and runs `CREATE EXTENSION hello`. The two queries return `Hello, world!` and `Hello, Postgres!`.

For an interactive SQL prompt, run `dis shell` followed by `psql`.

### Try it through MCP

With the container running, start Codex in the repo root and trust the checkout to load [the project MCP config](.codex/config.toml). Ask Codex **$postgres-hello greet Ada, then try the default greeting**.

The [launcher](.dis/mcp) runs the MCP server inside the same container. For another MCP client, use `sh .dis/mcp` from the repo root as the stdio command. The tool sends `SELECT hello($1::text)` with a bound name or `SELECT hello()` when you omit it.

Run `dis down` from the repo root when you're done. After editing the C code, run `dis down` followed by `dis up` to build the new version in a fresh database.

### How the pieces fit

1. [Makefile](postgres/hello/Makefile) uses PostgreSQL's build rules (PGXS) to compile `hello.so`. `make install` copies the library, control file, and SQL script into the server installation.
2. [hello.control](postgres/hello/hello.control) tells `CREATE EXTENSION hello` to use version `1.0` and supplies the library path for `MODULE_PATHNAME`.
3. [hello--1.0.sql](postgres/hello/hello--1.0.sql) registers the SQL function in the current database and points it at the C symbol `hello`. The default argument supplies `world`. `STRICT` makes PostgreSQL return NULL for `hello(NULL)` without calling C.
4. [hello.c](postgres/hello/hello.c) reads the first argument, formats the greeting, and returns PostgreSQL `text`. Try changing the format string, rebuilding, and opening a fresh psql session to load the new library.

If you already have a local server, run `make` and `make install` in `postgres/hello` with a C compiler, Make, and the matching PostgreSQL server headers installed. Use the server's `pg_config` and install with write access to its directories. Run `CREATE EXTENSION hello` as a database superuser in each database where you want the function.
