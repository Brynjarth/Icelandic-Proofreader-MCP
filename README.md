# Icelandic Proofreader for Claude

Helps Claude write and proofread careful Icelandic. It has two parts, and you can set up both in Claude's settings without any coding:

- **The islenskt-malfar skill** teaches Claude Icelandic spelling, inflection, punctuation and style rules, and how to proofread a text and explain each correction.
- **The BÍN connector** lets Claude look words up in BÍN, the Database of Modern Icelandic Inflection, so it checks inflections against the database instead of guessing.

The skill works on its own, but it is more reliable with the connector turned on.

## Use it in Claude (no coding needed)

These steps are for claude.ai in a browser and the Claude desktop app. On Free, Pro, Max and Ultra plans you can do everything yourself. On Team and Enterprise plans, some steps need an organization owner, as noted below.

### 1. Turn on code execution

Skills need it. In Claude, open **Settings → Capabilities** and turn on **Code execution and file creation**. In newer versions of Claude this setting is called **Create and edit files**.

- **Team:** this is already on.
- **Enterprise:** an owner must first go to **Organization settings → Plugins & skills**, open the **Policy** tab and turn on both **Code execution and file creation** and **Skills**.

### 2. Add the skill

1. Download **[islenskt-malfar.zip](https://github.com/Brynjarth/Icelandic-Proofreader-MCP/releases/latest/download/islenskt-malfar.zip)**. Do not unzip it: Claude needs the ZIP file as it is.
2. In Claude, open **Customize → Skills**, click **+**, then **+ Create skill**, then **Upload a skill**.
   If your sidebar shows **Plugins** instead of **Customize**, click **Plugins**, then **Add**, then **Upload plugin**.
3. Choose the `islenskt-malfar.zip` file you downloaded.
4. Check that the switch next to **islenskt-malfar** in **Customize → Skills** is on.

### 3. Connect to BÍN

1. In Claude, open **Customize → Connectors**.
2. Click **+ Add**, then **Add custom connector**.
3. Enter this address exactly, then click **Continue**:

   ```
   https://mcp.kaldbak.is/mcp
   ```

4. Give it a name you will recognise, such as **BÍN**. Under **Sign-in method**, choose **No sign-in**. Click **Add**.

- **Free:** you can have one custom connector.
- **Team and Enterprise:** an owner adds the connector once for everyone under **Organization settings → Connectors** (**Add → Custom → Web**, then the same address). Each member then opens **Customize → Connectors**, finds it and clicks **Connect**.

### 4. Try it

Start a new chat. Click **+** at the bottom left, open **Connectors** and check that **BÍN** is switched on. Then write to Claude in Icelandic, for example:

> Lestu yfir þennan texta og útskýrðu leiðréttingarnar: Mér langar að kynna markaðs áætlunina fyrir stjórninni í Júní.

Claude should return a table of corrections with the rule behind each one, and look up words in BÍN when it is unsure of an inflection.

### Updating the skill

When a new version is released, download the ZIP again from the link above. In **Customize → Skills**, click **islenskt-malfar**, turn off its switch, click **…** and choose **Delete**. Then upload the new file as in step 2.

### Help from Claude

- [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [Custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)

## What the connector does

The connector is an MCP server with three read-only tools. It is backed by Miðeind's `islenska` (BinPackage) and the BÍN dictionary from the Árni Magnússon Institute for Icelandic Studies.

| Tool | Purpose |
| --- | --- |
| `lookup_word` | Look up an inflected form and its possible grammatical readings. |
| `get_lemma` | Find possible dictionary forms and word classes. |
| `get_variant` | Find forms with the requested BÍN grammatical tags. |

## For developers

The rest of this page covers building and hosting the server yourself. The .NET 10 host runs lookups locally with a bundled Windows x64 Python runtime, and the published build includes the dictionary, Python and .NET. The skill's source is in [`skills/islenskt-malfar`](skills/islenskt-malfar). A GitHub Actions workflow publishes it as `islenskt-malfar.zip` on a new release whenever it changes on `main`.

### Set up the runtime

The Python runtime and BÍN data are not stored in git. Run this once after cloning to download them into `bin-mcp\python` and `bin-mcp\libs`. The script checks every download against a pinned SHA-256 hash and needs no Python installation.

```powershell
.\scripts\setup-runtime.ps1
```

### Publish for Windows x64

Run from this directory with a .NET 10 or newer SDK.

```powershell
dotnet publish src/BinMcp/BinMcp.csproj -c Release -r win-x64 --self-contained -p:RestoreSources=https://api.nuget.org/v3/index.json
```

Keep the entire `src/BinMcp/bin/Release/net10.0/win-x64/publish` directory together when moving the server.

### Connect Claude Desktop locally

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

### Connect ChatGPT and Claude over HTTP

For Windows Server with IIS, use the [dedicated IIS project and deployment guide](src/BinMcp.Iis/README.md).

Run the published executable in HTTP mode to listen locally.

```powershell
.\src\BinMcp\bin\Release\net10.0\win-x64\publish\BinMcp.exe --urls http://127.0.0.1:5000
```

The Streamable HTTP endpoint is at `/mcp`. To share it with both hosted clients, serve that endpoint through an HTTPS reverse proxy and provide its HTTPS URL to each client. Configure access control at the proxy if the endpoint is private. The host itself serves read-only tools without authentication.

- In Claude, add the HTTPS URL as a [custom connector](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).
- In an eligible ChatGPT web workspace, use **Plugins → Add custom MCP server** and enter the HTTPS URL. To keep the service on a private network, use OpenAI's Secure MCP Tunnel with the local HTTP endpoint. [ChatGPT setup](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) · [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)

Try asking the client to use `get_lemma` on *rekstri*, which returns *rekstur*, or `get_variant` on *hestur* with word class `kk` and tags `ÞGF`, `FT`, and `nogr` to find *hestum*.
