import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;

public class Search {
    public static void main(String[] args) throws Exception {
        String q = URLEncoder.encode("open source vector databases", StandardCharsets.UTF_8);
        URI uri = URI.create("https://api.specstream.ai/v1/web-search"
                + "?q=" + q + "&num=10&speed=fast");

        HttpRequest request = HttpRequest.newBuilder(uri)
                .header("Authorization", "Bearer " + System.getenv("SPECSTREAM_API_KEY"))
                .GET()
                .build();
        HttpResponse<String> response =
                HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.ofString());

        JsonNode sources = new ObjectMapper().readTree(response.body()).path("data").path("sources");
        for (JsonNode source : sources) {
            System.out.println(source.path("title").asText() + " " + source.path("url").asText());
        }
    }
}
