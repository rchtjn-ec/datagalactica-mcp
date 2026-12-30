# Data Galactica MCP

Official hosted [Model Context Protocol](https://modelcontextprotocol.io/) server.

- MCP URL: `https://api.datagalactica.com/mcp`
- Transport: Streamable HTTP
- Auth: OAuth, Bearer key, or in-MCP register_account. Rs 50 free, then Rs 0.40 a call.
- Docs: https://datagalactica.com/mcp-server
- Guide: https://datagalactica.com/llms.txt
- OpenAPI / API: https://datagalactica.com/api
- Live version: 3.3.0

## Connect

```json
{
  "mcpServers": {
    "datagalactica": {
      "url": "https://api.datagalactica.com/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http datagalactica https://api.datagalactica.com/mcp
```

## What it does

MCP for 2,36,18,689 organisations and 8,64,03,175 people with permanent Galactica IDs. Meta built 22 December 2026. KYB, search and enrichment. 37 tools, v3.3.0.

This repository is a listing and starter wrapper. The server itself runs at the URL above.

## Registry

Official MCP Registry name: `com.datagalactica/mcp`
