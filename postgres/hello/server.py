# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.30.0", "psycopg[binary]==3.3.11"]
# ///

import psycopg
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

server = FastMCP("postgres-hello")


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
def hello(name: str | None = None) -> str:
    """Call the PostgreSQL hello extension. Omit name to greet the world."""
    with psycopg.connect(connect_timeout=5) as connection:
        if name is None:
            result = connection.execute("SELECT hello()")
        else:
            result = connection.execute("SELECT hello(%s::text)", (name,))
        return result.fetchone()[0]


if __name__ == "__main__":
    server.run()
