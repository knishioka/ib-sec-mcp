"""Helpers for FastMCP public test APIs."""

from __future__ import annotations

import inspect
from typing import Any

from fastmcp import FastMCP


async def get_tool(mcp: FastMCP, name: str) -> Any:
    """Fetch a registered tool via FastMCP's public API."""
    tool = await mcp.get_tool(name)
    if tool is None:
        raise AssertionError(f"Expected tool {name!r} to be registered")
    return tool


async def call_tool_fn(mcp: FastMCP, name: str, **kwargs: Any) -> Any:
    """Call a registered tool function without depending on internal managers."""
    tool = await get_tool(mcp, name)
    result = tool.fn(**kwargs)
    if inspect.isawaitable(result):
        return await result
    return result


async def list_tool_names(mcp: FastMCP) -> set[str]:
    """List registered tool names."""
    return {tool.name for tool in await mcp.list_tools()}


async def list_resource_uris(mcp: FastMCP) -> set[str]:
    """List registered static resource URIs."""
    return {str(resource.uri) for resource in await mcp.list_resources()}


async def list_resource_template_uris(mcp: FastMCP) -> set[str]:
    """List registered resource template URIs."""
    return {template.uri_template for template in await mcp.list_resource_templates()}
