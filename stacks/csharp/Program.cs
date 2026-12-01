using System.Net.Http.Headers;
using System.Text.Json;

var q = Uri.EscapeDataString("open source vector databases");

using var http = new HttpClient();
http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue(
    "Bearer", Environment.GetEnvironmentVariable("SPECSTREAM_API_KEY"));
var json = await http.GetStringAsync(
    "https://api.specstream.ai/v1/web-search?q=" + q + "&num=10&speed=fast");

using var doc = JsonDocument.Parse(json);
foreach (var source in doc.RootElement.GetProperty("data").GetProperty("sources").EnumerateArray())
{
    Console.WriteLine(source.GetProperty("title").GetString() + " " + source.GetProperty("url").GetString());
}
