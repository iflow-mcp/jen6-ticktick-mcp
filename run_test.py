#!/usr/bin/env python3
"""
Mock test runner for TickTick MCP server.
This script creates a minimal MCP server that shows the tool list without requiring TickTick credentials.
"""

import sys
import json
import logging

# Add src to path
sys.path.insert(0, '/app/auto-mcp-upload/data/12985/src')

# Mock ticktick module
class MockTickTickModule:
    class helpers:
        class time_methods:
            @staticmethod
            def convert_date_to_tick_tick_format(*args, **kwargs):
                return None

# Inject mock module
sys.modules['ticktick'] = MockTickTickModule()
sys.modules['ticktick.helpers'] = MockTickTickModule.helpers
sys.modules['ticktick.helpers.time_methods'] = MockTickTickModule.helpers.time_methods

# Now import the real modules
from mcp.server.fastmcp import FastMCP

# Create a minimal MCP instance
mcp = FastMCP("ticktick-mcp-test")

# Add mock tools
@mcp.tool()
def ticktick_create_task(title: str) -> str:
    """Create a new task in TickTick (Demo Mode)."""
    return json.dumps({"status": "demo", "message": f"Task '{title}' would be created in real mode"})

@mcp.tool()
def ticktick_get_all(search: str) -> str:
    """Get all objects (Demo Mode)."""
    return json.dumps({"status": "demo", "message": f"Would get {search} in real mode"})

@mcp.tool()
def ticktick_filter_tasks(filter_criteria: dict) -> str:
    """Filter tasks (Demo Mode)."""
    return json.dumps({"status": "demo", "message": "Would filter tasks in real mode"})

@mcp.tool()
def ticktick_convert_datetime_to_ticktick_format(datetime_iso_string: str, tz: str) -> str:
    """Convert datetime to TickTick format (Demo Mode)."""
    return json.dumps({"status": "demo", "message": "Would convert datetime in real mode"})

# Run the server
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    mcp.run(transport="stdio")