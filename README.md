# babys-first-x

Hello worlds for things I want to understand by building them.

## PostgreSQL extension

The [first experiment](postgres/hello) adds a SQL function that runs C code inside PostgreSQL.

```sql
CREATE EXTENSION hello;
SELECT hello();           -- Hello, world!
SELECT hello('Postgres'); -- Hello, Postgres!
```

### Try it in Docker

From the repo root, start a disposable PostgreSQL 16 container with the source mounted read-only.

```sh
docker run --rm -it -v "$PWD/postgres/hello:/src:ro" postgres:16 bash
```

Inside the container, install the compiler and server headers, build the extension, and open a SQL prompt. The server listens only on a local socket.

```sh
apt-get update
apt-get install -y --no-install-recommends build-essential postgresql-server-dev-16
cp -r /src /tmp/hello
cd /tmp/hello
make
make install
gosu postgres initdb -D /tmp/pgdata --no-locale -E UTF8
gosu postgres pg_ctl -D /tmp/pgdata -l /tmp/pg.log -o "-c listen_addresses=''" start
psql -U postgres
```

Run the SQL above. Type `\q` to leave psql and `exit` to discard the container.

### How the pieces fit

1. [Makefile](postgres/hello/Makefile) uses PostgreSQL's build rules (PGXS) to compile `hello.so`. `make install` copies the library, control file, and SQL script into the server installation.
2. [hello.control](postgres/hello/hello.control) tells `CREATE EXTENSION hello` to use version `1.0` and supplies the library path for `MODULE_PATHNAME`.
3. [hello--1.0.sql](postgres/hello/hello--1.0.sql) registers the SQL function in the current database and points it at the C symbol `hello`. The default argument supplies `world`. `STRICT` makes PostgreSQL return NULL for `hello(NULL)` without calling C.
4. [hello.c](postgres/hello/hello.c) reads the first argument, formats the greeting, and returns PostgreSQL `text`. Try changing the format string, rebuilding, and opening a fresh psql session to load the new library.

If you already have a local server, run `make` and `make install` in `postgres/hello` with a C compiler, Make, and the matching PostgreSQL server headers installed. Use the server's `pg_config` and install with write access to its directories. Run `CREATE EXTENSION hello` as a database superuser in each database where you want the function.
