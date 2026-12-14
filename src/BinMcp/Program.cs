using BinMcp;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

const string serverName = "icelandic-morphology";

if (args is ["--stdio", ..])
{
    var builder = Host.CreateApplicationBuilder(args[1..]);
    builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);
    builder.Services.AddSingleton<MorphologyWorker>();
    builder.Services.AddMcpServer(options => options.ServerInfo = new Implementation { Name = serverName, Version = "1.0.0" })
        .WithStdioServerTransport()
        .WithTools<MorphologyTools>();
    await builder.Build().RunAsync();
}
else
{
    var builder = WebApplication.CreateBuilder(args);
    builder.Services.AddSingleton<MorphologyWorker>();
    builder.Services.AddMcpServer(options => options.ServerInfo = new Implementation { Name = serverName, Version = "1.0.0" })
        .WithHttpTransport()
        .WithTools<MorphologyTools>();
    var app = builder.Build();
    app.MapMcp("/mcp");
    await app.RunAsync();
}
