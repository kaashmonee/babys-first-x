# babys-first-x

Hello worlds for things I want to understand by building them. Every example ships with an MCP server and a skill.

## PostgreSQL extension

The [first experiment](postgres/hello) adds a SQL function that runs C code inside PostgreSQL. The [MCP server](postgres/hello/server.py) exposes it as the `hello` tool. The [postgres-hello skill](.agents/skills/postgres-hello/SKILL.md) shows an agent how to use it.

```sql
CREATE EXTENSION hello;
SELECT hello();           -- Hello, world!
SELECT hello('Postgres'); -- Hello, Postgres!
```

### Try it in Docker

From the repo root, start a disposable PostgreSQL 16 container. The socket lives in a private temporary directory so the MCP server on your host can connect without opening a TCP port.

```sh
export PGHOST="$(mktemp -d)/socket" PGUSER=postgres PGDATABASE=postgres
echo "$PGHOST"
docker run --rm -it -v "$PWD/postgres/hello:/src:ro" -v "$PGHOST:/var/run/postgresql" postgres:16 bash
```

Inside the container, install the compiler and server headers, build the extension, and open a SQL prompt. The server listens only on a local socket.

```sh
apt-get update
apt-get install -y --no-install-recommends build-essential postgresql-server-dev-16
cp -r /src /tmp/hello
cd /tmp/hello
make
make install
install -d -o postgres -m 755 /var/run/postgresql
gosu postgres initdb -D /tmp/pgdata --no-locale -E UTF8
gosu postgres pg_ctl -D /tmp/pgdata -l /tmp/pg.log -o "-c listen_addresses=''" start
psql -U postgres
```

Run the SQL above, then type `\q` to leave psql. Keep the container running for the MCP demo.

### Try it through MCP

With [uv](https://docs.astral.sh/uv/getting-started/installation/) installed on the host, open another terminal in the repo root. Use the socket path printed in the first terminal.

```sh
export PGHOST=/path/to/socket PGUSER=postgres PGDATABASE=postgres
codex
```

Trust the checkout to load [the project MCP config](.codex/config.toml). Ask Codex **$postgres-hello greet Ada, then try the default greeting**. The tool sends `SELECT hello($1::text)` with a bound name or `SELECT hello()` when you omit it.

For a different MCP client, use `uv run --script postgres/hello/server.py` from the repo root with stdio and the same PostgreSQL environment. The server also works with an existing database that has the extension installed.

When you're done, run `gosu postgres pg_ctl -D /tmp/pgdata stop` and `exit` in the container. Remove the empty socket directory and its temporary parent with `rmdir "$PGHOST" "$(dirname "$PGHOST")"`.

### How the pieces fit

1. [Makefile](postgres/hello/Makefile) uses PostgreSQL's build rules (PGXS) to compile `hello.so`. `make install` copies the library, control file, and SQL script into the server installation.
2. [hello.control](postgres/hello/hello.control) tells `CREATE EXTENSION hello` to use version `1.0` and supplies the library path for `MODULE_PATHNAME`.
3. [hello--1.0.sql](postgres/hello/hello--1.0.sql) registers the SQL function in the current database and points it at the C symbol `hello`. The default argument supplies `world`. `STRICT` makes PostgreSQL return NULL for `hello(NULL)` without calling C.
4. [hello.c](postgres/hello/hello.c) reads the first argument, formats the greeting, and returns PostgreSQL `text`. Try changing the format string, rebuilding, and opening a fresh psql session to load the new library.

If you already have a local server, run `make` and `make install` in `postgres/hello` with a C compiler, Make, and the matching PostgreSQL server headers installed. Use the server's `pg_config` and install with write access to its directories. Run `CREATE EXTENSION hello` as a database superuser in each database where you want the function.
