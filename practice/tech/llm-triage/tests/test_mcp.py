"""The MCP server, through a real MCP client connected in memory: the same protocol messages
as stdio or HTTP, without starting a process."""

from __future__ import annotations

import asyncio
import json

import pytest
from mcp import Client, MCPError

from triage import mcp_server


def with_client(built, use):
    async def go():
        async with Client(mcp_server.build(built)) as client:
            return await use(client)

    return asyncio.run(go())


def test_tools_are_listed_as_read_only(built):
    tools = with_client(built, lambda c: c.list_tools()).tools
    assert {t.name for t in tools} == {"get_alert", "account_profile", "account_timeline",
                                       "ip_activity", "search_runbooks"}
    for tool in tools:
        assert tool.annotations.read_only_hint is True
        assert tool.annotations.open_world_hint is False
        assert tool.input_schema["type"] == "object"


def test_a_tool_call(built):
    result = with_client(built, lambda c: c.call_tool(
        "search_runbooks", {"query": "credential stuffing", "k": 2}))
    assert not result.is_error
    found = json.loads(result.content[0].text)
    assert len(found["results"]) == 2
    assert found["results"][0]["chunk_id"].startswith("credential-stuffing#")


def test_an_expected_error_is_a_tool_error_not_a_crash(built):
    result = with_client(built, lambda c: c.call_tool("get_alert",
                                                      {"alert_id": "alr_0000000000"}))
    assert result.is_error
    assert "No alert alr_0000000000" in result.content[0].text


def test_runbooks_are_resources(built):
    async def use(c):
        templates = await c.list_resource_templates()
        text = await c.read_resource("runbook://credential-stuffing")
        return templates, text

    templates, text = with_client(built, use)
    assert [t.uri_template for t in templates.resource_templates] == ["runbook://{name}"]
    assert text.contents[0].text.startswith("# Credential stuffing")


def test_a_resource_name_cannot_escape_the_folder(built):
    async def use(c):
        with pytest.raises(MCPError) as caught:  # inside the session, before it closes
            await c.read_resource("runbook://..%2F..%2Fpyproject")
        return caught.value

    assert "Unknown resource" in str(with_client(built, use))


def test_the_triage_prompt(built):
    prompt = with_client(built, lambda c: c.get_prompt("triage_alert",
                                                       {"alert_id": "alr_0123456789"}))
    assert "alr_0123456789" in prompt.messages[0].content.text
