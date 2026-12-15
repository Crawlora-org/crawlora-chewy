# Crawlora Chewy API client for PHP (`crawlora/chewy`)

This PHP package calls Crawlora's hosted Chewy API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions. It does not call or scrape Chewy directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-pricing)

## Install

```sh
composer require crawlora/chewy
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Chewy\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("chewy-search", ['q' => 'dog food']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 14 API operations.

## Supported Chewy API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-chewy). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md).
