using BinMcp;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddSingleton<MorphologyWorker>();
builder.Services.AddMcpServer(options =>
    {
        options.ServerInfo = new Implementation { Name = "icelandic-morphology", Version = "1.0.0" };
    })
    .WithHttpTransport()
    .WithTools<MorphologyTools>();

var app = builder.Build();
app.MapMcp("/mcp");
await app.RunAsync();
