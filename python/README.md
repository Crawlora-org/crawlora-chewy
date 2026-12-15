# crawlora-chewy — Chewy API client for Python

Python client for Crawlora's hosted Chewy API. It exposes 14 API endpoints covering pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-homepage); the package does not run a browser or scrape
Chewy locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Chewy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-pricing)

## Install

```sh
python -m pip install crawlora-chewy
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_chewy import ChewyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ChewyClient(api_key=api_key) as client:
    result_1 = client.search(q='dog food')
    print(result_1)
    result_2 = client.brands(limit=5)
    print(result_2)
```

The package also exports `Client` as an alias for `ChewyClient`. Operation
methods are available directly in snake_case and through the `chewy`
group. The async package client is `AsyncChewyClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-chewy/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_chewy import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='dog food')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-chewy/blob/main/examples/python.py) for a complete usage example.

## Supported Chewy API endpoints

This package exposes every route below through direct snake_case methods and the `chewy` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-chewy/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
