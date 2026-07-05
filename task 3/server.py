from mcp.server.fastmcp import FastMCP
from database import connect, initialize

# Initialize the sample database
initialize()

# Create MCP Server
mcp = FastMCP("Postgres Explorer")


@mcp.tool()
def list_schemas():
    """
    Purpose:
    List all tables in the database.

    Parameters:
    None

    Example Input:
    None

    Example Output:
    ["employees"]

    Side Effects:
    None
    """

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = [row[0] for row in cursor.fetchall()]

    conn.close()

    return tables


@mcp.tool()
def describe_table(table_name: str):
    """
    Purpose:
    Describe the structure of a database table.

    Parameters:
    table_name (string)

    Example Input:
    employees

    Example Output:
    Column definitions

    Side Effects:
    None
    """

    if not table_name:
        return {"error": "table_name cannot be empty"}

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA table_info({table_name})")

    columns = cursor.fetchall()

    conn.close()

    return columns


@mcp.tool()
def run_query(query: str):
    """
    Purpose:
    Execute a read-only SQL query.

    Parameters:
    query (string)

    Example Input:
    SELECT * FROM employees LIMIT 5

    Example Output:
    Query results

    Side Effects:
    None
    """

    if not query:
        return {"error": "Query cannot be empty"}

    query = query.strip()

    if not query.lower().startswith("select"):
        return {
            "error": "Only SELECT queries are allowed."
        }

    try:
        conn = connect()
        cursor = conn.cursor()

        cursor.execute(query)

        rows = cursor.fetchmany(10)

        conn.close()

        return rows

    except Exception as e:
        return {
            "error": str(e)
        }


if __name__ == "__main__":
    mcp.run()