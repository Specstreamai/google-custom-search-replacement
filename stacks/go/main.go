package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/url"
	"os"
)

func main() {
	q := url.Values{}
	q.Set("q", "open source vector databases")
	q.Set("num", "10")
	q.Set("speed", "fast")

	req, err := http.NewRequest("GET", "https://api.specstream.ai/v1/web-search?"+q.Encode(), nil)
	if err != nil {
		panic(err)
	}
	req.Header.Set("Authorization", "Bearer "+os.Getenv("SPECSTREAM_API_KEY"))

	res, err := http.DefaultClient.Do(req)
	if err != nil {
		panic(err)
	}
	defer res.Body.Close()

	var body struct {
		Data struct {
			Sources []struct{ Title, URL, Snippet string } `json:"sources"`
		} `json:"data"`
	}
	if err := json.NewDecoder(res.Body).Decode(&body); err != nil {
		panic(err)
	}
	for _, source := range body.Data.Sources {
		fmt.Println(source.Title, source.URL, source.Snippet)
	}
}
