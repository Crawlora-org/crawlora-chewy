# Crawlora Chewy API client for Java

The official Java client for Crawlora's hosted Chewy API. It exposes 14 endpoints covering pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-chewy</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-console) to get an API key.

```java
import net.crawlora.chewy.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "dog food")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Chewy API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/chewy/brands` | `chewy-brands` | List Chewy's brand directory |
| `GET` | `/chewy/categories` | `chewy-categories` | Browse Chewy's category taxonomy tree |
| `GET` | `/chewy/category` | `chewy-category` | Browse a Chewy category listing |
| `GET` | `/chewy/facets` | `chewy-facets` | List a Chewy category or search's refinement options |
| `GET` | `/chewy/gtin-lookup` | `chewy-gtin-lookup` | Resolve Chewy GTIN/UPC barcodes to part numbers |
| `GET` | `/chewy/inventory` | `chewy-inventory` | Look up live warehouse inventory for a batch of Chewy products |
| `GET` | `/chewy/item-attributes` | `chewy-item-attributes` | Look up a batch of Chewy products' structured attributes and handling flags |
| `GET` | `/chewy/product` | `chewy-product` | Get a Chewy product's detail |
| `GET` | `/chewy/product-questions` | `chewy-product-questions` | List a Chewy product's customer questions and answers, paginated |
| `GET` | `/chewy/product-reviews` | `chewy-product-reviews` | List a Chewy product's customer reviews, paginated |
| `GET` | `/chewy/products` | `chewy-products` | Get a batch of Chewy products' lightweight summaries |
| `GET` | `/chewy/search` | `chewy-search` | Search Chewy by keyword |
| `GET` | `/chewy/suggest` | `chewy-suggest` | Chewy search-box typeahead suggestions |
| `GET` | `/chewy/variants` | `chewy-variants` | List every size/flavor variant of a Chewy product |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-chewy)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-java-api-docs)
