"""Starter helper for the hosted Data Galactica MCP server."""

MCP_URL = "https://api.datagalactica.com/mcp"
DOCS = "https://datagalactica.com/mcp-server"


def main() -> None:
    print("Data Galactica is a hosted MCP server.")
    print("Add this URL in Claude, ChatGPT, Cursor or any Streamable HTTP client:")
    print(MCP_URL)
    print("Docs:", DOCS)


if __name__ == "__main__":
    main()
