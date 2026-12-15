# Chewy clients for Crawlora

Official Crawlora client packages for the hosted Chewy API. Access 14 API endpoints covering pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Chewy locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Chewy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/chewy`](javascript/README.md)
- Python: [`crawlora-chewy`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-chewy`](go.mod)
- Ruby: [`crawlora-chewy`](ruby/README.md)
- Java: [`net.crawlora:crawlora-chewy:0.1.0`](java/README.md)
- PHP: [`crawlora/chewy`](php/README.md)
- Rust: [`crawlora-chewy`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 14 selected public Chewy API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
