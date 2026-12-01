require "json"
require "net/http"

uri = URI("https://api.specstream.ai/v1/web-search")
uri.query = URI.encode_www_form(q: "open source vector databases", num: 10, speed: "fast")

request = Net::HTTP::Get.new(uri)
request["Authorization"] = "Bearer " + ENV.fetch("SPECSTREAM_API_KEY")
response = Net::HTTP.start(uri.host, uri.port, use_ssl: true) { |http| http.request(request) }

JSON.parse(response.body).dig("data", "sources").each do |source|
  puts [source["title"], source["url"], source["snippet"]].join(" ")
end
