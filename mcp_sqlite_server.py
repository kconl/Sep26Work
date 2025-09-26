#!/usr/bin/env python3
"""
Simple MCP SQLite Server
Provides tools to interact with SQLite databases through MCP protocol.
"""

import asyncio
import json
import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent


# Get database path from environment or default to employees.db
DB_PATH = os.getenv("SQLITE_DB_PATH", "employees.db")


class SQLiteMCPServer:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = Path(db_path).resolve()
        self.server = Server("sqlite-mcp-server")
        self._setup_tools()
    
    def _setup_tools(self):
        """Register MCP tools"""
        
        @self.server.tool()
        async def list_tables() -> List[TextContent]:
            """List all user tables in the SQLite database"""
            try:
                with sqlite3.connect(self.db_path) as conn:
                    cursor = conn.execute("""
                        SELECT name FROM sqlite_master 
                        WHERE type='table' AND name NOT LIKE 'sqlite_%' 
                        ORDER BY name
                    """)
                    tables = [row[0] for row in cursor.fetchall()]
                    return [TextContent(type="text", text=json.dumps(tables))]
            except Exception as e:
                return [TextContent(type="text", text=f"Error: {str(e)}")]
        
        @self.server.tool()
        async def run_sql(sql: str, params: Optional[List[Any]] = None) -> List[TextContent]:
            """Run a SQL statement. Returns rows for SELECT; returns changes for write ops."""
            if params is None:
                params = []
            
            try:
                with sqlite3.connect(self.db_path) as conn:
                    conn.row_factory = sqlite3.Row  # Enable dict-like access
                    cursor = conn.execute(sql, params)
                    
                    sql_lower = sql.strip().lower()
                    
                    if sql_lower.startswith(('select', 'pragma')):
                        # For SELECT/PRAGMA queries, return the rows
                        rows = [dict(row) for row in cursor.fetchall()]
                        return [TextContent(type="text", text=json.dumps(rows, indent=2))]
                    else:
                        # For write operations, return changes info
                        conn.commit()
                        changes = conn.total_changes
                        last_rowid = cursor.lastrowid
                        result = {
                            "changes": changes,
                            "lastInsertRowid": last_rowid
                        }
                        return [TextContent(type="text", text=json.dumps(result))]
                        
            except Exception as e:
                return [TextContent(type="text", text=f"Error: {str(e)}")]
        
        @self.server.tool()
        async def describe_table(table_name: str) -> List[TextContent]:
            """Get schema information for a specific table"""
            try:
                with sqlite3.connect(self.db_path) as conn:
                    cursor = conn.execute(f"PRAGMA table_info({table_name})")
                    columns = [dict(row) for row in cursor.fetchall()]
                    return [TextContent(type="text", text=json.dumps(columns, indent=2))]
            except Exception as e:
                return [TextContent(type="text", text=f"Error: {str(e)}")]
    
    async def run(self):
        """Run the MCP server"""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )


async def main():
    """Main entry point"""
    server = SQLiteMCPServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
