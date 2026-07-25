#!/usr/bin/env python3
"""
MCP Server: Smart Banking Notification AI Agent Orchestrator
Exposes banking alert engine and orchestration state via Model Context Protocol (MCP).

Usage:
    python3 mcp_server.py

The server listens on stdin/stdout for JSON-RPC 2.0 messages from MCP clients
(Claude IDE, VS Code extensions, Python clients, etc.).

Protocol: MCP (Model Context Protocol) over stdio
"""

import json
import logging
import sys
from typing import Any, Dict, Optional

from mcp_tools import TOOLS, execute_tool


# Configure logging to stderr so it doesn't interfere with stdout protocol
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)


class MCPServer:
    """Smart Banking Notification AI Agent MCP Server."""

    def __init__(self):
        """Initialize MCP server."""
        self.version = "1.0.0"
        self.name = "banking-agent-orchestrator"
        self.tools = TOOLS

    def handle_call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle tool call request.

        Args:
            tool_name: Name of the tool to call
            arguments: Tool arguments

        Returns:
            Tool result
        """
        logger.info(f"Calling tool: {tool_name} with args: {arguments}")

        if tool_name not in self.tools:
            return {
                "success": False,
                "error": f"Tool '{tool_name}' not found",
                "available_tools": list(self.tools.keys())
            }

        try:
            result = execute_tool(tool_name, arguments)
            logger.info(f"Tool {tool_name} completed successfully")
            return result
        except Exception as e:
            logger.error(f"Tool {tool_name} failed: {str(e)}", exc_info=True)
            return {
                "success": False,
                "error": str(e)
            }

    def handle_list_tools(self) -> Dict[str, Any]:
        """
        Handle list tools request (MCP protocol).

        Returns:
            List of available tools with descriptions.
        """
        tools_list = []
        for tool_name, tool_spec in self.tools.items():
            tools_list.append({
                "name": tool_name,
                "description": tool_spec["description"],
                "inputSchema": tool_spec["inputSchema"]
            })

        return {"tools": tools_list}

    def process_message(self, message: str) -> str:
        """
        Process incoming JSON-RPC 2.0 message.

        Args:
            message: JSON-encoded message

        Returns:
            JSON-encoded response
        """
        try:
            data = json.loads(message)
            logger.debug(f"Received message: {data}")

            # Handle JSON-RPC 2.0 request
            if "jsonrpc" in data and data["jsonrpc"] == "2.0":
                method = data.get("method")
                params = data.get("params", {})
                msg_id = data.get("id")

                # Built-in MCP methods
                if method == "_mcp.initialize":
                    response = {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": {
                            "name": self.name,
                            "version": self.version,
                            "protocolVersion": "2024-11-05"
                        }
                    }
                    return json.dumps(response)

                elif method == "_mcp.resources.list":
                    response = {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": {"resources": []}
                    }
                    return json.dumps(response)

                elif method == "tools/list":
                    result = self.handle_list_tools()
                    response = {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": result
                    }
                    return json.dumps(response)

                elif method == "tools/call":
                    tool_name = params.get("name")
                    arguments = params.get("arguments", {})
                    result = self.handle_call_tool(tool_name, arguments)
                    response = {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": result
                    }
                    return json.dumps(response)

                else:
                    # Unknown method
                    response = {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "error": {
                            "code": -32601,
                            "message": f"Method not found: {method}"
                        }
                    }
                    return json.dumps(response)

            # Handle non-JSON-RPC format or missing jsonrpc field
            return json.dumps({
                "error": "Invalid JSON-RPC 2.0 message"
            })

        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {str(e)}")
            return json.dumps({"error": "Invalid JSON"})

        except Exception as e:
            logger.error(f"Error processing message: {str(e)}", exc_info=True)
            return json.dumps({
                "error": f"Server error: {str(e)}"
            })

    def run(self):
        """
        Run MCP server - read from stdin, write to stdout.
        Implements stdio transport for MCP protocol.
        """
        logger.info("Starting MCP server: banking-agent-orchestrator")
        logger.info("Listening for JSON-RPC 2.0 messages on stdin...")

        try:
            for line in sys.stdin:
                line = line.strip()
                if not line:
                    continue

                logger.debug(f"Processing line: {line}")

                # Process message and send response to stdout
                response = self.process_message(line)
                print(response)
                sys.stdout.flush()

        except KeyboardInterrupt:
            logger.info("Server interrupted by user")
        except Exception as e:
            logger.error(f"Server error: {str(e)}", exc_info=True)
            sys.exit(1)


def main():
    """Entry point for MCP server."""
    server = MCPServer()
    server.run()


if __name__ == "__main__":
    main()
