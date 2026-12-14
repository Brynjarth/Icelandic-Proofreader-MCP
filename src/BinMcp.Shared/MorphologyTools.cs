using System.ComponentModel;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

namespace BinMcp;

[McpServerToolType]
public sealed class MorphologyTools
{
    [McpServerTool(Name = "lookup_word", ReadOnly = true)]
    [Description("Look up an Icelandic word form in BÍN and return its possible lemmas, word classes, and inflection tags.")]
    public static Task<CallToolResult> LookupWord(
        MorphologyWorker worker,
        [Description("The Icelandic word form, for example rekstri.")] string word,
        CancellationToken cancellationToken,
        [Description("Also check lowercase forms for a word at the start of a sentence.")] bool at_sentence_start = false)
        => worker.CallAsync("lookup_word", new { word, at_sentence_start }, cancellationToken);

    [McpServerTool(Name = "get_lemma", ReadOnly = true)]
    [Description("Find all possible lemmas and word classes for an inflected Icelandic word.")]
    public static Task<CallToolResult> GetLemma(
        MorphologyWorker worker,
        [Description("The Icelandic word form, for example hestana.")] string word,
        CancellationToken cancellationToken)
        => worker.CallAsync("get_lemma", new { word }, cancellationToken);

    [McpServerTool(Name = "get_variant", ReadOnly = true)]
    [Description("Find inflected forms of an Icelandic word that match the requested BÍN grammatical tags.")]
    public static Task<CallToolResult> GetVariant(
        MorphologyWorker worker,
        [Description("The Icelandic word, for example hestur.")] string word,
        [Description("BÍN word class, for example kk, kvk, hk, no, so, or lo.")] string word_class,
        [Description("BÍN grammatical tags, for example ÞGF and FT for dative plural, or nogr for indefinite.")] string[] target_form,
        CancellationToken cancellationToken)
        => worker.CallAsync("get_variant", new { word, word_class, target_form }, cancellationToken);
}
