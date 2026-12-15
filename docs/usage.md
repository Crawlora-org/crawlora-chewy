# Chewy API endpoint reference and client usage

This reference lists all 14 public Chewy API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/chewy`, `crawlora-chewy`, and `crawlora-chewy` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Chewy locally; Crawlora is independent from and not endorsed by Chewy or its owners.

The package tracks the public API contract revision `sha256:8ed67ef871f99713c14badab68b91da3f87864f7f60de631daa01370ea10029b` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `chewy`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brands` | `brands` | `chewy.brands` | `GET /chewy/brands` | `page` (query, optional), `limit` (query, optional), `name` (query, optional) | List Chewy's brand directory |
| `categories` | `categories` | `chewy.categories` | `GET /chewy/categories` | `group_id` (query, optional), `depth` (query, optional) | Browse Chewy's category taxonomy tree |
| `category` | `category` | `chewy.category` | `GET /chewy/category` | `group_id` (query, required), `page` (query, optional), `sort` (query, optional; values: `byRelevance`, `byNewest`, `byPopularity`, `byLowestPrice`, `byHighestPrice`, `byRating`, `byRatingCount`), `filter` (query, optional), `include_content` (query, optional) | Browse a Chewy category listing |
| `facets` | `facets` | `chewy.facets` | `GET /chewy/facets` | `group_id` (query, optional), `q` (query, optional), `filter` (query, optional) | List a Chewy category or search's refinement options |
| `gtinLookup` | `gtin_lookup` | `chewy.gtin_lookup` | `GET /chewy/gtin-lookup` | `gtins` (query, required) | Resolve Chewy GTIN/UPC barcodes to part numbers |
| `inventory` | `inventory` | `chewy.inventory` | `GET /chewy/inventory` | `part_numbers` (query, required) | Look up live warehouse inventory for a batch of Chewy products |
| `itemAttributes` | `item_attributes` | `chewy.item_attributes` | `GET /chewy/item-attributes` | `part_numbers` (query, required), `group` (query, optional; values: `DEFINING`, `STANDARD`, `EXTENDED`, `HIDDEN`) | Look up a batch of Chewy products' structured attributes and handling flags |
| `product` | `product` | `chewy.product` | `GET /chewy/product` | `id` (query, required) | Get a Chewy product's detail |
| `productQuestions` | `product_questions` | `chewy.product_questions` | `GET /chewy/product-questions` | `id` (query, required), `page` (query, optional), `limit` (query, optional), `answer_limit` (query, optional) | List a Chewy product's customer questions and answers, paginated |
| `productReviews` | `product_reviews` | `chewy.product_reviews` | `GET /chewy/product-reviews` | `id` (query, required), `page` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `MOST_RELEVANT`, `NEWEST`, `OLDEST`, `HIGHEST_RATING`, `LOWEST_RATING`, `PHOTOS`), `filter` (query, optional; values: `POSITIVE`, `NEGATIVE`) | List a Chewy product's customer reviews, paginated |
| `products` | `products` | `chewy.products` | `GET /chewy/products` | `part_numbers` (query, required) | Get a batch of Chewy products' lightweight summaries |
| `search` | `search` | `chewy.search` | `GET /chewy/search` | `q` (query, required), `page` (query, optional), `sort` (query, optional; values: `byRelevance`, `byNewest`, `byPopularity`, `byLowestPrice`, `byHighestPrice`, `byRating`, `byRatingCount`), `filter` (query, optional) | Search Chewy by keyword |
| `suggest` | `suggest` | `chewy.suggest` | `GET /chewy/suggest` | `term` (query, optional) | Chewy search-box typeahead suggestions |
| `variants` | `variants` | `chewy.variants` | `GET /chewy/variants` | `id` (query, required) | List every size/flavor variant of a Chewy product |

## Client forms

- JavaScript: import `ChewyClient` (also exported as `Client`) from `@crawlora-org/chewy`; use `new ChewyClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ChewyClient` (also exported as `Client`) from `crawlora_chewy`; use `with ChewyClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncChewyClient`, used with `async with` and `await`.
- Rust: add `crawlora-chewy` with Cargo; import `Client` and the generated operation parameter struct, then call `client.chewy.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-chewy/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
