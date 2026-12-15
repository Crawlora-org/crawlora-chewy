<?php

declare(strict_types=1);

namespace Crawlora\Chewy;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'chewy';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 14;
    public const OPERATION_IDS = ["chewy-brands", "chewy-categories", "chewy-category", "chewy-facets", "chewy-gtin-lookup", "chewy-inventory", "chewy-item-attributes", "chewy-product", "chewy-product-questions", "chewy-product-reviews", "chewy-products", "chewy-search", "chewy-suggest", "chewy-variants"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"chewy-brands": {"bodyParam": null, "bodyRequired": false, "id": "chewy-brands", "method": "GET", "params": [{"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Brands per page, 1 to 500 (default 100).", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Return only the brand with this exact name, case-insensitive. Exact match, not a search.", "in": "query", "name": "name", "type": "string", "x-example": "ACANA"}], "path": "/chewy/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "name", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-categories": {"bodyParam": null, "bodyRequired": false, "id": "chewy-categories", "method": "GET", "params": [{"description": "Chewy category group id to expand, e.g. 332 for Dog Food. Omit for the full top-level department tree.", "in": "query", "name": "group_id", "type": "string", "x-example": "332"}, {"description": "How many levels of subcategories to expand, 1 to 3 (default 2)", "in": "query", "name": "depth", "type": "integer", "x-example": 2}], "path": "/chewy/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "type": "string"}, {"in": "query", "name": "depth", "type": "integer"}], "security": ["ApiKeyAuth"]}, "chewy-category": {"bodyParam": null, "bodyRequired": false, "id": "chewy-category", "method": "GET", "params": [{"description": "Chewy's numeric category id, e.g. \\", "in": "query", "name": "group_id", "required": true, "type": "string", "x-example": "294"}, {"description": "Page number, 36 products per page (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Sort order. One of byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount. Defaults to Chewy's own relevance ordering when omitted.", "enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string", "x-example": "byRating"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}, {"description": "Also return the category's curated editorial content -- Chewy's own FAQ question/answer pairs, the rich category description, and the SEO page title/meta description. Costs no extra upstream call. Omitted entirely when false (the default).", "in": "query", "name": "include_content", "type": "boolean", "x-example": true}], "path": "/chewy/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}, {"in": "query", "name": "include_content", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "chewy-facets": {"bodyParam": null, "bodyRequired": false, "id": "chewy-facets", "method": "GET", "params": [{"description": "Chewy's numeric category id, e.g. \\", "in": "query", "name": "group_id", "type": "string", "x-example": "294"}, {"description": "Free-text search keywords to return refinement options for, e.g. \\", "in": "query", "name": "q", "type": "string", "x-example": "salmon dog food"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}], "path": "/chewy/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "chewy-gtin-lookup": {"bodyParam": null, "bodyRequired": false, "id": "chewy-gtin-lookup", "method": "GET", "params": [{"description": "Comma-separated GTIN/UPC barcodes, up to 20", "in": "query", "name": "gtins", "required": true, "type": "string", "x-example": "192268541316"}], "path": "/chewy/gtin-lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "gtins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-inventory": {"bodyParam": null, "bodyRequired": false, "id": "chewy-inventory", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20 per request, e.g. \\", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "101143,52448"}], "path": "/chewy/inventory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-item-attributes": {"bodyParam": null, "bodyRequired": false, "id": "chewy-item-attributes", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20 per request, e.g. \\", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "52448,101143"}, {"description": "Return only attributes in one group. One of DEFINING, STANDARD, EXTENDED, HIDDEN. Omit for every group.", "enum": ["DEFINING", "STANDARD", "EXTENDED", "HIDDEN"], "in": "query", "name": "group", "type": "string", "x-example": "STANDARD"}], "path": "/chewy/item-attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}, {"enum": ["DEFINING", "STANDARD", "EXTENDED", "HIDDEN"], "in": "query", "name": "group", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-product": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product", "method": "GET", "params": [{"description": "Numeric id from a chewy.com PDP URL", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "185468"}], "path": "/chewy/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-product-questions": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product-questions", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "767806"}, {"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Questions per page, 1 to 50 (default 20).", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Answers to return per question, 1 to 20 (default 10). Each question also reports answers_total.", "in": "query", "name": "answer_limit", "type": "integer", "x-example": 10}], "path": "/chewy/product-questions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "answer_limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "chewy-product-reviews": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product-reviews", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "767806"}, {"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, 1 to 50 (default 20).", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Sort order. One of MOST_RELEVANT, NEWEST, OLDEST, HIGHEST_RATING, LOWEST_RATING, PHOTOS. Defaults to Chewy's own ordering when omitted.", "enum": ["MOST_RELEVANT", "NEWEST", "OLDEST", "HIGHEST_RATING", "LOWEST_RATING", "PHOTOS"], "in": "query", "name": "sort", "type": "string", "x-example": "NEWEST"}, {"description": "Restrict to POSITIVE (4-5 star) or NEGATIVE (1-3 star) reviews. Omit for all.", "enum": ["POSITIVE", "NEGATIVE"], "in": "query", "name": "filter", "type": "string", "x-example": "POSITIVE"}], "path": "/chewy/product-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_RELEVANT", "NEWEST", "OLDEST", "HIGHEST_RATING", "LOWEST_RATING", "PHOTOS"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["POSITIVE", "NEGATIVE"], "in": "query", "name": "filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-products": {"bodyParam": null, "bodyRequired": false, "id": "chewy-products", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "52448,767758"}], "path": "/chewy/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-search": {"bodyParam": null, "bodyRequired": false, "id": "chewy-search", "method": "GET", "params": [{"description": "Free-text search keywords", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "salmon dog food"}, {"description": "Page number, 36 products per page (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Sort order. One of byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount. Defaults to Chewy's own relevance ordering when omitted.", "enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string", "x-example": "byRating"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}], "path": "/chewy/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "chewy-suggest": {"bodyParam": null, "bodyRequired": false, "id": "chewy-suggest", "method": "GET", "params": [{"description": "Partial search text, e.g. \\", "in": "query", "name": "term", "type": "string", "x-example": "salmon dog"}], "path": "/chewy/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-variants": {"bodyParam": null, "bodyRequired": false, "id": "chewy-variants", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "185468"}], "path": "/chewy/variants", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-chewy-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-brands", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-category", $params, $responseType);
    }
    public function facets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-facets", $params, $responseType);
    }
    public function gtin_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-gtin-lookup", $params, $responseType);
    }
    public function inventory(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-inventory", $params, $responseType);
    }
    public function item_attributes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-item-attributes", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-product", $params, $responseType);
    }
    public function product_questions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-product-questions", $params, $responseType);
    }
    public function product_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-product-reviews", $params, $responseType);
    }
    public function products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-products", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-search", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-suggest", $params, $responseType);
    }
    public function variants(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chewy-variants", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
