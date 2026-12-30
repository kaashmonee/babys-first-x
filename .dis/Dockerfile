FROM postgres:16

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential postgresql-server-dev-16 python3 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.9.15 /uv /usr/local/bin/uv

ENV PGDATA=/tmp/pgdata PGUSER=postgres PGDATABASE=postgres
RUN gosu postgres initdb --no-locale -E UTF8 --auth-local=trust --auth-host=reject

LABEL dis.workspace="/src"
LABEL dis.post_create="cp -r postgres/hello /tmp/hello && make -C /tmp/hello install && gosu postgres pg_ctl -l /tmp/postgres.log -o '-c listen_addresses=' start && psql -c 'CREATE EXTENSION hello'"
WORKDIR /src
CMD ["sleep", "infinity"]
