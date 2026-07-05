# Task 3 - MCP Server

## Overview

This project implements a local MCP server using FastMCP.

Transport:
- stdio

Database:
- SQLite

Tools:
- list_schemas
- describe_table
- run_query

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python server.py
```

## Claude Desktop Config

```json
{
  "mcpServers": {
    "postgres-explorer": {
      "command": "python",
      "args": [
        "PATH_TO_SERVER/server.py"
      ]
    }
  }
}
```

## Sample Prompts

1. List all tables.

2. Describe the employees table.

3. Run

SELECT * FROM employees;

4. Show all employees with salary greater than 70000.

5. Count the number of employees.