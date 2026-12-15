package net.crawlora.chewy;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Chewy endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 14;
    public static final List<String> OPERATION_IDS = List.of(
            "chewy-brands",
            "chewy-categories",
            "chewy-category",
            "chewy-facets",
            "chewy-gtin-lookup",
            "chewy-inventory",
            "chewy-item-attributes",
            "chewy-product",
            "chewy-product-questions",
            "chewy-product-reviews",
            "chewy-products",
            "chewy-search",
            "chewy-suggest",
            "chewy-variants"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("chewy-brands", new Operation("chewy-brands", "GET", "/chewy/brands", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-categories", new Operation("chewy-categories", "GET", "/chewy/categories", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", false, "string", List.of(), "csv")), Map.entry("depth", new Param("depth", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-category", new Operation("chewy-category", "GET", "/chewy/category", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "csv")), Map.entry("include_content", new Param("include_content", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-facets", new Operation("chewy-facets", "GET", "/chewy/facets", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-gtin-lookup", new Operation("chewy-gtin-lookup", "GET", "/chewy/gtin-lookup", Map.ofEntries(Map.entry("gtins", new Param("gtins", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-inventory", new Operation("chewy-inventory", "GET", "/chewy/inventory", Map.ofEntries(Map.entry("part_numbers", new Param("part_numbers", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-item-attributes", new Operation("chewy-item-attributes", "GET", "/chewy/item-attributes", Map.ofEntries(Map.entry("part_numbers", new Param("part_numbers", "query", true, "string", List.of(), "csv")), Map.entry("group", new Param("group", "query", false, "string", List.of("DEFINING", "STANDARD", "EXTENDED", "HIDDEN"), "csv"))), List.of("application/json")));
        operations.put("chewy-product", new Operation("chewy-product", "GET", "/chewy/product", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-product-questions", new Operation("chewy-product-questions", "GET", "/chewy/product-questions", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("answer_limit", new Param("answer_limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-product-reviews", new Operation("chewy-product-reviews", "GET", "/chewy/product-reviews", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("MOST_RELEVANT", "NEWEST", "OLDEST", "HIGHEST_RATING", "LOWEST_RATING", "PHOTOS"), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of("POSITIVE", "NEGATIVE"), "csv"))), List.of("application/json")));
        operations.put("chewy-products", new Operation("chewy-products", "GET", "/chewy/products", Map.ofEntries(Map.entry("part_numbers", new Param("part_numbers", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-search", new Operation("chewy-search", "GET", "/chewy/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-suggest", new Operation("chewy-suggest", "GET", "/chewy/suggest", Map.ofEntries(Map.entry("term", new Param("term", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("chewy-variants", new Operation("chewy-variants", "GET", "/chewy/variants", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Chewy operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object brands(Map<String, ?> params) { return request("chewy-brands", params); }
    public Object categories(Map<String, ?> params) { return request("chewy-categories", params); }
    public Object category(Map<String, ?> params) { return request("chewy-category", params); }
    public Object facets(Map<String, ?> params) { return request("chewy-facets", params); }
    public Object gtinLookup(Map<String, ?> params) { return request("chewy-gtin-lookup", params); }
    public Object inventory(Map<String, ?> params) { return request("chewy-inventory", params); }
    public Object itemAttributes(Map<String, ?> params) { return request("chewy-item-attributes", params); }
    public Object product(Map<String, ?> params) { return request("chewy-product", params); }
    public Object productQuestions(Map<String, ?> params) { return request("chewy-product-questions", params); }
    public Object productReviews(Map<String, ?> params) { return request("chewy-product-reviews", params); }
    public Object products(Map<String, ?> params) { return request("chewy-products", params); }
    public Object search(Map<String, ?> params) { return request("chewy-search", params); }
    public Object suggest(Map<String, ?> params) { return request("chewy-suggest", params); }
    public Object variants(Map<String, ?> params) { return request("chewy-variants", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
