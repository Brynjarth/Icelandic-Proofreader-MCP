using System.Diagnostics;
using System.Text;
using System.Text.Json;
using ModelContextProtocol;
using ModelContextProtocol.Protocol;

namespace BinMcp;

public sealed class MorphologyWorker(ILogger<MorphologyWorker> logger)
{
    public async Task<CallToolResult> CallAsync(string tool, object arguments, CancellationToken cancellationToken)
    {
        using var timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
        timeout.CancelAfter(TimeSpan.FromSeconds(15));
        timeout.Token.ThrowIfCancellationRequested();

        var startInfo = new ProcessStartInfo(Path.Combine(AppContext.BaseDirectory, "runtime", "python", "python.exe"))
        {
            UseShellExecute = false,
            CreateNoWindow = true,
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            StandardInputEncoding = new UTF8Encoding(encoderShouldEmitUTF8Identifier: false),
            StandardOutputEncoding = Encoding.UTF8,
            StandardErrorEncoding = Encoding.UTF8
        };
        foreach (var argument in new[] { "-B", "-X", "utf8", "-m", "icelandic_mcp.worker" })
        {
            startInfo.ArgumentList.Add(argument);
        }

        using var process = Process.Start(startInfo) ?? throw new InvalidOperationException("Could not start the BÍN worker.");
        var stdout = process.StandardOutput.ReadToEndAsync();
        var stderr = process.StandardError.ReadToEndAsync();
        try
        {
            var request = JsonSerializer.Serialize(new { tool, arguments });
            await process.StandardInput.WriteAsync(request.AsMemory(), timeout.Token);
            process.StandardInput.Close();
            await process.WaitForExitAsync(timeout.Token);
        }
        catch (OperationCanceledException) when (!cancellationToken.IsCancellationRequested)
        {
            throw new McpException("The BÍN lookup timed out.");
        }
        finally
        {
            if (!process.HasExited)
            {
                process.Kill();
            }

            await Task.WhenAll(stdout, stderr);
        }

        if (process.ExitCode != 0)
        {
            logger.LogError("The BÍN worker exited with code {ExitCode}. {Error}", process.ExitCode, await stderr);
            throw new McpException("The BÍN lookup failed.");
        }

        using var response = JsonDocument.Parse(await stdout);
        if (response.RootElement.TryGetProperty("error", out var error))
        {
            return new CallToolResult
            {
                IsError = true,
                Content = [new TextContentBlock { Text = error.GetString() ?? "Invalid BÍN lookup arguments." }]
            };
        }

        var result = response.RootElement.GetProperty("result");
        return new CallToolResult
        {
            StructuredContent = result.Clone(),
            Content = [new TextContentBlock { Text = result.GetRawText() }]
        };
    }
}
