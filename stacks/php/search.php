<?php
$params = http_build_query([
    "q" => "open source vector databases",
    "num" => 10,
    "speed" => "fast",
]);
$context = stream_context_create(["http" => [
    "header" => "Authorization: Bearer " . getenv("SPECSTREAM_API_KEY"),
]]);

$body = json_decode(file_get_contents("https://api.specstream.ai/v1/web-search?" . $params, false, $context), true);
foreach ($body["data"]["sources"] as $source) {
    echo $source["title"], " ", $source["url"], " ", $source["snippet"], PHP_EOL;
}
