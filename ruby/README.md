# Crawlora Chewy API client for Ruby (`crawlora-chewy`)

This Ruby gem calls Crawlora's hosted Chewy API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions; it does not call or scrape Chewy directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-pricing)

## Install

```ruby
gem "crawlora-chewy"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/chewy"

client = Crawlora::Chewy::Client.new
result = client.request("chewy-search", JSON.parse("{\"q\": \"dog food\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 14 API operations.

```ruby
client = Crawlora::Chewy::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Chewy API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-chewy) for account setup, the API operation reference, and release history.
