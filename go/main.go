// Go drop-in client for SpecStream /customsearch/v1 (including strict pagemap JSON decoding)
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/url"
	"os"
	"time"
)

type SearchResponse struct {
	Kind              string `json:"kind"`
	SearchInformation struct {
		TotalResults string `json:"totalResults"`
	} `json:"searchInformation"`
	Items []struct {
		Title       string                 `json:"title"`
		Link        string                 `json:"link"`
		DisplayLink string                 `json:"displayLink"`
		Snippet     string                 `json:"snippet"`
		PageMap     map[string]interface{} `json:"pagemap"`
	} `json:"items"`
}

func main() {
	apiKey := os.Getenv("SPECSTREAM_API_KEY")
	if apiKey == "" {
		fmt.Fprintln(os.Stderr, "Set SPECSTREAM_API_KEY")
		os.Exit(1)
	}
	u, _ := url.Parse("https://api.specstream.ai/customsearch/v1")
	q := u.Query()
	q.Set("q", "Go 1.24 release notes")
	q.Set("num", "5")
	u.RawQuery = q.Encode()

	req, _ := http.NewRequest(http.MethodGet, u.String(), nil)
	req.Header.Set("X-Goog-Api-Key", apiKey)

	client := &http.Client{Timeout: 15 * time.Second}
	resp, err := client.Do(req)
	if err != nil {
		panic(err)
	}
	defer resp.Body.Close()

	var out SearchResponse
	if err := json.NewDecoder(resp.Body).Decode(&out); err != nil {
		panic(err)
	}
	fmt.Printf("kind=%s totalResults=%s items=%d\n", out.Kind, out.SearchInformation.TotalResults, len(out.Items))
	for _, it := range out.Items {
		fmt.Printf("- %s (%s)\n", it.Title, it.Link)
	}
}
