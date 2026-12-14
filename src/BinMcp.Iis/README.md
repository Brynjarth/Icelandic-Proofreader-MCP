# BÍN MCP for IIS

This ASP.NET Core .NET 10 Minimal API exposes the three read-only BÍN tools at `/mcp` over Streamable HTTP. The publish output contains the Windows x64 Python runtime, `islenska`, and the BÍN dictionary. The IIS server supplies .NET through the ASP.NET Core Hosting Bundle.

## Publish

Run from the repository root with the .NET 10 SDK or newer. On a fresh clone, run `.\scripts\setup-runtime.ps1` first to download the Python runtime and BÍN data.

To update a server that is already set up, run `.\scripts\deploy-iis.ps1` from an elevated PowerShell. It publishes, takes the site offline with `app_offline.htm` while copying, and brings it back. The default target is `C:\inetpub\webs\mcp`; pass `-Target` to change it.

To publish by hand:

```powershell
dotnet publish .\src\BinMcp.Iis\BinMcp.Iis.csproj -c Release -p:RestoreSources=https://api.nuget.org/v3/index.json
```

Deploy the contents of `src\BinMcp.Iis\bin\Release\net10.0\win-x64\publish` together. The SDK generates `web.config` for in-process IIS hosting. The application reads the bundled Python and BÍN files from its own publish directory.

## Set up IIS

1. Install IIS, then install the **.NET 10 ASP.NET Core Hosting Bundle** on the Windows Server. [Microsoft Hosting Bundle guide](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/hosting-bundle?view=aspnetcore-10.0)
2. Point an IIS website at the publish directory. Give it a dedicated application pool with **.NET CLR version** set to **No Managed Code** and **Enable 32-Bit Applications** set to **False**.
3. Give the application pool identity **Read & Execute** access to the publish directory and its contents. Configure an HTTPS site binding with a certificate trusted by the clients. [Microsoft IIS deployment guide](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/?view=aspnetcore-10.0)
4. Add `https://your-host/mcp` as a custom connector in Claude and as a custom MCP server in ChatGPT web. Enable IIS Anonymous Authentication when exposing the public BÍN tools without sign-in. [Claude connector setup](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) · [ChatGPT custom MCP setup](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

After connecting, ask the client to use `get_lemma` on *rekstri*. The result should include *rekstur*.
