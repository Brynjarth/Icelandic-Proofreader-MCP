# BÍN MCP server

The .NET 10 host exposes three read-only Icelandic morphology tools backed by Miðeind's `islenska` (BinPackage) and the bundled BÍN dictionary from the Árni Magnússon Institute for Icelandic Studies. Lookup and inflection run locally with the bundled Windows x64 Python runtime. The published build includes the dictionary, Python, and .NET.

| Tool | Purpose |
| --- | --- |
| `lookup_word` | Look up an inflected form and its possible grammatical readings. |
| `get_lemma` | Find possible dictionary forms and word classes. |
| `get_variant` | Find forms with the requested BÍN grammatical tags. |

## Set up the runtime

The Python runtime and BÍN data are not stored in git. Run this once after cloning to download them into `bin-mcp\python` and `bin-mcp\libs`. The script checks every download against a pinned SHA-256 hash and needs no Python installation.

```powershell
.\scripts\setup-runtime.ps1
```

## Publish for Windows x64

Run from this directory with a .NET 10 or newer SDK.

```powershell
dotnet publish src/BinMcp/BinMcp.csproj -c Release -r win-x64 --self-contained -p:RestoreSources=https://api.nuget.org/v3/index.json
```

Keep the entire `src/BinMcp/bin/Release/net10.0/win-x64/publish` directory together when moving the server.

## Connect Claude Desktop locally

Add this entry under `mcpServers` in your existing Claude Desktop config. Substitute the absolute path to the published executable, escaping backslashes in JSON. Restart Claude Desktop after saving.

```json
{
  "mcpServers": {
    "icelandic-morphology": {
      "command": "C:\\path\\to\\publish\\BinMcp.exe",
      "args": ["--stdio"]
    }
  }
}
```

## Connect ChatGPT and Claude over HTTP

For Windows Server with IIS, use the [dedicated IIS project and deployment guide](src/BinMcp.Iis/README.md).

Run the published executable in HTTP mode to listen locally.

```powershell
.\src\BinMcp\bin\Release\net10.0\win-x64\publish\BinMcp.exe --urls http://127.0.0.1:5000
```

The Streamable HTTP endpoint is at `/mcp`. To share it with both hosted clients, serve that endpoint through an HTTPS reverse proxy and provide its HTTPS URL to each client. Configure access control at the proxy if the endpoint is private. The host itself serves read-only tools without authentication.

- In Claude, add the HTTPS URL as a [custom connector](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).
- In an eligible ChatGPT web workspace, use **Plugins → Add custom MCP server** and enter the HTTPS URL. To keep the service on a private network, use OpenAI's Secure MCP Tunnel with the local HTTP endpoint. [ChatGPT setup](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) · [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)

Try asking the client to use `get_lemma` on *rekstri*, which returns *rekstur*, or `get_variant` on *hestur* with word class `kk` and tags `ÞGF`, `FT`, and `nogr` to find *hestum*.
