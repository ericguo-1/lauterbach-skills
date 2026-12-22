<!-- @Copyright: (C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see the skill's LICENSE.txt -->
# t32mcp: Agent Configuration

`--execution-policy` is required: `unrestricted`, `scripts` or `strict` (see `lauterbach-t32mcp-execution-policy`). `strict` also needs `--skills <skills directory>` and `--port <port>`.

Claude Code:

```
claude mcp add-json t32mcp '{"type":"stdio","command":"/path/to/t32mcp","args":["--execution-policy","scripts"]}'
```

OpenCode (`opencode.json`):

```json
{ "mcp": { "t32mcp": { "type": "local", "command": ["C:/path/t32mcp.exe", "--execution-policy", "scripts"] } } }
```

Mistral Vibe Code CLI:

```toml
[[mcp_servers]]
name = "t32mcp"
transport = "stdio"
command = "/path-to-your-executable/t32mcp"
args = ["--execution-policy", "scripts"]
```

http (`t32mcp --execution-policy scripts --http 8765`, token in `T32MCP_TOKEN`), Claude Code:

```
claude mcp add --transport http t32mcp http://127.0.0.1:8765/mcp --header "Authorization: Bearer <token>"
```

Other clients: URL `http://127.0.0.1:<port>/mcp` plus the header `Authorization: Bearer <token>`.
Keep the token out of shared project files (e.g. `.mcp.json` in git): use the client's environment variable expansion or user-level config.
