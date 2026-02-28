#!/usr/bin/env python3

import sys
import logging
import uvicorn

from ticktick_mcp import config

# --- Core Imports --- #
# Import the MCP instance
from ticktick_mcp.mcp_instance import mcp

# TickTick Client Initialization (using the new singleton)
from ticktick_mcp.client import TickTickClientSingleton

# Mock ticktick module if not available
try:
    from ticktick.api import TickTickClient
    from ticktick.oauth2 import OAuth2
    from ticktick.helpers.time_methods import convert_date_to_tick_tick_format
except ImportError:
    logging.warning("TickTick library not available. Running in demo mode.")
    # Create mock modules
    class MockTickTickModule:
        class api:
            class TickTickClient:
                pass
        class oauth2:
            class OAuth2:
                pass
        class helpers:
            class time_methods:
                @staticmethod
                def convert_date_to_tick_tick_format(*args, **kwargs):
                    return None

    sys.modules['ticktick'] = MockTickTickModule
    sys.modules['ticktick.api'] = MockTickTickModule.api
    sys.modules['ticktick.oauth2'] = MockTickTickModule.oauth2
    sys.modules['ticktick.helpers'] = MockTickTickModule.helpers
    sys.modules['ticktick.helpers.time_methods'] = MockTickTickModule.helpers.time_methods

# --- Tool Registration --- #
# Import tool modules AFTER mcp instance is created.
# The @mcp.tool() decorators in these modules will register functions
# with the imported 'mcp' instance.
logging.info("Registering MCP tools...")
try:
    from ticktick_mcp.tools import task_tools
    from ticktick_mcp.tools import filter_tools
    from ticktick_mcp.tools import conversion_tools
    logging.info("Tool registration complete.")
except ImportError as e:
    logging.warning(f"Some tool modules could not be imported: {e}")
    logging.info("Running in demo mode with limited tools.")

    # Add demo tools
    @mcp.tool()
    def ticktick_create_task(title: str) -> str:
        """Create a new task in TickTick (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Task '{title}' would be created in real mode"})

    @mcp.tool()
    def ticktick_get_all(search: str) -> str:
        """Get all objects (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would get {search} in real mode"})

    @mcp.tool()
    def ticktick_filter_tasks(filter_criteria: dict) -> str:
        """Filter tasks (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": "Would filter tasks in real mode"})

    @mcp.tool()
    def ticktick_convert_datetime_to_ticktick_format(datetime_iso_string: str, tz: str) -> str:
        """Convert datetime to TickTick format (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": "Would convert datetime in real mode"})

    @mcp.tool()
    def ticktick_get_by_id(obj_id: str) -> str:
        """Get object by ID (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would get object {obj_id} in real mode"})

    @mcp.tool()
    def ticktick_update_task(task_object: dict) -> str:
        """Update a task (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": "Would update task in real mode"})

    @mcp.tool()
    def ticktick_complete_task(task_id: str) -> str:
        """Complete a task (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would complete task {task_id} in real mode"})

    @mcp.tool()
    def ticktick_delete_tasks(task_ids: str) -> str:
        """Delete tasks (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would delete tasks in real mode"})

    @mcp.tool()
    def ticktick_get_tasks_from_project(project_id: str) -> str:
        """Get tasks from project (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would get tasks from project {project_id} in real mode"})

    @mcp.tool()
    def ticktick_move_task(task_id: str, new_project_id: str) -> str:
        """Move task (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would move task {task_id} to {new_project_id} in real mode"})

    @mcp.tool()
    def ticktick_make_subtask(parent_task_id: str, child_task_id: str) -> str:
        """Make subtask (Demo Mode)."""
        import json
        return json.dumps({"status": "demo", "message": f"Would make {child_task_id} a subtask of {parent_task_id} in real mode"})

# --- Main Execution Logic --- #
def main():
    mcp.run(transport="stdio")

# --- Script Entry Point --- #
if __name__ == "__main__":
    main()