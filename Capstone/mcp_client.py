#!/usr/bin/env python3
"""
MCP Client: Test client for banking agent orchestrator MCP server.

Usage:
    # In one terminal, start the server:
    python3 mcp_server.py

    # In another terminal, run the client:
    python3 mcp_client.py

    # Or test specific tools:
    python3 mcp_client.py get_customer_alerts
    python3 mcp_client.py get_alert_stats --customer_id CUST001
"""

import json
import subprocess
import sys
import argparse
from typing import Any, Dict


class MCPClient:
    """Test client for MCP server."""

    def __init__(self):
        """Initialize MCP client."""
        self.server_process = None

    def send_request(self, method: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Send JSON-RPC 2.0 request to MCP server via stdin/stdout.

        Args:
            method: JSON-RPC method name
            params: Method parameters

        Returns:
            Parsed JSON response
        """
        if params is None:
            params = {}

        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }

        try:
            # Start server process if not running
            if self.server_process is None:
                self.server_process = subprocess.Popen(
                    ["python3", "mcp_server.py"],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1
                )

            # Send request
            request_json = json.dumps(request)
            self.server_process.stdin.write(request_json + "\n")
            self.server_process.stdin.flush()

            # Read response
            response_line = self.server_process.stdout.readline()
            response = json.loads(response_line)

            return response

        except Exception as e:
            return {"error": str(e)}

    def call_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """
        Call a tool on the MCP server.

        Args:
            tool_name: Name of the tool
            **kwargs: Tool arguments

        Returns:
            Tool result
        """
        response = self.send_request(
            "tools/call",
            {
                "name": tool_name,
                "arguments": kwargs
            }
        )
        return response.get("result", response)

    def list_tools(self) -> Dict[str, Any]:
        """List available tools."""
        response = self.send_request("tools/list")
        return response.get("result", response)

    def cleanup(self):
        """Clean up server process."""
        if self.server_process:
            self.server_process.terminate()
            self.server_process.wait(timeout=5)


def main():
    """CLI for testing MCP tools."""
    parser = argparse.ArgumentParser(
        description="Test client for banking agent orchestrator MCP server"
    )
    parser.add_argument(
        "tool",
        nargs="?",
        default="list",
        help="Tool name or 'list' to show all tools"
    )
    parser.add_argument(
        "--customer_id",
        help="Customer ID (for relevant tools)"
    )

    args = parser.parse_args()
    client = MCPClient()

    try:
        if args.tool == "list":
            print("Available tools:")
            print("=" * 80)
            tools = client.list_tools()
            for tool in tools.get("tools", []):
                print(f"\n📋 {tool['name']}")
                print(f"   Description: {tool['description']}")
                print(f"   Schema: {json.dumps(tool['inputSchema'], indent=6)}")

        elif args.tool == "get_customer_alerts":
            print(f"Calling: get_customer_alerts")
            if args.customer_id:
                print(f"Parameters: customer_id={args.customer_id}")
            result = client.call_tool("get_customer_alerts", customer_id=args.customer_id or "")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        elif args.tool == "get_alert_stats":
            print(f"Calling: get_alert_stats")
            if args.customer_id:
                print(f"Parameters: customer_id={args.customer_id}")
            result = client.call_tool("get_alert_stats", customer_id=args.customer_id or "")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        elif args.tool == "get_customer_list":
            print(f"Calling: get_customer_list")
            result = client.call_tool("get_customer_list")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        elif args.tool == "get_alert_rules":
            print(f"Calling: get_alert_rules")
            result = client.call_tool("get_alert_rules")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        elif args.tool == "get_system_status":
            print(f"Calling: get_system_status")
            result = client.call_tool("get_system_status")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        elif args.tool == "get_metrics":
            print(f"Calling: get_metrics")
            result = client.call_tool("get_metrics")
            print("\nResult:")
            print(json.dumps(result, indent=2))

        else:
            print(f"Unknown tool: {args.tool}")
            print("Use 'python3 mcp_client.py list' to see available tools")
            sys.exit(1)

    finally:
        client.cleanup()


if __name__ == "__main__":
    main()
